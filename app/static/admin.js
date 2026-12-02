const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const esc = (v) => String(v ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const fmtDate = (ts) => (ts ? new Date(ts * 1000).toLocaleString("fr-FR") : "—");
const fmtNum = (n) => Number(n || 0).toLocaleString("fr-FR");

async function api(path, opts = {}) {
  const init = { method: opts.method || "GET", headers: {} };
  if (opts.body instanceof FormData) init.body = opts.body;
  else if (opts.body !== undefined) { init.body = JSON.stringify(opts.body); init.headers["Content-Type"] = "application/json"; }
  const r = await fetch(path, init);
  if (r.status === 401 && path !== "/api/login") { showLogin(); throw new Error("Non connecté"); }
  const data = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(data.detail || `Erreur ${r.status}`);
  return data;
}

function toast(msg) {
  const t = $("#toast"); t.textContent = msg; t.classList.remove("hidden");
  clearTimeout(toast._t); toast._t = setTimeout(() => t.classList.add("hidden"), 3500);
}
const act = (fn) => async (...a) => { try { await fn(...a); } catch (e) { toast("❌ " + e.message); } };
function copy(text) { navigator.clipboard?.writeText(text).then(() => toast("📋 Copié")).catch(() => prompt("Copier :", text)); }

/* ---------------------------------------------------------------- auth */
function showLogin() { $("#login").classList.remove("hidden"); $("#app").classList.add("hidden"); }
async function boot() {
  const me = await api("/api/me");
  if (!me.admin) return showLogin();
  $("#login").classList.add("hidden"); $("#app").classList.remove("hidden");
  $("#warnDefault").classList.toggle("hidden", !me.default_password);
  go(location.hash.slice(1) || "dashboard");
  pollJobs();
}
$("#loginForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const f = new FormData(e.target);
  try { await api("/api/login", { method: "POST", body: Object.fromEntries(f) }); $("#loginErr").textContent = ""; boot(); }
  catch (err) { $("#loginErr").textContent = err.message; }
});
$("#logoutBtn").onclick = act(async () => { await api("/api/logout", { method: "POST" }); showLogin(); });

/* ---------------------------------------------------------------- navigation */
const loaders = {};
function go(tab) {
  if (!$("#tab-" + tab)) tab = "dashboard";
  $$(".tab").forEach((s) => s.classList.add("hidden"));
  $("#tab-" + tab).classList.remove("hidden");
  $$(".side nav a").forEach((a) => a.classList.toggle("active", a.dataset.tab === tab));
  location.hash = tab;
  loaders[tab] && act(loaders[tab])();
}
$$(".side nav a").forEach((a) => (a.onclick = () => go(a.dataset.tab)));
document.addEventListener("click", (e) => { const g = e.target.closest("[data-goto]"); if (g) go(g.dataset.goto); });

/* ---------------------------------------------------------------- jobs */
let lastRunning = null;
async function pollJobs() {
  try {
    const j = await api("/api/jobs");
    const box = $("#jobBox");
    if (j.running) {
      box.innerHTML = `<span class="spin">⏳</span> <b>${esc(j.running)}</b><br><span class="muted">${esc(j.progress || "")}</span>${j.queued?.length ? `<br><span class="muted">+ ${j.queued.length} en attente</span>` : ""}`;
      box.classList.remove("hidden");
    } else box.classList.add("hidden");
    $("#jobLog").textContent = j.log.join("\n") || "Aucune tâche récente.";
    if (lastRunning && !j.running) { toast("✔ " + lastRunning + " terminé"); const t = location.hash.slice(1); loaders[t] && act(loaders[t])(); }
    lastRunning = j.running;
  } catch (_) {}
  setTimeout(pollJobs, lastRunning ? 2000 : 6000);
}
const jobs = {
  "refresh-all": () => api("/api/sources/refresh-all", { method: "POST" }),
  check: () => api("/api/jobs/check", { method: "POST", body: {} }),
  epg: () => api("/api/jobs/epg", { method: "POST" }),
};
document.addEventListener("click", act(async (e) => {
  const b = e.target.closest("[data-job]"); if (!b) return;
  await jobs[b.dataset.job](); toast("Tâche lancée"); lastRunning = "Tâche"; pollJobs();
}));

/* ---------------------------------------------------------------- dashboard */
loaders.dashboard = async () => {
  const s = await api("/api/stats");
  const cards = [
    ["📺", s.live, "Chaînes live"], ["✅", s.live_ok, "Live vérifiées OK"], ["🎬", s.movies, "Films"],
    ["🎞️", s.series, "Séries"], ["📼", s.episodes, "Épisodes chargés"], ["🗂️", s.categories, "Catégories"],
    ["🧩", s.sources, "Sources"], ["🔑", `${s.users_active}/${s.users}`, "Lignes actives"], ["🟢", s.connections, "Connexions"],
  ];
  $("#stats").innerHTML = cards.map(([i, v, l]) => `<div class="stat"><b>${i} ${typeof v === "number" ? fmtNum(v) : v}</b><span>${l}</span></div>`).join("");
  $("#dashUrl").textContent = s.base_url;
};
$("#qRecommended").onclick = act(async () => {
  const r = await api("/api/sources/preset", { method: "POST", body: { recommended: true } });
  toast(r.added.length ? `${r.added.length} source(s) ajoutée(s), import en cours…` : "Déjà ajoutées"); lastRunning = "Import"; pollJobs();
});

/* ---------------------------------------------------------------- sources */
loaders.sources = async () => {
  const [presets, sources] = await Promise.all([api("/api/presets"), api("/api/sources")]);
  const groups = {};
  presets.forEach((p) => (groups[p.group] = groups[p.group] || []).push(p));
  $("#presets").innerHTML = Object.entries(groups).map(([g, list]) => `
    <div class="preset-group"><h4>${esc(g)}</h4>${list.map((p) => `
      <div class="preset">
        <div class="name">${p.recommended ? "⭐ " : ""}${esc(p.name)}
          <small>${p.repo ? `<a href="${esc(p.repo)}" target="_blank" rel="noopener">${esc(p.repo.replace("https://", ""))}</a>` : "Place tes fichiers dans le dossier médias"}</small></div>
        ${p.source_id ? `<span class="pill ok">Ajoutée</span>` : `<button class="btn small" data-preset="${p.key}">➕ Ajouter</button>`}
      </div>`).join("")}</div>`).join("");
  $$("[data-preset]").forEach((b) => (b.onclick = act(async () => {
    await api("/api/sources/preset", { method: "POST", body: { key: b.dataset.preset } });
    toast("Source ajoutée, import en cours…"); lastRunning = "Import"; pollJobs(); loaders.sources();
  })));

  $("#sourcesTable").innerHTML = `<tr><th>Source</th><th>Type</th><th>Live</th><th>Films</th><th>Séries</th><th>Dernier import</th><th>Statut</th><th></th></tr>` +
    (sources.length ? sources.map((s) => `
    <tr>
      <td><b>${esc(s.name)}</b><br><span class="muted small">${esc(s.url).slice(0, 80)}</span></td>
      <td><span class="pill">${esc(s.type)}</span></td>
      <td>${fmtNum(s.live)}</td><td>${fmtNum(s.movies)}</td><td>${fmtNum(s.series)}</td>
      <td class="small">${fmtDate(s.last_refresh)}</td>
      <td>${s.last_status ? (s.last_status === "ok" ? '<span class="pill ok">OK</span>' : `<span class="pill bad" title="${esc(s.last_status)}">Erreur</span>`) : '<span class="pill warn">En attente</span>'}</td>
      <td class="row">
        <button class="btn small" data-srefresh="${s.id}" title="Rafraîchir">🔄</button>
        <button class="btn small" data-stoggle="${s.id}" data-en="${s.enabled}" title="Activer / désactiver">${s.enabled ? "⏸" : "▶"}</button>
        <button class="btn small danger" data-sdel="${s.id}" title="Supprimer">🗑</button>
      </td>
    </tr>`).join("") : `<tr><td colspan="8" class="muted">Aucune source. Ajoute des sources depuis le catalogue ci-dessus.</td></tr>`);
  $$("[data-srefresh]").forEach((b) => (b.onclick = act(async () => { await api(`/api/sources/${b.dataset.srefresh}/refresh`, { method: "POST" }); toast("Import lancé"); lastRunning = "Import"; pollJobs(); })));
  $$("[data-stoggle]").forEach((b) => (b.onclick = act(async () => { await api(`/api/sources/${b.dataset.stoggle}`, { method: "PUT", body: { enabled: b.dataset.en === "1" ? 0 : 1 } }); loaders.sources(); })));
  $$("[data-sdel]").forEach((b) => (b.onclick = act(async () => { if (!confirm("Supprimer cette source et tout son contenu ?")) return; await api(`/api/sources/${b.dataset.sdel}`, { method: "DELETE" }); loaders.sources(); })));
};
$("#addRecommended").onclick = $("#qRecommended").onclick;
$("#customSource").addEventListener("submit", act(async (e) => {
  e.preventDefault();
  await api("/api/sources", { method: "POST", body: Object.fromEntries(new FormData(e.target)) });
  e.target.reset(); toast("Source ajoutée, import en cours…"); lastRunning = "Import"; pollJobs(); loaders.sources();
}));
$("#uploadSource").addEventListener("submit", act(async (e) => {
  e.preventDefault();
  const f = new FormData(e.target);
  if (!f.get("file")?.size) f.delete("file");
  await api("/api/sources/upload", { method: "POST", body: f });
  e.target.reset(); toast("Import en cours…"); lastRunning = "Import"; pollJobs(); loaders.sources();
}));

/* ---------------------------------------------------------------- users */
let usersCache = [];
function credsBlock(u, base) {
  const line = (k, v) => `<span class="muted">${k}</span><code>${esc(v)}</code><button type="button" class="btn small" data-copy="${esc(v)}">📋</button>`;
  return `<div class="creds">${line("URL serveur", base)}${line("Utilisateur", u.username)}${line("Mot de passe", u.password)}${line("Lien M3U", u.m3u_url)}${line("EPG (XMLTV)", u.epg_url)}</div>`;
}
document.addEventListener("click", (e) => { const c = e.target.closest("[data-copy]"); if (c) copy(c.dataset.copy); });

function renderUsers() {
  const q = $("#userSearch").value.toLowerCase();
  const list = usersCache.filter((u) => !q || u.username.toLowerCase().includes(q) || (u.notes || "").toLowerCase().includes(q));
  const st = (u) => ({ Active: '<span class="pill ok">Actif</span>', Expired: '<span class="pill bad">Expiré</span>', Disabled: '<span class="pill warn">Désactivé</span>' }[u.status]);
  $("#usersTable").innerHTML = `<tr><th>Utilisateur</th><th>Mot de passe</th><th>Statut</th><th>Expiration</th><th>Conn.</th><th>Accès</th><th>Note</th><th></th></tr>` +
    (list.length ? list.map((u) => `
    <tr>
      <td><b>${esc(u.username)}</b>${u.is_trial ? ' <span class="pill warn">essai</span>' : ""}</td>
      <td><code>${esc(u.password)}</code></td>
      <td>${st(u)}</td>
      <td class="small">${u.exp_date ? fmtDate(u.exp_date) : "Illimité"}</td>
      <td>${u.active_cons}/${u.max_connections}</td>
      <td class="small">${u.allow_live ? "📺" : ""}${u.allow_movie ? "🎬" : ""}${u.allow_series ? "🎞️" : ""}</td>
      <td class="small muted">${esc(u.notes)}</td>
      <td class="row">
        <button class="btn small" data-uinfo="${u.id}" title="Infos de connexion">🔗</button>
        <select class="small" data-uext="${u.id}" title="Prolonger"><option value="">+ Prolonger</option><option value="1">+1 jour</option><option value="30">+1 mois</option><option value="90">+3 mois</option><option value="365">+12 mois</option><option value="0">Illimité</option></select>
        <button class="btn small" data-uconn="${u.id}" data-max="${u.max_connections}" title="Connexions max">👥</button>
        <button class="btn small" data-utoggle="${u.id}" data-en="${u.enabled}" title="Activer / désactiver">${u.enabled ? "⏸" : "▶"}</button>
        <button class="btn small danger" data-udel="${u.id}" title="Supprimer">🗑</button>
      </td>
    </tr>`).join("") : `<tr><td colspan="8" class="muted">Aucune ligne.</td></tr>`);
  $$("[data-uinfo]").forEach((b) => (b.onclick = () => showCreds(usersCache.find((u) => u.id == b.dataset.uinfo))));
  $$("[data-uext]").forEach((s) => (s.onchange = act(async () => {
    if (s.value === "") return;
    const body = s.value === "0" ? { exp_date: null } : { duration_days: Number(s.value) };
    await api(`/api/users/${s.dataset.uext}`, { method: "PUT", body }); toast("Ligne prolongée"); loaders.users();
  })));
  $$("[data-uconn]").forEach((b) => (b.onclick = act(async () => {
    const v = prompt("Nombre de connexions simultanées :", b.dataset.max); if (!v) return;
    await api(`/api/users/${b.dataset.uconn}`, { method: "PUT", body: { max_connections: Number(v) } }); loaders.users();
  })));
  $$("[data-utoggle]").forEach((b) => (b.onclick = act(async () => { await api(`/api/users/${b.dataset.utoggle}`, { method: "PUT", body: { enabled: b.dataset.en === "1" ? 0 : 1 } }); loaders.users(); })));
  $$("[data-udel]").forEach((b) => (b.onclick = act(async () => { if (!confirm("Supprimer cette ligne ?")) return; await api(`/api/users/${b.dataset.udel}`, { method: "DELETE" }); loaders.users(); })));
}
let baseUrl = "";
function showCreds(u) {
  const box = $("#newUser");
  box.innerHTML = `<div class="row between"><h3>🔑 Ligne ${esc(u.username)}</h3><button class="btn small" id="closeCreds">✕</button></div>${credsBlock(u, baseUrl)}
    <p class="muted small">Expire : ${u.exp_date ? fmtDate(u.exp_date) : "jamais"} — ${u.max_connections} connexion(s)</p>`;
  box.classList.remove("hidden"); $("#closeCreds").onclick = () => box.classList.add("hidden");
  box.scrollIntoView({ behavior: "smooth", block: "center" });
}
loaders.users = async () => {
  const [users, stats] = await Promise.all([api("/api/users"), api("/api/stats")]);
  usersCache = users; baseUrl = stats.base_url; renderUsers();
};
$("#userSearch").oninput = renderUsers;
$("#userForm").addEventListener("submit", act(async (e) => {
  e.preventDefault();
  const f = new FormData(e.target);
  const body = Object.fromEntries(f);
  ["allow_live", "allow_movie", "allow_series", "is_trial"].forEach((k) => (body[k] = f.get(k) ? 1 : 0));
  body.duration_days = Number(body.duration_days); body.max_connections = Number(body.max_connections);
  const u = await api("/api/users", { method: "POST", body });
  e.target.reset(); await loaders.users(); showCreds(u); toast("✔ Ligne créée");
}));

/* ---------------------------------------------------------------- test player */
let hls = null, ts = null;
function stopPlayer() {
  if (hls) { hls.destroy(); hls = null; }
  if (ts) { try { ts.destroy(); } catch (_) {} ts = null; }
  const v = $("#video"); v.pause(); v.removeAttribute("src"); v.load();
}
function openPlayer(title) {
  stopPlayer();
  $("#player").classList.remove("hidden");
  $("#playerTitle").textContent = "▶ " + title;
}
function play(kind, id, title, hint) {
  openPlayer(title);
  $("#playerMsg").textContent = "Chargement…";
  const v = $("#video"), src = `/api/play/${kind}/${id}`;
  const fail = (why) => ($("#playerMsg").textContent = "❌ Ce flux ne fonctionne pas actuellement (" + why + "). Essaie une autre chaîne ou lance la vérification des flux.");
  v.onplaying = () => ($("#playerMsg").textContent = "✅ Le flux fonctionne.");
  v.onerror = () => fail("format non lisible par le navigateur ou source hors ligne");
  const playTs = () => {
    if (!(window.mpegts && mpegts.isSupported())) return fail("format non supporté");
    ts = mpegts.createPlayer({ type: "mpegts", isLive: true, url: src });
    ts.on(mpegts.Events.ERROR, (t, d) => fail(d || t));
    ts.attachMediaElement(v); ts.load(); ts.play();
  };
  if (kind !== "l") { v.src = src; return; }
  if (hint !== "ts" && window.Hls && Hls.isSupported()) {
    hls = new Hls();
    hls.on(Hls.Events.ERROR, (_, d) => {
      if (!d.fatal) return;
      if (d.details === "manifestParsingError") { hls.destroy(); hls = null; playTs(); } else fail(d.details);
    });
    hls.loadSource(src); hls.attachMedia(v);
  } else if (v.canPlayType("application/vnd.apple.mpegurl") && hint !== "ts") {
    v.src = src;
  } else playTs();
}
$("#playerClose").onclick = () => { stopPlayer(); $("#player").classList.add("hidden"); $("#episodes").innerHTML = ""; };
async function openSeries(id, name) {
  $("#episodes").innerHTML = "";
  openPlayer(name); $("#playerMsg").textContent = "Chargement des épisodes…";
  const eps = await api(`/api/series/${id}/episodes`);
  if (!eps.length) { $("#playerMsg").textContent = "Aucun épisode trouvé pour cette série."; return; }
  $("#playerMsg").textContent = `${eps.length} épisode(s) — clique pour lire`;
  $("#episodes").innerHTML = eps.map((e) => `<button class="btn small" data-ep="${e.id}" title="${esc(e.title)}">S${e.season}E${e.episode_num}</button>`).join("");
  $$("[data-ep]").forEach((b) => (b.onclick = () => play("e", b.dataset.ep, `${name} — ${b.title}`)));
}

/* ---------------------------------------------------------------- content */
const cstate = { type: "live", cat: null, page: 1, cats: [] };
$$(".subtabs button").forEach((b) => (b.onclick = () => {
  $$(".subtabs button").forEach((x) => x.classList.toggle("active", x === b));
  Object.assign(cstate, { type: b.dataset.ctype, cat: null, page: 1 }); act(loaders.content)();
}));
function renderCats() {
  const q = $("#catSearch").value.toLowerCase();
  $("#catList").innerHTML = `<li class="${cstate.cat ? "" : "sel"}" data-cat="">Toutes</li>` + cstate.cats.filter((c) => !q || c.name.toLowerCase().includes(q)).map((c) => `
    <li class="${cstate.cat == c.id ? "sel" : ""}" data-cat="${c.id}">
      <input type="checkbox" data-catchk="${c.id}" ${c.enabled ? "checked" : ""} title="Visible pour les clients">
      <span>${esc(c.name)}</span><span class="n">${fmtNum(c.count)}</span></li>`).join("");
  $$("#catList li").forEach((li) => (li.onclick = (e) => {
    if (e.target.matches("input")) return;
    cstate.cat = li.dataset.cat || null; cstate.page = 1; renderCats(); act(loadStreams)();
  }));
  $$("[data-catchk]").forEach((c) => (c.onchange = act(async () => {
    await api(`/api/categories/${c.dataset.catchk}`, { method: "PUT", body: { enabled: c.checked ? 1 : 0 } });
    cstate.cats.find((x) => x.id == c.dataset.catchk).enabled = c.checked ? 1 : 0;
  })));
}
$("#catSearch").oninput = renderCats;
$("#catAllOn").onclick = act(async () => { await api("/api/categories/bulk", { method: "POST", body: { type: cstate.type, enabled: 1 } }); loaders.content(); });
$("#catAllOff").onclick = act(async () => { await api("/api/categories/bulk", { method: "POST", body: { type: cstate.type, enabled: 0 } }); loaders.content(); });

async function loadStreams() {
  const search = encodeURIComponent($("#streamSearch").value);
  if (cstate.type === "series") {
    const r = await api(`/api/series?search=${search}&page=${cstate.page}`);
    $("#streamTotal").textContent = `${fmtNum(r.total)} série(s)`;
    $("#streamsTable").innerHTML = `<tr><th></th><th>Série</th><th>Catégorie</th><th>Épisodes</th><th>Source</th><th>Tester</th></tr>` + r.items.map((s) => `
      <tr><td>${s.cover ? `<img class="logo" loading="lazy" src="${esc(s.cover)}">` : ""}</td><td>${esc(s.name)} <span class="muted small">${esc(s.year)}</span></td>
      <td class="small">${esc(s.category)}</td><td>${s.episodes_loaded ? s.episodes : '<span class="muted small">chargés à la 1re ouverture</span>'}</td><td class="small muted">${esc(s.source)}</td>
      <td><button class="btn small" data-series="${s.id}" data-name="${esc(s.name)}">▶</button></td></tr>`).join("");
    $$("[data-series]").forEach((b) => (b.onclick = act(() => openSeries(b.dataset.series, b.dataset.name))));
    return;
  }
  const r = await api(`/api/streams?type=${cstate.type}&search=${search}&page=${cstate.page}&status=${$("#streamStatus").value}${cstate.cat ? "&category_id=" + cstate.cat : ""}`);
  $("#streamTotal").textContent = `${fmtNum(r.total)} élément(s)`;
  const alive = (a) => (a === 1 ? '<span class="pill ok">OK</span>' : a === 0 ? '<span class="pill bad">Mort</span>' : '<span class="pill">?</span>');
  $("#streamsTable").innerHTML = `<tr><th></th><th>Nom</th><th>Catégorie</th>${cstate.type === "live" ? "<th>État</th>" : ""}<th>Source</th><th>Visible</th><th>Tester</th></tr>` + r.items.map((s) => `
    <tr><td>${s.logo ? `<img class="logo" loading="lazy" src="${esc(s.logo)}">` : ""}</td>
    <td>${esc(s.name)}<br><span class="muted small">${esc(s.url).slice(0, 70)}</span></td>
    <td class="small">${esc(s.category)}</td>${cstate.type === "live" ? `<td>${alive(s.alive)}</td>` : ""}
    <td class="small muted">${esc(s.source)}</td>
    <td><input type="checkbox" data-stream="${s.id}" ${s.enabled ? "checked" : ""}></td>
    <td><button class="btn small" data-play="${s.id}" data-name="${esc(s.name)}" data-c="${esc(s.container)}">▶</button></td></tr>`).join("");
  $$("[data-play]").forEach((b) => (b.onclick = () => play(cstate.type === "live" ? "l" : "m", b.dataset.play, b.dataset.name, b.dataset.c)));
  $$("[data-stream]").forEach((c) => (c.onchange = act(() => api(`/api/streams/${c.dataset.stream}`, { method: "PUT", body: { enabled: c.checked ? 1 : 0 } }))));
}
let searchT;
$("#streamSearch").oninput = () => { clearTimeout(searchT); searchT = setTimeout(() => { cstate.page = 1; act(loadStreams)(); }, 300); };
$("#streamStatus").onchange = () => { cstate.page = 1; act(loadStreams)(); };
$("#prevPage").onclick = () => { if (cstate.page > 1) { cstate.page--; $("#pageNum").textContent = cstate.page; act(loadStreams)(); } };
$("#nextPage").onclick = () => { cstate.page++; $("#pageNum").textContent = cstate.page; act(loadStreams)(); };
loaders.content = async () => {
  $("#pageNum").textContent = cstate.page;
  $("#streamStatus").classList.toggle("hidden", cstate.type !== "live");
  cstate.cats = await api(`/api/categories?type=${cstate.type}`);
  renderCats(); await loadStreams();
};

/* ---------------------------------------------------------------- connections */
loaders.connections = async () => {
  const rows = await api("/api/connections");
  $("#connTable").innerHTML = `<tr><th>Utilisateur</th><th>IP</th><th>Flux</th><th>Dernière activité</th><th></th></tr>` +
    (rows.length ? rows.map((c) => `<tr><td>${esc(c.username)}</td><td>${esc(c.ip)}</td><td>${esc(c.stream)}</td><td>${fmtDate(c.last_seen)}</td>
      <td><button class="btn small danger" data-kick="${c.user_id}">Déconnecter</button></td></tr>`).join("") : `<tr><td colspan="5" class="muted">Aucune connexion active.</td></tr>`);
  $$("[data-kick]").forEach((b) => (b.onclick = act(async () => { await api(`/api/users/${b.dataset.kick}/kick`, { method: "POST" }); loaders.connections(); })));
};

/* ---------------------------------------------------------------- settings */
loaders.settings = async () => {
  const s = await api("/api/settings");
  const f = $("#settingsForm");
  Object.entries(s).forEach(([k, v]) => { if (f.elements[k]) f.elements[k].value = v; });
  $("#adminForm").elements.username.value = s.admin_user;
  $("#mediaDir").textContent = s.media_dir;
  $("#srvName").textContent = s.server_name || "Panel IPTV";
};
$("#settingsForm").addEventListener("submit", act(async (e) => {
  e.preventDefault(); await api("/api/settings", { method: "PUT", body: Object.fromEntries(new FormData(e.target)) }); toast("✔ Enregistré"); loaders.settings();
}));
$("#adminForm").addEventListener("submit", act(async (e) => {
  e.preventDefault(); await api("/api/settings/admin", { method: "POST", body: Object.fromEntries(new FormData(e.target)) });
  e.target.elements.current.value = e.target.elements.password.value = ""; $("#warnDefault").classList.add("hidden"); toast("✔ Identifiants admin modifiés");
}));

boot().catch((e) => toast(e.message));
