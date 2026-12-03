"""Source importers (M3U, Internet Archive, local folder), stream checker and EPG builder."""
import asyncio
import collections
import gzip
import html
import json
import logging
import os
import re
import tempfile
import time
import xml.etree.ElementTree as ET
from urllib.parse import quote

import httpx

from . import db, m3u

log = logging.getLogger("panel.import")

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
MEDIA_DIR = os.environ.get("MEDIA_DIR", os.path.join(db.DATA_DIR, "media"))
EPG_FILE = os.path.join(db.DATA_DIR, "epg.xml")
UPLOAD_DIR = os.path.join(db.DATA_DIR, "uploads")
TAG_RE = re.compile(r"<[^>]+>")


# --------------------------------------------------------------------------- job manager
class Jobs:
    def __init__(self):
        self.lock = asyncio.Lock()
        self.current = None
        self.progress = ""
        self.started = None
        self.log = collections.deque(maxlen=200)
        self.queued = []

    def state(self):
        return {"running": self.current, "progress": self.progress, "started": self.started,
                "queued": list(self.queued), "log": list(self.log)[-60:]}

    def write(self, msg):
        line = time.strftime("%H:%M:%S ") + msg
        log.info(msg)
        self.log.append(line)

    async def run(self, name, coro_fn, *args):
        self.queued.append(name)
        async with self.lock:
            self.queued.remove(name)
            self.current, self.started, self.progress = name, int(time.time()), ""
            self.write(f"▶ {name}")
            try:
                await coro_fn(*args)
                self.write(f"✔ {name} terminé")
            except Exception as e:  # noqa: BLE001
                log.exception("job failed")
                self.write(f"✖ {name} : {e}")
            finally:
                self.current, self.progress = None, ""


JOBS = Jobs()


_tasks = set()


def start_job(name, coro_fn, *args):
    """Queue a background job (jobs run one after the other)."""
    if name == JOBS.current or name in JOBS.queued:
        return
    task = asyncio.get_event_loop().create_task(JOBS.run(name, coro_fn, *args))
    _tasks.add(task)
    task.add_done_callback(_tasks.discard)


def client(timeout=120):
    return httpx.AsyncClient(timeout=httpx.Timeout(timeout, connect=20), follow_redirects=True,
                             headers={"User-Agent": UA}, verify=False)


def _decode(content: bytes) -> str:
    if content[:2] == b"\x1f\x8b":
        content = gzip.decompress(content)
    for enc in ("utf-8-sig", "latin-1"):
        try:
            return content.decode(enc)
        except UnicodeDecodeError:
            continue
    return content.decode("utf-8", "ignore")


def _txt(v, limit=1500):
    if isinstance(v, list):
        v = " ".join(str(x) for x in v)
    v = html.unescape(TAG_RE.sub(" ", str(v or "")))
    v = re.sub(r"\s+", " ", v).strip()
    return v[:limit]


# --------------------------------------------------------------------------- generic upsert helpers
class Upserter:
    def __init__(self, conn, source):
        self.conn = conn
        self.src = source
        self.cat_cache = {}
        self.series_cache = {}
        self.count = 0
        self.t = db.now()
        sid = source["id"]
        conn.execute("UPDATE streams SET seen = 0 WHERE source_id = ?", (sid,))
        conn.execute("UPDATE series SET seen = 0 WHERE source_id = ?", (sid,))
        conn.execute("UPDATE episodes SET seen = 0 WHERE series_id IN (SELECT id FROM series WHERE source_id = ?)",
                     (sid,))
        # same URL already provided by another source in the same category -> skip duplicate
        self.other_urls = {(r[0], r[1]) for r in conn.execute(
            "SELECT url, category_id FROM streams WHERE source_id != ? AND type = 'live'", (sid,))}

    def cat(self, ctype, group):
        prefix = self.src.get("category_prefix") or ""
        group = (group or "").strip()
        if prefix and not prefix.rstrip().endswith("|") and group:
            name = f"{prefix} | {group}"
        elif prefix and not group:
            name = prefix.rstrip(" |")
        else:
            name = f"{prefix}{group}" if group else (prefix.rstrip(" |") or self.src["name"])
        return db.category_id(self.conn, ctype, name, self.cat_cache)

    def stream(self, stype, name, url, group="", logo="", epg_id="", container="", ua="", ref="",
               plot="", year=""):
        cid = self.cat(stype, group)
        if stype == "live" and (url, cid) in self.other_urls:
            return
        self.conn.execute(
            """INSERT INTO streams(source_id, type, name, url, logo, epg_id, category_id, container, user_agent,
                                   referrer, plot, year, added, seen)
               VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,1)
               ON CONFLICT(source_id, url) DO UPDATE SET type=excluded.type, name=excluded.name,
                 logo=excluded.logo, epg_id=excluded.epg_id, category_id=excluded.category_id,
                 container=excluded.container, user_agent=excluded.user_agent, referrer=excluded.referrer,
                 plot=excluded.plot, year=excluded.year, seen=1""",
            (self.src["id"], stype, m3u.clean_name(name)[:300], url, logo, epg_id, cid, container, ua, ref,
             plot, year, self.t))
        self.count += 1

    def series(self, show, group="", cover="", plot="", year="", remote_ref=""):
        key = show.lower().strip()
        if key in self.series_cache:
            return self.series_cache[key]
        cid = self.cat("series", group)
        self.conn.execute(
            """INSERT INTO series(source_id, skey, name, cover, plot, year, category_id, remote_ref, added, seen)
               VALUES (?,?,?,?,?,?,?,?,?,1)
               ON CONFLICT(source_id, skey) DO UPDATE SET name=excluded.name, cover=excluded.cover,
                 plot=excluded.plot, year=excluded.year, category_id=excluded.category_id,
                 remote_ref=excluded.remote_ref, seen=1""",
            (self.src["id"], key, show[:300], cover, plot, year, cid, remote_ref, self.t))
        row = self.conn.execute("SELECT id FROM series WHERE source_id = ? AND skey = ?",
                                (self.src["id"], key)).fetchone()
        self.series_cache[key] = row[0]
        self.count += 1
        return row[0]

    def episode(self, series_id, season, num, title, url, container="mp4"):
        self.conn.execute(
            """INSERT INTO episodes(series_id, season, episode_num, title, url, container, added, seen)
               VALUES (?,?,?,?,?,?,?,1)
               ON CONFLICT(series_id, url) DO UPDATE SET season=excluded.season, episode_num=excluded.episode_num,
                 title=excluded.title, container=excluded.container, seen=1""",
            (series_id, season, num, title[:300], url, container or "mp4", self.t))
        self.conn.execute("UPDATE series SET episodes_loaded = 1 WHERE id = ?", (series_id,))

    def finish(self, keep_lazy_episodes=False):
        sid = self.src["id"]
        self.conn.execute("DELETE FROM streams WHERE source_id = ? AND seen = 0", (sid,))
        if not keep_lazy_episodes:
            self.conn.execute(
                "DELETE FROM episodes WHERE seen = 0 AND series_id IN (SELECT id FROM series WHERE source_id = ?)",
                (sid,))
        self.conn.execute(
            "DELETE FROM episodes WHERE series_id IN (SELECT id FROM series WHERE source_id = ? AND seen = 0)", (sid,))
        self.conn.execute("DELETE FROM series WHERE source_id = ? AND seen = 0", (sid,))


# --------------------------------------------------------------------------- importers
async def import_m3u(source, text=None):
    if text is None and source["url"].startswith("upload:"):
        with open(os.path.join(UPLOAD_DIR, os.path.basename(source["url"][7:])), "rb") as fh:
            text = _decode(fh.read())
    if text is None:
        async with client() as c:
            r = await c.get(source["url"])
            r.raise_for_status()
            text = _decode(r.content)
    pl = m3u.parse(text)
    if not pl.entries:
        raise ValueError("playlist vide ou invalide")
    limit = source.get("max_items") or 0
    episode_counters = collections.defaultdict(int)
    with db.tx() as conn:
        up = Upserter(conn, source)
        for i, e in enumerate(pl.entries):
            if limit and i >= limit:
                break
            kind, info = m3u.classify(e, source.get("kind") or "auto")
            if kind == "series":
                show, season, ep = info
                sid = up.series(show, group=e.group, cover=e.logo)
                if not ep:
                    episode_counters[(sid, season)] += 1
                    ep = episode_counters[(sid, season)]
                up.episode(sid, season, ep, e.name, e.url, e.extension if e.extension in m3u.VOD_EXT else "mp4")
            elif kind == "movie":
                up.stream("movie", e.name, e.url, group=e.group, logo=e.logo,
                          container=e.extension if e.extension in m3u.VOD_EXT else "mp4", ua=e.user_agent,
                          ref=e.referrer)
            else:
                up.stream("live", e.name, e.url, group=e.group, logo=e.logo, epg_id=e.epg_id,
                          container="m3u8" if e.extension == "m3u8" else "ts", ua=e.user_agent, ref=e.referrer)
        up.finish()
        conn.execute("UPDATE sources SET epg_detected = ? WHERE id = ?", (",".join(pl.epg_urls[:3]), source["id"]))
    return up.count


async def _archive_search(query, limit):
    docs, page, rows = [], 1, min(1000, limit or 1000)
    async with client(90) as c:
        while True:
            params = [("q", f"({query}) AND mediatype:movies"), ("rows", str(rows)), ("page", str(page)),
                      ("output", "json"), ("sort[]", "downloads desc")]
            for f in ("identifier", "title", "year", "description", "subject"):
                params.append(("fl[]", f))
            r = await c.get("https://archive.org/advancedsearch.php", params=params)
            r.raise_for_status()
            data = r.json().get("response", {})
            batch = data.get("docs", [])
            docs.extend(batch)
            JOBS.progress = f"archive.org : {len(docs)} / {min(limit or 10**9, data.get('numFound', 0))}"
            if not batch or len(batch) < rows or (limit and len(docs) >= limit) or page >= 50:
                break
            page += 1
    return docs[:limit] if limit else docs


async def import_archive_movies(source):
    docs = await _archive_search(source["url"], source.get("max_items") or 2000)
    with db.tx() as conn:
        up = Upserter(conn, source)
        for d in docs:
            ident = d.get("identifier")
            if not ident:
                continue
            title = _txt(d.get("title"), 200) or ident
            year = str(d.get("year") or "")[:4]
            up.stream("movie", f"{title} ({year})" if year and year not in title else title, f"archive:{ident}",
                      group="", logo=f"https://archive.org/services/img/{ident}", container="mp4",
                      plot=_txt(d.get("description")), year=year)
        up.finish()
    return up.count


async def import_archive_series(source):
    docs = await _archive_search(source["url"], source.get("max_items") or 1000)
    with db.tx() as conn:
        up = Upserter(conn, source)
        for d in docs:
            ident = d.get("identifier")
            if not ident:
                continue
            title = _txt(d.get("title"), 200) or ident
            up.series(f"{title} [{ident}]" if title in up.series_cache else title,
                      cover=f"https://archive.org/services/img/{ident}", plot=_txt(d.get("description")),
                      year=str(d.get("year") or "")[:4], remote_ref=f"archive:{ident}")
        up.finish(keep_lazy_episodes=True)
    return up.count


VIDEO_PREF = (".mp4", ".m4v", ".mkv", ".webm", ".ogv", ".avi", ".mpeg", ".mpg")


async def archive_files(ident):
    async with client(30) as c:
        r = await c.get(f"https://archive.org/metadata/{quote(ident)}")
        r.raise_for_status()
        meta = r.json()
    files = []
    for f in meta.get("files", []):
        name = f.get("name", "")
        low = name.lower()
        if low.endswith(VIDEO_PREF) and "sample" not in low:
            files.append({"name": name, "size": int(f.get("size") or 0), "format": f.get("format", ""),
                          "source": f.get("source", "")})
    return files


async def resolve_archive_movie(ident):
    files = await archive_files(ident)
    if not files:
        return None
    # prefer browser-friendly mp4 (h.264), then the biggest file
    files.sort(key=lambda f: (not f["name"].lower().endswith(".mp4"), "h.264" not in f["format"].lower(),
                              -f["size"]))
    return f"https://archive.org/download/{quote(ident)}/{quote(files[0]['name'])}"


async def load_archive_episodes(series_row):
    ident = series_row["remote_ref"].split(":", 1)[1]
    files = await archive_files(ident)
    # keep one rendition per episode (same basename)
    best = {}
    for f in files:
        base = f["name"].rsplit(".", 1)[0]
        base = re.sub(r"(_512kb|\.ia|_edit)$", "", base, flags=re.I)
        cur = best.get(base)
        score = (f["name"].lower().endswith(".mp4"), "h.264" in f["format"].lower(), f["size"])
        if cur is None or score > cur[0]:
            best[base] = (score, f)
    ordered = sorted(best.items(), key=lambda kv: kv[0].lower())
    with db.tx() as conn:
        t = db.now()
        n = 0
        for base, (_, f) in ordered:
            m = m3u.SERIES_RE.match(base.replace("_", " ")) or m3u.SERIES_RE2.match(base.replace("_", " "))
            n += 1
            season, num = (int(m.group("s")), int(m.group("e"))) if m else (1, n)
            ext = f["name"].rsplit(".", 1)[-1].lower()
            conn.execute(
                """INSERT OR IGNORE INTO episodes(series_id, season, episode_num, title, url, container, added, seen)
                   VALUES (?,?,?,?,?,?,?,1)""",
                (series_row["id"], season, num, base.replace("_", " ")[:300],
                 f"https://archive.org/download/{quote(ident)}/{quote(f['name'])}", ext, t))
        conn.execute("UPDATE series SET episodes_loaded = 1 WHERE id = ?", (series_row["id"],))


def _local_root(source):
    root = source.get("url") or MEDIA_DIR
    return os.path.realpath(root)


async def import_local(source):
    root = _local_root(source)
    if not os.path.isdir(root):
        os.makedirs(root, exist_ok=True)
    with db.tx() as conn:
        up = Upserter(conn, source)
        counters = collections.defaultdict(int)
        for dirpath, _dirs, files in os.walk(root):
            rel = os.path.relpath(dirpath, root)
            parts = [] if rel == "." else rel.split(os.sep)
            top = parts[0].lower() if parts else ""
            for fn in sorted(files):
                ext = fn.rsplit(".", 1)[-1].lower() if "." in fn else ""
                if ext not in m3u.VOD_EXT:
                    continue
                path = os.path.join(dirpath, fn)
                url = "file://" + path
                title = fn.rsplit(".", 1)[0].replace("_", " ").replace(".", " ")
                if top in ("series", "séries", "tv", "shows") and len(parts) >= 2:
                    show = parts[1]
                    m = m3u.SERIES_RE.match(title) or m3u.SERIES_RE2.match(title)
                    if m:
                        season, num = int(m.group("s")), int(m.group("e"))
                    else:
                        sm = re.search(r"(?:saison|season|s)\s*(\d+)", " ".join(parts[2:]), re.I)
                        season = int(sm.group(1)) if sm else 1
                        counters[(show, season)] += 1
                        num = counters[(show, season)]
                    sid = up.series(show, group="Séries locales")
                    up.episode(sid, season, num, title, url, ext)
                else:
                    group = parts[1] if top in ("films", "movies") and len(parts) >= 2 else "Films locaux"
                    up.stream("movie", title, url, group=group, container=ext)
        up.finish()
    return up.count


MJH_SERVICES = {
    # service: (stream prefix on jmp2.uk, label)
    "PlutoTV": ("plu", "Pluto TV"),
    "SamsungTVPlus": ("sam", "Samsung TV Plus"),
    "Plex": ("plex", "Plex"),
    "Roku": ("rok", "Roku"),
}
REGION_NAMES = {"fr": "France", "us": "USA", "gb": "UK", "ca": "Canada", "de": "Allemagne", "es": "Espagne",
                "it": "Italie", "br": "Brésil", "mx": "Mexique", "ar": "Argentine", "cl": "Chili", "at": "Autriche",
                "ch": "Suisse", "no": "Norvège", "se": "Suède", "dk": "Danemark", "in": "Inde", "kr": "Corée",
                "au": "Australie", "nz": "Nouvelle-Zélande"}


async def import_mjh(source):
    """url format: "<Service>|<region or all>" e.g. "PlutoTV|fr"."""
    service, _, region = source["url"].partition("|")
    region = (region or "all").lower()
    prefix, _label = MJH_SERVICES[service]
    urls = [f"https://github.com/matthuisman/i.mjh.nz/raw/master/{service}/.channels.json.gz",
            f"https://i.mjh.nz/{service}/.channels.json.gz"]
    data, last_err = None, None
    async with client(120) as c:
        for u in urls:
            try:
                r = await c.get(u)
                r.raise_for_status()
                raw = r.content
                data = json.loads(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw)
                break
            except Exception as e:  # noqa: BLE001
                last_err = e
    if data is None:
        raise RuntimeError(f"impossible de télécharger la liste {service} : {last_err}")

    entries = []  # (channel_id, stream_id, name, logo, group, region_code)
    if service == "Plex":
        regions = data.get("regions", {})
        for cid, ch in data.get("channels", {}).items():
            for rc in ch.get("regions", []):
                if region == "all" or rc == region:
                    entries.append((cid, cid, ch.get("name", cid), ch.get("logo", ""), ch.get("genre", ""), rc))
                    if region != "all":
                        break
    elif "regions" in data:
        regions = data["regions"]
        for rc, rdata in regions.items():
            if region != "all" and rc != region:
                continue
            for cid, ch in rdata.get("channels", {}).items():
                entries.append((cid, cid, ch.get("name", cid), ch.get("logo", ""), ch.get("group", ""), rc))
    else:
        for cid, ch in data.get("channels", {}).items():
            groups = ch.get("groups") or []
            entries.append((cid, cid, ch.get("name", cid), ch.get("logo", ""),
                            groups[0] if groups else ch.get("group", ""), "us"))
    if not entries:
        raise ValueError(f"aucune chaîne pour la région « {region} »")
    with db.tx() as conn:
        up = Upserter(conn, source)
        seen = set()
        for cid, sid, name, logo, group, rc in entries:
            url = f"https://jmp2.uk/{prefix}-{sid}.m3u8"
            if (url, rc) in seen:
                continue
            seen.add((url, rc))
            if region == "all":
                grp = REGION_NAMES.get(rc, rc.upper()) + (f" - {group}" if group else "")
            else:
                grp = group
            up.stream("live", name, url if region != "all" else f"{url}#{rc}", group=grp, logo=logo, epg_id=cid,
                      container="m3u8")
        up.finish()
    return up.count


IMPORTERS = {"mjh": import_mjh, "m3u": import_m3u, "archive_movies": import_archive_movies,
             "archive_series": import_archive_series, "local": import_local}


async def refresh_source(source_id):
    src = db.q1("SELECT * FROM sources WHERE id = ?", (source_id,))
    if not src:
        return
    JOBS.write(f"Import : {src['name']}")
    JOBS.progress = src["name"]
    try:
        count = await IMPORTERS[src["type"]](src)
        db.run("UPDATE sources SET last_refresh = ?, last_status = ?, item_count = ? WHERE id = ?",
               (db.now(), "ok", count, source_id))
        JOBS.write(f"  → {count} éléments")
    except Exception as e:  # noqa: BLE001
        msg = f"erreur : {e.__class__.__name__}: {e}"[:300]
        db.run("UPDATE sources SET last_refresh = ?, last_status = ? WHERE id = ?", (db.now(), msg, source_id))
        JOBS.write(f"  → {msg}")
    _cleanup_categories()


def _cleanup_categories():
    db.run("""DELETE FROM categories WHERE type IN ('live','movie')
              AND id NOT IN (SELECT DISTINCT category_id FROM streams WHERE category_id IS NOT NULL)""")
    db.run("""DELETE FROM categories WHERE type = 'series'
              AND id NOT IN (SELECT DISTINCT category_id FROM series WHERE category_id IS NOT NULL)""")


async def refresh_all():
    for s in db.q("SELECT id FROM sources WHERE enabled = 1 ORDER BY id"):
        await refresh_source(s["id"])
    db.set_setting("last_full_refresh", db.now())
    await build_epg()


async def refresh_one(source_id):
    await refresh_source(source_id)


# --------------------------------------------------------------------------- stream checker
async def _read_some(c, url, headers, limit=2048):
    """GET url and return (final_url, first bytes, content-type) or None."""
    async with c.stream("GET", url, headers=headers) as r:
        if r.status_code >= 400:
            return None
        buf = b""
        async for chunk in r.aiter_bytes():
            buf += chunk
            if len(buf) >= limit:
                break
        return str(r.url), buf, r.headers.get("content-type", "").lower()


def _first_uri(text):
    for line in text.splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            return line
    return None


async def probe_stream(c, url, headers):
    """Return True only if the stream really delivers video data.

    For HLS playlists: follow master -> variant -> first media segment (like a real player would)."""
    from urllib.parse import urljoin
    res = await _read_some(c, url, headers, limit=65536)
    for _depth in range(3):
        if not res:
            return False
        final, buf, ctype = res
        head = buf.lstrip()[:7]
        if head != b"#EXTM3U":
            return len(buf) > 0 and not buf.lstrip()[:1] in (b"<", b"{")  # raw TS / mp4 / etc.
        text = buf.decode("utf-8", "ignore")
        uri = _first_uri(text)
        if not uri:
            return False
        nxt = urljoin(final, uri)
        if "#EXT-X-STREAM-INF" in text:
            res = await _read_some(c, nxt, headers, limit=65536)   # variant playlist
            continue
        seg = await _read_some(c, nxt, headers, limit=1024)        # first media segment
        return bool(seg and seg[1])
    return False


async def check_streams(only_untested=False):
    where = "type = 'live'" + (" AND alive IS NULL" if only_untested else "")
    rows = db.q(f"SELECT id, url, user_agent, referrer FROM streams WHERE {where}")
    total, done, ok = len(rows), 0, 0
    sem = asyncio.Semaphore(48)
    results = []

    async with httpx.AsyncClient(timeout=httpx.Timeout(10, connect=6), follow_redirects=True, verify=False,
                                 limits=httpx.Limits(max_connections=60)) as c:
        async def probe(row):
            nonlocal done, ok
            alive = 0
            url = row["url"].split("#", 1)[0]
            if url.startswith(("http://", "https://")):
                headers = {"User-Agent": row["user_agent"] or UA}
                if row["referrer"]:
                    headers["Referer"] = row["referrer"]
                async with sem:
                    try:
                        alive = 1 if await asyncio.wait_for(probe_stream(c, url, headers), 25) else 0
                    except Exception:  # noqa: BLE001
                        alive = 0
            else:
                alive = 1  # cannot test rtmp/udp here
            done += 1
            ok += alive
            results.append((alive, db.now(), row["id"]))
            if done % 25 == 0 or done == total:
                JOBS.progress = f"{done}/{total} testés — {ok} OK"
            if len(results) >= 200:
                _flush(results)

        await asyncio.gather(*(probe(r) for r in rows))
    _flush(results)
    JOBS.write(f"Vérification : {ok}/{total} flux fonctionnels")


def _flush(results):
    if not results:
        return
    with db.tx() as conn:
        conn.executemany("UPDATE streams SET alive = ?, checked_at = ? WHERE id = ?", results)
    results.clear()


# --------------------------------------------------------------------------- EPG builder
def epg_sources():
    manual = db.get_setting("epg_url", "")
    if manual:
        return [u.strip() for u in manual.split(",") if u.strip()]
    urls = []
    for s in db.q("SELECT epg_url, epg_detected FROM sources WHERE enabled = 1"):
        for u in (s["epg_url"] or s["epg_detected"] or "").split(","):
            u = u.strip()
            if u and u not in urls:
                urls.append(u)
    return urls[:12]


async def build_epg():
    urls = epg_sources()
    if not urls:
        JOBS.write("EPG : aucune source EPG")
        return
    wanted = {r["epg_id"] for r in db.q("SELECT DISTINCT epg_id FROM streams WHERE type='live' AND epg_id != ''")}
    tmp_out = EPG_FILE + ".tmp"
    channels = programmes = 0
    seen_channels = set()
    with open(tmp_out, "w", encoding="utf-8") as out:
        out.write('<?xml version="1.0" encoding="UTF-8"?>\n<tv generator-info-name="iptv-panel">\n')
        async with client(300) as c:
            for url in urls:
                JOBS.progress = f"EPG : {url}"
                try:
                    with tempfile.TemporaryFile() as fh:
                        async with c.stream("GET", url) as r:
                            r.raise_for_status()
                            async for chunk in r.aiter_bytes():
                                fh.write(chunk)
                        fh.seek(0)
                        magic = fh.read(2)
                        fh.seek(0)
                        stream = gzip.GzipFile(fileobj=fh) if magic == b"\x1f\x8b" else fh
                        ch, pr = await asyncio.to_thread(_filter_xmltv, stream, out, wanted, seen_channels)
                        channels += ch
                        programmes += pr
                        JOBS.write(f"EPG {url} : {ch} chaînes, {pr} programmes")
                except Exception as e:  # noqa: BLE001
                    JOBS.write(f"EPG {url} : erreur {e}")
        out.write("</tv>\n")
    os.replace(tmp_out, EPG_FILE)
    JOBS.write(f"EPG généré : {channels} chaînes, {programmes} programmes")


def _filter_xmltv(stream, out, wanted, seen_channels):
    ch = pr = 0
    keep_all = not wanted
    for _event, elem in ET.iterparse(stream, events=("end",)):
        tag = elem.tag
        if tag == "channel":
            cid = elem.get("id", "")
            if (keep_all or cid in wanted) and cid not in seen_channels:
                seen_channels.add(cid)
                out.write(ET.tostring(elem, encoding="unicode"))
                ch += 1
            elem.clear()
        elif tag == "programme":
            if keep_all or elem.get("channel", "") in wanted:
                out.write(ET.tostring(elem, encoding="unicode"))
                pr += 1
            elem.clear()
    return ch, pr


# --------------------------------------------------------------------------- scheduler
async def scheduler():
    await asyncio.sleep(20)
    while True:
        try:
            hours = float(db.get_setting("refresh_interval_hours", "12") or 0)
            last = int(db.get_setting("last_full_refresh", "0") or 0)
            if hours > 0 and time.time() - last > hours * 3600 and not JOBS.lock.locked() \
                    and db.q1("SELECT 1 AS x FROM sources WHERE enabled = 1"):
                await JOBS.run("Rafraîchissement automatique", refresh_all)
        except Exception:  # noqa: BLE001
            log.exception("scheduler")
        await asyncio.sleep(300)


def dumps(o):
    return json.dumps(o, ensure_ascii=False)


__all__ = ["JOBS", "start_job", "refresh_all", "refresh_one", "check_streams", "build_epg", "scheduler",
           "resolve_archive_movie", "load_archive_episodes", "MEDIA_DIR", "EPG_FILE"]
