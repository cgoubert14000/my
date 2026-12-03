"""Tolerant M3U / M3U8 playlist parser with live / movie / series classification."""
import re
from dataclasses import dataclass, field

ATTR_RE = re.compile(r'([\w-]+)="([^"]*)"')
SERIES_RE = re.compile(r"^(?P<show>.*?)[\s._\-\[(]*S(?P<s>\d{1,2})[\s._]*E(?P<e>\d{1,3})", re.I)
SERIES_RE2 = re.compile(r"^(?P<show>.*?)[\s._\-]+(?P<s>\d{1,2})x(?P<e>\d{1,3})\b", re.I)
VOD_EXT = {"mp4", "mkv", "avi", "mov", "m4v", "webm", "wmv", "flv", "mpg", "mpeg", "ogv", "divx", "3gp"}


@dataclass
class Entry:
    name: str
    url: str
    attrs: dict = field(default_factory=dict)
    user_agent: str = ""
    referrer: str = ""

    @property
    def group(self) -> str:
        g = self.attrs.get("group-title", "")
        # iptv-org style "Animation;Kids" -> first category
        return g.split(";")[0].strip()

    @property
    def logo(self) -> str:
        return self.attrs.get("tvg-logo", "")

    @property
    def epg_id(self) -> str:
        return self.attrs.get("tvg-id", "")

    @property
    def extension(self) -> str:
        path = self.url.split("?")[0].split("#")[0]
        last = path.rsplit("/", 1)[-1]
        return last.rsplit(".", 1)[-1].lower() if "." in last else ""


@dataclass
class Playlist:
    entries: list
    epg_urls: list


def parse_txt(text: str) -> Playlist:
    """"TXT" playlist format: lines "Category,#genre#" followed by "Channel name,URL[#URL2...]"."""
    entries, group = [], ""
    for raw in text.splitlines():
        line = raw.strip().lstrip("\ufeff")
        if not line or line.startswith("#") or "," not in line:
            continue
        name, _, value = line.partition(",")
        value = value.strip()
        if value == "#genre#":
            group = name.strip()
            continue
        for url in value.split("#"):
            url = url.split("$", 1)[0].strip()
            if url.lower().startswith(("http://", "https://", "rtmp://", "rtsp://")):
                entries.append(Entry(name=name.strip(), url=url, attrs={"group-title": group} if group else {}))
    return Playlist(entries=entries, epg_urls=[])


def parse(text: str) -> Playlist:
    if "#EXTINF" not in text and "#genre#" in text:
        return parse_txt(text)
    entries = []
    epg_urls = []
    cur_info = None
    cur_name = ""
    ua = ""
    ref = ""
    for raw in text.splitlines():
        line = raw.strip().lstrip("\ufeff")
        if not line:
            continue
        if line.startswith("#EXTM3U"):
            for k, v in ATTR_RE.findall(line):
                if k.lower() in ("x-tvg-url", "url-tvg", "tvg-url") and v:
                    epg_urls.extend(u.strip() for u in v.split(",") if u.strip())
            continue
        if line.startswith("#EXTINF"):
            body = line.split(":", 1)[1] if ":" in line else ""
            # Name is after the last comma that is outside quotes
            in_q = False
            split_at = -1
            for i, ch in enumerate(body):
                if ch == '"':
                    in_q = not in_q
                elif ch == "," and not in_q:
                    split_at = i
            meta, cur_name = (body[:split_at], body[split_at + 1:]) if split_at >= 0 else (body, "")
            cur_info = {k.lower(): v for k, v in ATTR_RE.findall(meta)}
            cur_name = cur_name.strip() or cur_info.get("tvg-name", "")
            ua, ref = "", ""
            continue
        if line.startswith("#EXTVLCOPT"):
            opt = line.split(":", 1)[1] if ":" in line else ""
            if "=" in opt:
                k, v = opt.split("=", 1)
                k = k.strip().lower()
                if k == "http-user-agent":
                    ua = v.strip()
                elif k in ("http-referrer", "http-referer"):
                    ref = v.strip()
            continue
        if line.startswith("#EXTGRP") and cur_info is not None:
            cur_info.setdefault("group-title", line.split(":", 1)[-1].strip())
            continue
        if line.startswith("#"):
            continue
        # URL line
        url = line
        # Kodi style: url|User-Agent=xxx&Referer=yyy
        if "|" in url:
            url, opts = url.split("|", 1)
            for part in opts.split("&"):
                if "=" in part:
                    k, v = part.split("=", 1)
                    if k.lower() == "user-agent":
                        ua = ua or v
                    elif k.lower() in ("referer", "referrer"):
                        ref = ref or v
        if not url.lower().startswith(("http://", "https://", "rtmp://", "rtsp://", "udp://", "rtp://")):
            cur_info = None
            continue
        info = cur_info or {}
        name = cur_name or info.get("tvg-name") or url.rsplit("/", 1)[-1]
        entries.append(Entry(name=name, url=url, attrs=info, user_agent=ua, referrer=ref))
        cur_info, cur_name, ua, ref = None, "", "", ""
    return Playlist(entries=entries, epg_urls=epg_urls)


def classify(entry: Entry, hint: str = "auto"):
    """Return ('live', None) | ('movie', None) | ('series', (show, season, episode))."""
    if hint == "live":
        return "live", None
    m = SERIES_RE.match(entry.name) or SERIES_RE2.match(entry.name)
    if hint == "series" or (hint == "auto" and m and entry.extension in VOD_EXT):
        if m:
            show = m.group("show").strip(" -._[(") or entry.group or "Série"
            return "series", (show, int(m.group("s")), int(m.group("e")))
        return "series", (entry.group or "Série", 1, 0)
    if hint == "movie":
        return "movie", None
    if entry.extension in VOD_EXT:
        return "movie", None
    return "live", None


def clean_name(name: str) -> str:
    return re.sub(r"\s+", " ", name).strip()
