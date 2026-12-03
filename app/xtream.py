"""Xtream-Codes compatible API: player_api.php, get.php, xmltv.php and stream endpoints."""
import hashlib
import hmac
import os
import re
import time
from datetime import datetime
from urllib.parse import quote, urljoin, urlparse

import httpx
from fastapi import APIRouter, Request
from fastapi.responses import FileResponse, JSONResponse, PlainTextResponse, RedirectResponse, Response, \
    StreamingResponse

from . import db, importer

router = APIRouter()

HTTP: httpx.AsyncClient | None = None
SECRET = b""
_archive_cache: dict = {}
URI_ATTR_RE = re.compile(r'URI="([^"]+)"')


def setup(secret: str):
    global HTTP, SECRET
    SECRET = secret.encode()
    HTTP = httpx.AsyncClient(timeout=httpx.Timeout(30, connect=15, read=60), follow_redirects=True, verify=False,
                             limits=httpx.Limits(max_connections=500, max_keepalive_connections=100))


async def teardown():
    if HTTP:
        await HTTP.aclose()


# --------------------------------------------------------------------------- helpers
def base_url(request: Request) -> str:
    pub = (db.get_setting("public_url") or "").strip().rstrip("/")
    if pub:
        return pub
    proto = request.headers.get("x-forwarded-proto", request.url.scheme).split(",")[0].strip()
    host = request.headers.get("x-forwarded-host") or request.headers.get("host") or request.url.netloc
    return f"{proto}://{host.split(',')[0].strip()}"


def lan_ip() -> str:
    """Best guess of this machine's local network IP (e.g. 192.168.1.20)."""
    import socket
    try:
        sk = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sk.connect(("8.8.8.8", 80))
        ip = sk.getsockname()[0]
        sk.close()
        return ip
    except OSError:
        return ""


def display_base_url(request: Request) -> str:
    """URL to give to clients: replaces localhost by the LAN IP so phones / TVs can reach the panel."""
    base = base_url(request)
    parsed = urlparse(base)
    if parsed.hostname in ("localhost", "127.0.0.1", "0.0.0.0", "::1"):
        ip = lan_ip()
        if ip:
            return f"{parsed.scheme}://{ip}{':' + str(parsed.port) if parsed.port else ''}"
    return base


def client_ip(request: Request) -> str:
    fwd = request.headers.get("x-forwarded-for")
    if fwd:
        return fwd.split(",")[0].strip()
    return request.client.host if request.client else "?"


def auth(username: str, password: str):
    if not username or not password:
        return None
    u = db.q1("SELECT * FROM users WHERE username = ?", (username,))
    if not u or not hmac.compare_digest(u["password"], password):
        return None
    return u


def user_status(u) -> str:
    if not u["enabled"]:
        return "Disabled"
    if u["exp_date"] and u["exp_date"] < time.time():
        return "Expired"
    return "Active"


def active_connections(user_id: int, exclude_ip: str | None = None) -> int:
    window = int(db.get_setting("connection_window", "90") or 90)
    rows = db.q("SELECT ip FROM connections WHERE user_id = ? AND last_seen > ?", (user_id, db.now() - window))
    return len([r for r in rows if r["ip"] != exclude_ip])


def visible_filter(alias="s"):
    cond = f"{alias}.enabled = 1 AND c.enabled = 1 AND src.enabled = 1"
    if db.get_setting("hide_dead", "1") == "1":
        cond += f" AND ({alias}.alive IS NULL OR {alias}.alive = 1)"
    return cond


def sign(value: str) -> str:
    return hmac.new(SECRET, value.encode(), hashlib.sha256).hexdigest()[:24]


def ts_str(ts):
    return datetime.fromtimestamp(ts).strftime("%Y-%m-%d") if ts else ""


# --------------------------------------------------------------------------- player_api.php
async def _params(request: Request) -> dict:
    p = dict(request.query_params)
    if request.method == "POST":
        try:
            form = await request.form()
            p.update({k: v for k, v in form.items() if isinstance(v, str)})
        except Exception:  # noqa: BLE001
            pass
    return p


def user_info_payload(u, request: Request):
    base = base_url(request)
    parsed = urlparse(base)
    port = parsed.port or (443 if parsed.scheme == "https" else 80)
    now = int(time.time())
    return {
        "user_info": {
            "username": u["username"],
            "password": u["password"],
            "message": db.get_setting("server_name", ""),
            "auth": 1,
            "status": user_status(u),
            "exp_date": str(u["exp_date"]) if u["exp_date"] else None,
            "is_trial": str(u["is_trial"]),
            "active_cons": str(active_connections(u["id"])),
            "created_at": str(u["created_at"]),
            "max_connections": str(u["max_connections"]),
            "allowed_output_formats": ["m3u8", "ts"],
        },
        "server_info": {
            "url": parsed.hostname,
            "port": str(port if parsed.scheme == "http" else 80),
            "https_port": str(port if parsed.scheme == "https" else 443),
            "server_protocol": parsed.scheme,
            "rtmp_port": "1935",
            "timezone": db.get_setting("timezone", "Europe/Paris"),
            "timestamp_now": now,
            "time_now": datetime.fromtimestamp(now).strftime("%Y-%m-%d %H:%M:%S"),
            "process": True,
        },
    }


def _categories(ctype):
    if ctype == "series":
        sql = """SELECT c.id, c.name FROM categories c WHERE c.type = 'series' AND c.enabled = 1
                 AND EXISTS (SELECT 1 FROM series se JOIN sources src ON src.id = se.source_id
                             WHERE se.category_id = c.id AND src.enabled = 1)
                 ORDER BY c.sort, c.name COLLATE NOCASE"""
        rows = db.q(sql)
    else:
        sql = f"""SELECT c.id, c.name FROM categories c WHERE c.type = ? AND c.enabled = 1
                  AND EXISTS (SELECT 1 FROM streams s JOIN sources src ON src.id = s.source_id
                              WHERE s.category_id = c.id AND s.type = ? AND {visible_filter()})
                  ORDER BY c.sort, c.name COLLATE NOCASE"""
        rows = db.q(sql, (ctype, ctype))
    return [{"category_id": str(r["id"]), "category_name": r["name"], "parent_id": 0} for r in rows]


def _streams(stype, category_id=None):
    sql = f"""SELECT s.* FROM streams s JOIN categories c ON c.id = s.category_id JOIN sources src ON src.id = s.source_id
              WHERE s.type = ? AND {visible_filter()}"""
    params = [stype]
    if category_id:
        sql += " AND s.category_id = ?"
        params.append(int(category_id))
    sql += " ORDER BY c.sort, c.name COLLATE NOCASE, s.name COLLATE NOCASE"
    return db.q(sql, params)


def live_streams(category_id=None):
    out = []
    for i, s in enumerate(_streams("live", category_id), 1):
        out.append({
            "num": i, "name": s["name"], "stream_type": "live", "stream_id": s["id"],
            "stream_icon": s["logo"], "epg_channel_id": s["epg_id"] or None, "added": str(s["added"]),
            "is_adult": 0, "category_id": str(s["category_id"]), "category_ids": [s["category_id"]],
            "custom_sid": "", "tv_archive": 0, "direct_source": "", "tv_archive_duration": 0,
        })
    return out


def vod_streams(category_id=None):
    out = []
    for i, s in enumerate(_streams("movie", category_id), 1):
        out.append({
            "num": i, "name": s["name"], "title": s["name"], "year": s["year"], "stream_type": "movie",
            "stream_id": s["id"], "stream_icon": s["logo"], "rating": "", "rating_5based": 0,
            "added": str(s["added"]), "is_adult": 0, "category_id": str(s["category_id"]),
            "category_ids": [s["category_id"]], "container_extension": s["container"] or "mp4",
            "custom_sid": "", "direct_source": "",
        })
    return out


def series_list(category_id=None):
    sql = """SELECT se.* FROM series se JOIN categories c ON c.id = se.category_id JOIN sources src ON src.id = se.source_id
             WHERE c.enabled = 1 AND src.enabled = 1"""
    params = []
    if category_id:
        sql += " AND se.category_id = ?"
        params.append(int(category_id))
    sql += " ORDER BY c.sort, c.name COLLATE NOCASE, se.name COLLATE NOCASE"
    out = []
    for i, s in enumerate(db.q(sql, params), 1):
        out.append({
            "num": i, "name": s["name"], "title": s["name"], "year": s["year"], "stream_type": "series",
            "series_id": s["id"], "cover": s["cover"], "plot": s["plot"], "cast": "", "director": "", "genre": "",
            "release_date": s["year"], "releaseDate": s["year"], "last_modified": str(s["added"]), "rating": "0",
            "rating_5based": 0, "backdrop_path": [], "youtube_trailer": "", "episode_run_time": "",
            "category_id": str(s["category_id"]), "category_ids": [s["category_id"]],
        })
    return out


async def series_info(series_id):
    s = db.q1("SELECT * FROM series WHERE id = ?", (int(series_id),))
    if not s:
        return {"seasons": [], "info": {}, "episodes": {}}
    if not s["episodes_loaded"] and s["remote_ref"].startswith("archive:"):
        try:
            await importer.load_archive_episodes(s)
        except Exception:  # noqa: BLE001
            pass
    eps = db.q("SELECT * FROM episodes WHERE series_id = ? ORDER BY season, episode_num, id", (s["id"],))
    episodes, seasons = {}, {}
    for e in eps:
        key = str(e["season"])
        episodes.setdefault(key, []).append({
            "id": str(e["id"]), "episode_num": e["episode_num"], "title": e["title"],
            "container_extension": e["container"] or "mp4",
            "info": {"movie_image": s["cover"], "plot": "", "duration_secs": 0, "duration": ""},
            "custom_sid": "", "added": str(e["added"]), "season": e["season"], "direct_source": "",
        })
        seasons[e["season"]] = seasons.get(e["season"], 0) + 1
    info = {"name": s["name"], "cover": s["cover"], "plot": s["plot"], "cast": "", "director": "", "genre": "",
            "releaseDate": s["year"], "release_date": s["year"], "last_modified": str(s["added"]), "rating": "0",
            "rating_5based": 0, "backdrop_path": [], "youtube_trailer": "", "episode_run_time": "",
            "category_id": str(s["category_id"])}
    return {
        "seasons": [{"season_number": n, "name": f"Saison {n}", "episode_count": c, "cover": s["cover"],
                     "cover_big": s["cover"], "air_date": "", "overview": "", "id": n} for n, c in sorted(seasons.items())],
        "info": info,
        "episodes": episodes,
    }


def vod_info(vod_id):
    s = db.q1("SELECT * FROM streams WHERE id = ? AND type = 'movie'", (int(vod_id),))
    if not s:
        return {"info": {}, "movie_data": {}}
    return {
        "info": {"name": s["name"], "o_name": s["name"], "movie_image": s["logo"], "cover_big": s["logo"],
                 "plot": s["plot"], "description": s["plot"], "releasedate": s["year"], "year": s["year"],
                 "genre": "", "cast": "", "director": "", "rating": "", "duration_secs": 0, "duration": "",
                 "backdrop_path": [], "youtube_trailer": "", "tmdb_id": ""},
        "movie_data": {"stream_id": s["id"], "name": s["name"], "added": str(s["added"]),
                       "category_id": str(s["category_id"]), "container_extension": s["container"] or "mp4",
                       "custom_sid": "", "direct_source": ""},
    }


@router.api_route("/player_api.php", methods=["GET", "POST"])
async def player_api(request: Request):
    p = await _params(request)
    u = auth(p.get("username", ""), p.get("password", ""))
    if not u:
        return JSONResponse({"user_info": {"auth": 0}}, status_code=200)
    db.run("UPDATE users SET last_seen = ? WHERE id = ?", (db.now(), u["id"]))
    action = p.get("action", "")
    if not action:
        return JSONResponse(user_info_payload(u, request))
    if user_status(u) != "Active":
        return JSONResponse([])
    cat = p.get("category_id") or None
    if action == "get_live_categories":
        return JSONResponse(_categories("live") if u["allow_live"] else [])
    if action == "get_vod_categories":
        return JSONResponse(_categories("movie") if u["allow_movie"] else [])
    if action == "get_series_categories":
        return JSONResponse(_categories("series") if u["allow_series"] else [])
    if action == "get_live_streams":
        return JSONResponse(live_streams(cat) if u["allow_live"] else [])
    if action == "get_vod_streams":
        return JSONResponse(vod_streams(cat) if u["allow_movie"] else [])
    if action == "get_series":
        return JSONResponse(series_list(cat) if u["allow_series"] else [])
    if action == "get_series_info":
        return JSONResponse(await series_info(p.get("series_id") or p.get("series") or 0))
    if action == "get_vod_info":
        return JSONResponse(vod_info(p.get("vod_id") or 0))
    if action in ("get_short_epg", "get_simple_data_table"):
        return JSONResponse({"epg_listings": []})
    return JSONResponse([])


# --------------------------------------------------------------------------- get.php (M3U) & xmltv.php
@router.api_route("/get.php", methods=["GET", "HEAD"])
async def get_m3u(request: Request, username: str = "", password: str = "", type: str = "m3u_plus",
                  output: str = "ts"):
    u = auth(username, password)
    if not u or user_status(u) != "Active":
        reason = "ligne expiree ou desactivee" if u else "identifiants invalides"
        return Response(f"#EXTM3U\n# Erreur : {reason}\n", status_code=401, media_type="audio/x-mpegurl")
    base = base_url(request)
    cred = f"{quote(u['username'])}/{quote(u['password'])}"
    ext = "m3u8" if output in ("m3u8", "hls") else "ts"
    plus = type != "m3u"
    lines = [f'#EXTM3U url-tvg="{base}/xmltv.php?username={quote(username)}&password={quote(password)}"']

    def esc(v):
        return (v or "").replace('"', "'")

    cats = {r["id"]: r["name"] for r in db.q("SELECT id, name FROM categories")}
    if u["allow_live"]:
        for s in _streams("live"):
            if plus:
                lines.append(f'#EXTINF:-1 tvg-id="{esc(s["epg_id"])}" tvg-name="{esc(s["name"])}" '
                             f'tvg-logo="{esc(s["logo"])}" group-title="{esc(cats.get(s["category_id"]))}",{s["name"]}')
            else:
                lines.append(f"#EXTINF:-1,{s['name']}")
            lines.append(f"{base}/live/{cred}/{s['id']}.{ext}")
    if u["allow_movie"]:
        for s in _streams("movie"):
            if plus:
                lines.append(f'#EXTINF:-1 tvg-id="" tvg-name="{esc(s["name"])}" tvg-logo="{esc(s["logo"])}" '
                             f'group-title="{esc(cats.get(s["category_id"]))}",{s["name"]}')
            else:
                lines.append(f"#EXTINF:-1,{s['name']}")
            lines.append(f"{base}/movie/{cred}/{s['id']}.{s['container'] or 'mp4'}")
    if u["allow_series"]:
        rows = db.q("""SELECT e.*, se.name AS show, se.cover, se.category_id FROM episodes e
                       JOIN series se ON se.id = e.series_id JOIN sources src ON src.id = se.source_id
                       JOIN categories c ON c.id = se.category_id
                       WHERE src.enabled = 1 AND c.enabled = 1 ORDER BY se.name, e.season, e.episode_num""")
        for e in rows:
            title = f"{e['show']} S{e['season']:02d}E{e['episode_num']:02d}"
            if plus:
                lines.append(f'#EXTINF:-1 tvg-id="" tvg-name="{esc(title)}" tvg-logo="{esc(e["cover"])}" '
                             f'group-title="{esc(cats.get(e["category_id"]))}",{title}')
            else:
                lines.append(f"#EXTINF:-1,{title}")
            lines.append(f"{base}/series/{cred}/{e['id']}.{e['container'] or 'mp4'}")
    return Response("\n".join(lines) + "\n", media_type="audio/x-mpegurl",
                    headers={"Content-Disposition": 'attachment; filename="playlist.m3u"'})


@router.api_route("/xmltv.php", methods=["GET", "HEAD"])
async def xmltv(username: str = "", password: str = ""):
    u = auth(username, password)
    if not u:
        return PlainTextResponse("Unauthorized", status_code=401)
    if os.path.exists(importer.EPG_FILE):
        return FileResponse(importer.EPG_FILE, media_type="application/xml")
    srcs = importer.epg_sources()
    if srcs:
        return RedirectResponse(srcs[0])
    return Response('<?xml version="1.0" encoding="UTF-8"?><tv></tv>', media_type="application/xml")


# --------------------------------------------------------------------------- stream delivery
def _local_allowed(path: str) -> bool:
    real = os.path.realpath(path)
    roots = [os.path.realpath(importer.MEDIA_DIR)]
    roots += [os.path.realpath(r["url"]) for r in db.q("SELECT url FROM sources WHERE type = 'local' AND url != ''")]
    return any(real == r or real.startswith(r + os.sep) for r in roots)


async def _resolve(kind: str, item_id: int):
    """Return (url, user_agent, referrer) for a playable item or None."""
    if kind == "e":
        e = db.q1("SELECT url FROM episodes WHERE id = ?", (item_id,))
        return (e["url"].split("#", 1)[0], "", "") if e else None
    s = db.q1("SELECT url, user_agent, referrer FROM streams WHERE id = ?", (item_id,))
    if not s:
        return None
    url = s["url"]
    if url.startswith("archive:"):
        ident = url[8:]
        cached = _archive_cache.get(ident)
        if cached and cached[1] > time.time():
            url = cached[0]
        else:
            url = await importer.resolve_archive_movie(ident)
            if not url:
                return None
            _archive_cache[ident] = (url, time.time() + 6 * 3600)
    if url.startswith(("http://", "https://")) and "#" in url:
        url = url.split("#", 1)[0]
    return url, s["user_agent"], s["referrer"]


def _check_connection(u, request: Request, label: str):
    ip = client_ip(request)
    if active_connections(u["id"], exclude_ip=ip) >= max(1, u["max_connections"]):
        return False
    db.run("""INSERT INTO connections(user_id, ip, stream, last_seen) VALUES (?,?,?,?)
              ON CONFLICT(user_id, ip) DO UPDATE SET stream = excluded.stream, last_seen = excluded.last_seen""",
           (u["id"], ip, label, db.now()))
    return True


async def deliver(request: Request, username: str, password: str, kind: str, name: str):
    u = auth(username, password)
    if not u or user_status(u) != "Active":
        return PlainTextResponse("Unauthorized", status_code=401)
    allowed = {"l": u["allow_live"], "m": u["allow_movie"], "e": u["allow_series"]}[kind]
    if not allowed:
        return PlainTextResponse("Forbidden", status_code=403)
    try:
        item_id = int(name.split(".")[0])
    except ValueError:
        return PlainTextResponse("Not found", status_code=404)
    if not _check_connection(u, request, f"{kind}{item_id}"):
        return PlainTextResponse("Max connections reached", status_code=403)
    target = await _resolve(kind, item_id)
    if not target:
        return PlainTextResponse("Not found", status_code=404)
    url, ua, ref = target
    if url.startswith("file://"):
        path = url[7:]
        if not _local_allowed(path) or not os.path.isfile(path):
            return PlainTextResponse("Not found", status_code=404)
        return FileResponse(path)
    mode = db.get_setting("proxy_mode", "auto")
    if mode == "always" or (mode == "auto" and (ua or ref)):
        return await proxy(request, u, f"{kind}{item_id}", url, ua, ref)
    return RedirectResponse(url, status_code=302)


def _proxy_link(base, u, ref_id, absolute):
    sig = sign(f"{u['username']}|{ref_id}|{absolute}")
    return f"{base}/proxy/{quote(u['username'])}/{quote(u['password'])}/{ref_id}/{sig}?u={quote(absolute, safe='')}"


async def proxy(request: Request, u, ref_id: str, url: str, ua: str = "", ref: str = "", link=None):
    link = link or (lambda absolute: _proxy_link(base_url(request), u, ref_id, absolute))
    headers = {"User-Agent": ua or importer.UA}
    if ref:
        headers["Referer"] = ref
    if "range" in request.headers:
        headers["Range"] = request.headers["range"]
    try:
        req = HTTP.build_request("GET", url, headers=headers)
        upstream = await HTTP.send(req, stream=True)
    except Exception as e:  # noqa: BLE001
        return PlainTextResponse(f"Upstream error: {e}", status_code=502)
    ctype = upstream.headers.get("content-type", "")
    final_url = str(upstream.url)
    is_playlist = "mpegurl" in ctype.lower() or final_url.split("?")[0].lower().endswith(".m3u8")
    if is_playlist and upstream.status_code < 400:
        body = (await upstream.aread()).decode("utf-8", "ignore")
        await upstream.aclose()
        if body.lstrip().startswith("#EXTM3U"):
            out = []
            for line in body.splitlines():
                s = line.strip()
                if not s:
                    out.append(line)
                elif s.startswith("#"):
                    out.append(URI_ATTR_RE.sub(
                        lambda m: f'URI="{link(urljoin(final_url, m.group(1)))}"', line))
                else:
                    out.append(link(urljoin(final_url, s)))
            return Response("\n".join(out) + "\n", media_type="application/vnd.apple.mpegurl",
                            headers={"Cache-Control": "no-cache"})
        return Response(body, media_type=ctype or "application/octet-stream")
    passthrough = {k: v for k, v in upstream.headers.items()
                   if k.lower() in ("content-type", "content-length", "content-range", "accept-ranges",
                                    "last-modified", "etag")}

    async def body_iter():
        try:
            async for chunk in upstream.aiter_raw():
                yield chunk
        finally:
            await upstream.aclose()

    return StreamingResponse(body_iter(), status_code=upstream.status_code, headers=passthrough)


@router.get("/proxy/{username}/{password}/{ref_id}/{sig}")
async def proxy_segment(request: Request, username: str, password: str, ref_id: str, sig: str, u: str = ""):
    user = auth(username, password)
    if not user or user_status(user) != "Active":
        return PlainTextResponse("Unauthorized", status_code=401)
    if not hmac.compare_digest(sign(f"{user['username']}|{ref_id}|{u}"), sig):
        return PlainTextResponse("Bad signature", status_code=403)
    ua = ref = ""
    if ref_id[:1] in ("l", "m") and ref_id[1:].isdigit():
        s = db.q1("SELECT user_agent, referrer FROM streams WHERE id = ?", (int(ref_id[1:]),))
        if s:
            ua, ref = s["user_agent"], s["referrer"]
    ip = client_ip(request)
    db.run("UPDATE connections SET last_seen = ? WHERE user_id = ? AND ip = ?", (db.now(), user["id"], ip))
    return await proxy(request, user, ref_id, u, ua, ref)


@router.api_route("/live/{username}/{password}/{name}", methods=["GET", "HEAD"])
async def live(request: Request, username: str, password: str, name: str):
    return await deliver(request, username, password, "l", name)


@router.api_route("/movie/{username}/{password}/{name}", methods=["GET", "HEAD"])
async def movie(request: Request, username: str, password: str, name: str):
    return await deliver(request, username, password, "m", name)


@router.api_route("/series/{username}/{password}/{name}", methods=["GET", "HEAD"])
async def series(request: Request, username: str, password: str, name: str):
    return await deliver(request, username, password, "e", name)


@router.api_route("/{username}/{password}/{name:int}", methods=["GET", "HEAD"])
async def live_short(request: Request, username: str, password: str, name: int):
    return await deliver(request, username, password, "l", str(name))
