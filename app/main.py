"""IPTV panel — admin API + Xtream Codes compatible server."""
import asyncio
import hashlib
import hmac
import logging
import os
import secrets
import string
import time
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, Request, UploadFile, Form
from fastapi.responses import FileResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from . import db, importer, xtream
from .presets import PRESETS, PRESETS_BY_KEY

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
STATIC = os.path.join(os.path.dirname(__file__), "static")

db.init()


def _secret():
    s = os.environ.get("SECRET_KEY") or db.get_setting("secret_key")
    if not s:
        s = secrets.token_hex(32)
        db.set_setting("secret_key", s)
    return s


SECRET = _secret()


def hash_pw(pw: str, salt: str | None = None) -> str:
    salt = salt or secrets.token_hex(8)
    h = hashlib.pbkdf2_hmac("sha256", pw.encode(), salt.encode(), 200_000).hex()
    return f"{salt}${h}"


def check_pw(pw: str, stored: str) -> bool:
    try:
        salt, _ = stored.split("$", 1)
    except ValueError:
        return False
    return hmac.compare_digest(hash_pw(pw, salt), stored)


if not db.get_setting("admin_user"):
    db.set_setting("admin_user", os.environ.get("ADMIN_USER", "admin"))
    db.set_setting("admin_password_hash", hash_pw(os.environ.get("ADMIN_PASSWORD", "admin")))


def _sync_presets():
    """Keep sources created from the catalogue in sync with the latest preset definitions."""
    for p in PRESETS:
        db.run("""UPDATE sources SET type = ?, url = ?, kind = ?, epg_url = ?, max_items = ?
                  WHERE preset_key = ? AND type != 'local'""",
               (p["type"], p["url"], p.get("kind", "auto"), p.get("epg_url", ""), int(p.get("max_items") or 0),
                p["key"]))


_sync_presets()


@asynccontextmanager
async def lifespan(_app):
    xtream.setup(SECRET)
    task = asyncio.create_task(importer.scheduler())
    yield
    task.cancel()
    await xtream.teardown()


app = FastAPI(title="IPTV Panel", lifespan=lifespan, docs_url=None, redoc_url=None)
app.add_middleware(SessionMiddleware, secret_key=SECRET, session_cookie="panel_session", max_age=14 * 86400,
                   same_site="lax", https_only=False)


def admin(request: Request):
    if not request.session.get("admin"):
        raise HTTPException(401, "Non connecté")
    return True


# --------------------------------------------------------------------------- pages
@app.get("/")
async def root():
    return RedirectResponse("/admin")


@app.get("/admin")
async def admin_page():
    return FileResponse(os.path.join(STATIC, "admin.html"))


app.mount("/static", StaticFiles(directory=STATIC), name="static")


# --------------------------------------------------------------------------- auth
@app.post("/api/login")
async def login(request: Request, body: dict):
    user_ok = hmac.compare_digest(str(body.get("username", "")), db.get_setting("admin_user", "admin"))
    if user_ok and check_pw(str(body.get("password", "")), db.get_setting("admin_password_hash", "")):
        request.session["admin"] = True
        return {"ok": True}
    await asyncio.sleep(1)
    raise HTTPException(401, "Identifiants invalides")


@app.post("/api/logout")
async def logout(request: Request):
    request.session.clear()
    return {"ok": True}


@app.get("/api/me")
async def me(request: Request):
    return {"admin": bool(request.session.get("admin")),
            "default_password": check_pw("admin", db.get_setting("admin_password_hash", ""))}


# --------------------------------------------------------------------------- dashboard
@app.get("/api/stats", dependencies=[Depends(admin)])
async def stats(request: Request):
    one = lambda sql, p=(): db.q1(sql, p)["n"]  # noqa: E731
    window = int(db.get_setting("connection_window", "90") or 90)
    return {
        "live": one("SELECT COUNT(*) n FROM streams WHERE type='live'"),
        "live_ok": one("SELECT COUNT(*) n FROM streams WHERE type='live' AND alive = 1"),
        "live_dead": one("SELECT COUNT(*) n FROM streams WHERE type='live' AND alive = 0"),
        "movies": one("SELECT COUNT(*) n FROM streams WHERE type='movie'"),
        "series": one("SELECT COUNT(*) n FROM series"),
        "episodes": one("SELECT COUNT(*) n FROM episodes"),
        "categories": one("SELECT COUNT(*) n FROM categories"),
        "sources": one("SELECT COUNT(*) n FROM sources"),
        "users": one("SELECT COUNT(*) n FROM users"),
        "users_active": one("SELECT COUNT(*) n FROM users WHERE enabled=1 AND (exp_date IS NULL OR exp_date > ?)",
                            (db.now(),)),
        "connections": one("SELECT COUNT(*) n FROM connections WHERE last_seen > ?", (db.now() - window,)),
        "last_full_refresh": int(db.get_setting("last_full_refresh", "0") or 0),
        "epg_ready": os.path.exists(importer.EPG_FILE),
        "base_url": xtream.display_base_url(request),
        "job": importer.JOBS.state(),
    }


@app.get("/api/jobs", dependencies=[Depends(admin)])
async def jobs():
    return importer.JOBS.state()


def _start(name, fn, *args):
    try:
        importer.start_job(name, fn, *args)
    except RuntimeError as e:
        raise HTTPException(409, str(e))
    return {"ok": True}


@app.post("/api/jobs/check", dependencies=[Depends(admin)])
async def job_check(body: dict | None = None):
    only = bool((body or {}).get("only_untested"))
    return _start("Vérification des flux", importer.check_streams, only)


@app.post("/api/jobs/epg", dependencies=[Depends(admin)])
async def job_epg():
    return _start("Génération EPG", importer.build_epg)


# --------------------------------------------------------------------------- sources
@app.get("/api/presets", dependencies=[Depends(admin)])
async def presets():
    added = {r["preset_key"]: r["id"] for r in db.q("SELECT id, preset_key FROM sources WHERE preset_key IS NOT NULL")}
    return [{**p, "source_id": added.get(p["key"])} for p in PRESETS]


def _insert_source(d: dict, preset_key=None):
    cur = db.run("""INSERT INTO sources(name, type, url, kind, category_prefix, epg_url, max_items, enabled, preset_key)
                    VALUES (?,?,?,?,?,?,?,1,?)""",
                 (d["name"], d.get("type", "m3u"), d.get("url", ""), d.get("kind", "auto"),
                  d.get("category_prefix", ""), d.get("epg_url", ""), int(d.get("max_items") or 0), preset_key))
    return cur.lastrowid


@app.post("/api/sources/preset", dependencies=[Depends(admin)])
async def add_preset(body: dict):
    keys = body.get("keys") or [body.get("key")]
    if body.get("recommended"):
        keys = [p["key"] for p in PRESETS if p.get("recommended")]
    existing = {r["preset_key"] for r in db.q("SELECT preset_key FROM sources WHERE preset_key IS NOT NULL")}
    new_ids = []
    for k in keys:
        p = PRESETS_BY_KEY.get(k)
        if not p or k in existing:
            continue
        new_ids.append(_insert_source(p, preset_key=k))
    if new_ids and body.get("refresh", True):
        async def go():
            for i in new_ids:
                await importer.refresh_source(i)
            await importer.build_epg()
        try:
            importer.start_job(f"Import de {len(new_ids)} source(s)", go)
        except RuntimeError:
            pass
    return {"added": new_ids}


@app.get("/api/sources", dependencies=[Depends(admin)])
async def list_sources():
    rows = db.q("SELECT * FROM sources ORDER BY id")
    for r in rows:
        r["live"] = db.q1("SELECT COUNT(*) n FROM streams WHERE source_id=? AND type='live'", (r["id"],))["n"]
        r["movies"] = db.q1("SELECT COUNT(*) n FROM streams WHERE source_id=? AND type='movie'", (r["id"],))["n"]
        r["series"] = db.q1("SELECT COUNT(*) n FROM series WHERE source_id=?", (r["id"],))["n"]
    return rows


@app.post("/api/sources", dependencies=[Depends(admin)])
async def create_source(body: dict):
    if not body.get("name") or (body.get("type", "m3u") != "local" and not body.get("url")):
        raise HTTPException(400, "Nom et URL requis")
    sid = _insert_source(body)
    if body.get("refresh", True):
        _start(f"Import : {body['name']}", importer.refresh_one, sid)
    return {"id": sid}


@app.post("/api/sources/upload", dependencies=[Depends(admin)])
async def upload_source(name: str = Form(...), kind: str = Form("auto"), category_prefix: str = Form(""),
                        file: UploadFile | None = None, text: str = Form("")):
    content = (await file.read()) if file else text.encode()
    if not content.strip():
        raise HTTPException(400, "Fichier vide")
    os.makedirs(importer.UPLOAD_DIR, exist_ok=True)
    fname = f"{int(time.time())}_{secrets.token_hex(4)}.m3u"
    with open(os.path.join(importer.UPLOAD_DIR, fname), "wb") as fh:
        fh.write(content)
    sid = _insert_source({"name": name, "type": "m3u", "url": f"upload:{fname}", "kind": kind,
                          "category_prefix": category_prefix})
    _start(f"Import : {name}", importer.refresh_one, sid)
    return {"id": sid}


@app.put("/api/sources/{sid}", dependencies=[Depends(admin)])
async def update_source(sid: int, body: dict):
    fields = ["name", "url", "kind", "category_prefix", "enabled", "epg_url", "max_items"]
    sets = {k: body[k] for k in fields if k in body}
    if sets:
        db.run(f"UPDATE sources SET {', '.join(f'{k} = ?' for k in sets)} WHERE id = ?", (*sets.values(), sid))
    return {"ok": True}


@app.delete("/api/sources/{sid}", dependencies=[Depends(admin)])
async def delete_source(sid: int):
    with db.tx() as conn:
        conn.execute("DELETE FROM streams WHERE source_id = ?", (sid,))
        conn.execute("DELETE FROM episodes WHERE series_id IN (SELECT id FROM series WHERE source_id = ?)", (sid,))
        conn.execute("DELETE FROM series WHERE source_id = ?", (sid,))
        conn.execute("DELETE FROM sources WHERE id = ?", (sid,))
    importer._cleanup_categories()
    return {"ok": True}


@app.post("/api/sources/{sid}/refresh", dependencies=[Depends(admin)])
async def refresh_source(sid: int):
    src = db.q1("SELECT name FROM sources WHERE id = ?", (sid,))
    if not src:
        raise HTTPException(404)
    return _start(f"Import : {src['name']}", importer.refresh_one, sid)


@app.post("/api/sources/refresh-all", dependencies=[Depends(admin)])
async def refresh_all():
    return _start("Rafraîchissement de toutes les sources", importer.refresh_all)


# --------------------------------------------------------------------------- content
@app.get("/api/categories", dependencies=[Depends(admin)])
async def categories(type: str = "live"):
    if type == "series":
        sql = """SELECT c.*, (SELECT COUNT(*) FROM series s WHERE s.category_id = c.id) AS count
                 FROM categories c WHERE c.type = 'series' ORDER BY c.sort, c.name COLLATE NOCASE"""
        return db.q(sql)
    sql = """SELECT c.*, (SELECT COUNT(*) FROM streams s WHERE s.category_id = c.id) AS count
             FROM categories c WHERE c.type = ? ORDER BY c.sort, c.name COLLATE NOCASE"""
    return db.q(sql, (type,))


@app.put("/api/categories/{cid}", dependencies=[Depends(admin)])
async def update_category(cid: int, body: dict):
    for k in ("enabled", "sort", "name"):
        if k in body:
            db.run(f"UPDATE categories SET {k} = ? WHERE id = ?", (body[k], cid))
    return {"ok": True}


@app.post("/api/categories/bulk", dependencies=[Depends(admin)])
async def bulk_categories(body: dict):
    db.run("UPDATE categories SET enabled = ? WHERE type = ?", (1 if body.get("enabled") else 0, body.get("type")))
    return {"ok": True}


@app.get("/api/streams", dependencies=[Depends(admin)])
async def streams(type: str = "live", category_id: int | None = None, search: str = "", page: int = 1,
                  status: str = ""):
    where, params = ["s.type = ?"], [type]
    if category_id:
        where.append("s.category_id = ?")
        params.append(category_id)
    if search:
        where.append("s.name LIKE ?")
        params.append(f"%{search}%")
    if status == "ok":
        where.append("s.alive = 1")
    elif status == "dead":
        where.append("s.alive = 0")
    elif status == "untested":
        where.append("s.alive IS NULL")
    w = " AND ".join(where)
    total = db.q1(f"SELECT COUNT(*) n FROM streams s WHERE {w}", params)["n"]
    rows = db.q(f"""SELECT s.id, s.name, s.url, s.logo, s.epg_id, s.alive, s.enabled, s.container, c.name AS category,
                           src.name AS source
                    FROM streams s LEFT JOIN categories c ON c.id = s.category_id
                    LEFT JOIN sources src ON src.id = s.source_id
                    WHERE {w} ORDER BY s.name COLLATE NOCASE LIMIT 100 OFFSET ?""", (*params, (page - 1) * 100))
    return {"total": total, "items": rows}


@app.put("/api/streams/{sid}", dependencies=[Depends(admin)])
async def update_stream(sid: int, body: dict):
    for k in ("enabled", "name", "logo", "epg_id"):
        if k in body:
            db.run(f"UPDATE streams SET {k} = ? WHERE id = ?", (body[k], sid))
    return {"ok": True}


@app.get("/api/series", dependencies=[Depends(admin)])
async def admin_series(search: str = "", page: int = 1):
    params = [f"%{search}%"]
    total = db.q1("SELECT COUNT(*) n FROM series WHERE name LIKE ?", params)["n"]
    rows = db.q("""SELECT se.id, se.name, se.cover, se.year, c.name AS category, src.name AS source,
                          (SELECT COUNT(*) FROM episodes e WHERE e.series_id = se.id) AS episodes, se.episodes_loaded,
                          se.remote_ref
                   FROM series se LEFT JOIN categories c ON c.id = se.category_id
                   LEFT JOIN sources src ON src.id = se.source_id
                   WHERE se.name LIKE ? ORDER BY se.name COLLATE NOCASE LIMIT 100 OFFSET ?""",
                (*params, (page - 1) * 100))
    return {"total": total, "items": rows}


# --------------------------------------------------------------------------- users / lines
def _rand(n, alphabet=string.ascii_lowercase + string.digits):
    return "".join(secrets.choice(alphabet) for _ in range(n))


# --------------------------------------------------------------------------- admin test player
def _admin_link(ref_id, absolute):
    from urllib.parse import quote
    return f"/api/play-seg/{ref_id}/{xtream.sign('admin|' + ref_id + '|' + absolute)}?u={quote(absolute, safe='')}"


@app.get("/api/play/{kind}/{item_id}", dependencies=[Depends(admin)])
async def admin_play(request: Request, kind: str, item_id: int):
    """Play a stream inside the admin (always proxied: same origin, no CORS problem)."""
    if kind not in ("l", "m", "e"):
        raise HTTPException(404)
    target = await xtream._resolve(kind, item_id)
    if not target:
        raise HTTPException(404, "Flux introuvable")
    url, ua, ref = target
    if url.startswith("file://"):
        path = url[7:]
        if not xtream._local_allowed(path) or not os.path.isfile(path):
            raise HTTPException(404)
        return FileResponse(path)
    ref_id = f"{kind}{item_id}"
    return await xtream.proxy(request, None, ref_id, url, ua, ref, link=lambda a: _admin_link(ref_id, a))


@app.get("/api/play-seg/{ref_id}/{sig}", dependencies=[Depends(admin)])
async def admin_play_seg(request: Request, ref_id: str, sig: str, u: str = ""):
    if not hmac.compare_digest(xtream.sign(f"admin|{ref_id}|{u}"), sig):
        raise HTTPException(403, "Signature invalide")
    ua = ref = ""
    if ref_id[:1] in ("l", "m") and ref_id[1:].isdigit():
        s = db.q1("SELECT user_agent, referrer FROM streams WHERE id = ?", (int(ref_id[1:]),))
        if s:
            ua, ref = s["user_agent"], s["referrer"]
    return await xtream.proxy(request, None, ref_id, u, ua, ref, link=lambda a: _admin_link(ref_id, a))


@app.get("/api/series/{series_id}/episodes", dependencies=[Depends(admin)])
async def admin_series_episodes(series_id: int):
    info = await xtream.series_info(series_id)
    return [e for season in info["episodes"].values() for e in season]


def _user_out(u, base):
    window = int(db.get_setting("connection_window", "90") or 90)
    u = dict(u)
    u["active_cons"] = db.q1("SELECT COUNT(*) n FROM connections WHERE user_id = ? AND last_seen > ?",
                             (u["id"], db.now() - window))["n"]
    u["status"] = xtream.user_status(u)
    u["m3u_url"] = f"{base}/get.php?username={u['username']}&password={u['password']}&type=m3u_plus&output=ts"
    u["epg_url"] = f"{base}/xmltv.php?username={u['username']}&password={u['password']}"
    return u


@app.get("/api/users", dependencies=[Depends(admin)])
async def list_users(request: Request):
    base = xtream.display_base_url(request)
    return [_user_out(u, base) for u in db.q("SELECT * FROM users ORDER BY id DESC")]


def _exp_from(body, current=None):
    if "exp_date" in body:
        return int(body["exp_date"]) if body["exp_date"] else None
    days = body.get("duration_days")
    if days in (None, ""):
        return current
    days = float(days)
    if days <= 0:
        return None
    start = max(current or 0, db.now())
    return int(start + days * 86400)


@app.post("/api/users", dependencies=[Depends(admin)])
async def create_user(request: Request, body: dict):
    username = (body.get("username") or "").strip() or _rand(10)
    password = (body.get("password") or "").strip() or _rand(10)
    if db.q1("SELECT 1 AS x FROM users WHERE username = ?", (username,)):
        raise HTTPException(400, "Ce nom d'utilisateur existe déjà")
    if any(c in username + password for c in "/?&#% "):
        raise HTTPException(400, "Caractères interdits dans l'identifiant ou le mot de passe (/ ? & # % espace)")
    cur = db.run("""INSERT INTO users(username, password, exp_date, max_connections, enabled, is_trial, allow_live,
                                      allow_movie, allow_series, notes, created_at)
                    VALUES (?,?,?,?,1,?,?,?,?,?,?)""",
                 (username, password, _exp_from(body), int(body.get("max_connections") or 1),
                  1 if body.get("is_trial") else 0, int(body.get("allow_live", 1)), int(body.get("allow_movie", 1)),
                  int(body.get("allow_series", 1)), body.get("notes", ""), db.now()))
    return _user_out(db.q1("SELECT * FROM users WHERE id = ?", (cur.lastrowid,)), xtream.display_base_url(request))


@app.put("/api/users/{uid}", dependencies=[Depends(admin)])
async def update_user(request: Request, uid: int, body: dict):
    u = db.q1("SELECT * FROM users WHERE id = ?", (uid,))
    if not u:
        raise HTTPException(404)
    sets = {}
    for k in ("username", "password", "max_connections", "enabled", "is_trial", "allow_live", "allow_movie",
              "allow_series", "notes"):
        if k in body:
            sets[k] = body[k]
    if "exp_date" in body or body.get("duration_days") not in (None, ""):
        sets["exp_date"] = _exp_from(body, u["exp_date"])
    if sets:
        db.run(f"UPDATE users SET {', '.join(f'{k} = ?' for k in sets)} WHERE id = ?", (*sets.values(), uid))
    return _user_out(db.q1("SELECT * FROM users WHERE id = ?", (uid,)), xtream.display_base_url(request))


@app.delete("/api/users/{uid}", dependencies=[Depends(admin)])
async def delete_user(uid: int):
    db.run("DELETE FROM users WHERE id = ?", (uid,))
    db.run("DELETE FROM connections WHERE user_id = ?", (uid,))
    return {"ok": True}


@app.post("/api/users/{uid}/kick", dependencies=[Depends(admin)])
async def kick_user(uid: int):
    db.run("DELETE FROM connections WHERE user_id = ?", (uid,))
    return {"ok": True}


@app.get("/api/connections", dependencies=[Depends(admin)])
async def connections():
    window = int(db.get_setting("connection_window", "90") or 90)
    return db.q("""SELECT c.*, u.username FROM connections c JOIN users u ON u.id = c.user_id
                   WHERE c.last_seen > ? ORDER BY c.last_seen DESC""", (db.now() - window,))


# --------------------------------------------------------------------------- settings
PUBLIC_SETTINGS = ["server_name", "public_url", "proxy_mode", "hide_dead", "epg_url", "refresh_interval_hours",
                   "timezone", "connection_window"]


@app.get("/api/settings", dependencies=[Depends(admin)])
async def get_settings():
    s = db.all_settings()
    out = {k: s.get(k, "") for k in PUBLIC_SETTINGS}
    out["admin_user"] = s.get("admin_user", "admin")
    out["media_dir"] = importer.MEDIA_DIR
    return out


@app.put("/api/settings", dependencies=[Depends(admin)])
async def put_settings(body: dict):
    for k in PUBLIC_SETTINGS:
        if k in body:
            db.set_setting(k, body[k])
    return {"ok": True}


@app.post("/api/settings/admin", dependencies=[Depends(admin)])
async def change_admin(body: dict):
    if not check_pw(str(body.get("current", "")), db.get_setting("admin_password_hash", "")):
        raise HTTPException(400, "Mot de passe actuel incorrect")
    if len(str(body.get("password", ""))) < 6:
        raise HTTPException(400, "Le nouveau mot de passe doit faire au moins 6 caractères")
    if body.get("username"):
        db.set_setting("admin_user", body["username"])
    db.set_setting("admin_password_hash", hash_pw(body["password"]))
    return {"ok": True}


@app.exception_handler(HTTPException)
async def http_exc(_request, exc: HTTPException):
    return JSONResponse({"detail": exc.detail}, status_code=exc.status_code)


# Xtream routes last (they contain a catch-all /{user}/{pass}/{id})
app.include_router(xtream.router)
