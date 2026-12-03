# 📡 Panel IPTV — compatible Xtream Codes

Un panel IPTV auto-hébergé qui **agrège des sources IPTV gratuites et légales** (en majorité maintenues sur GitHub), et qui
**génère des lignes Xtream Codes** (URL serveur + utilisateur + mot de passe) utilisables dans toutes les applis IPTV :
IPTV Smarters, TiviMate, XCIPTV, OTT Navigator, Kodi, VLC (lien M3U)…

- 📺 **TV en direct** : jusqu'à 10 000+ chaînes (iptv-org, Free-TV, Pluto TV, Samsung TV Plus, Plex, Roku)
- 🎬 **Films** : des milliers de films du domaine public (Internet Archive) + tes propres fichiers
- 🎞️ **Séries** : séries TV classiques du domaine public (Internet Archive) + tes propres séries
- 🗓️ **Guide TV (EPG)** fusionné et filtré automatiquement
- 🔑 **Lignes Xtream** : durée (test 24 h → illimité), connexions max, accès live/films/séries, prolongation, suspension
- 🩺 **Vérification des flux** : teste chaque chaîne comme un vrai lecteur (playlist HLS → variante → 1er segment vidéo) et masque les flux morts
- 🔄 **Rafraîchissement automatique** des sources (toutes les 12 h par défaut)
- 🛡️ **Proxy HLS intégré** (pour les flux qui exigent un User-Agent / Referer, ou pour masquer les sources)

## 🚀 Installation

### Avec Docker (recommandé)

```bash
git clone https://github.com/cgoubert14000/my.git iptv-panel && cd iptv-panel
docker compose up -d --build
```

### Sur Windows (le plus simple pour tester)

1. Installe **Python** depuis https://www.python.org/downloads/ (coche **« Add python.exe to PATH »**).
2. Télécharge le code : https://github.com/cgoubert14000/my/archive/refs/heads/arena/9e4bdb6a-my.zip et dézippe-le.
3. Double-clique sur **`start.bat`** → le panel s'ouvre sur http://localhost:8080/admin.

Pour tester depuis ton téléphone / ta TV sur le même Wi-Fi : utilise l'IP locale du PC
(commande `ipconfig`, ex. `http://192.168.1.20:8080`) et autorise Python dans le pare-feu Windows.

### Sans Docker sur Linux / macOS (Python 3.10+)

```bash
./start.sh            # ou PORT=9000 ./start.sh
```

Ouvre ensuite **http://IP-DU-SERVEUR:8080/admin**. Identifiants par défaut : `admin` / `admin`
(ou les valeurs de `ADMIN_USER` / `ADMIN_PASSWORD` au premier démarrage). **Change-les tout de suite** dans *Paramètres*.

## 🧭 Prise en main (2 minutes)

1. **Sources** → *⚡ Ajouter toutes les recommandées* (ou choisis-les une par une dans le catalogue). L'import démarre tout seul.
2. **Tableau de bord** → *🩺 Vérifier les flux live* pour tester et masquer les chaînes mortes (optionnel mais conseillé).
3. **Lignes Xtream** → *Générer la ligne* : tu obtiens directement :
   - **URL serveur** : `http://IP-DU-SERVEUR:8080`
   - **Utilisateur / mot de passe**
   - **Lien M3U** : `http://IP:8080/get.php?username=XXX&password=YYY&type=m3u_plus&output=ts`
   - **EPG** : `http://IP:8080/xmltv.php?username=XXX&password=YYY`
4. Dans l'appli IPTV, choisis **« Xtream Codes API »** et saisis ces 3 infos.

> Si le panel est derrière un nom de domaine / reverse-proxy, renseigne l'**URL publique** dans *Paramètres*.

## 🖥️ Tester sur Windows avec ZedTV

[ZedTV](https://github.com/r00tmebaby/ZedTV-IPTV-Player-Recorder-Scraper) est un lecteur IPTV Windows open-source
compatible Xtream (testé avec ce panel : catégories, chaînes live et films OK — il ne gère pas les séries).

1. Télécharge `ZedTV-IPTV-Player-…-win64.zip` dans les [Releases](https://github.com/r00tmebaby/ZedTV-IPTV-Player-Recorder-Scraper/releases/latest), dézippe, lance l'exe.
2. Ajoute un compte **Xtream** : serveur `http://localhost:8080` (ou l'IP du PC), utilisateur et mot de passe d'une ligne du panel.

## 🧩 Sources intégrées

| Catégorie | Source | Dépôt |
|---|---|---|
| TV en direct | iptv-org — monde entier (≈ 10 000+ chaînes), France, langue française | [iptv-org/iptv](https://github.com/iptv-org/iptv) |
| TV en direct | Free-TV — chaînes free-to-air | [Free-TV/IPTV](https://github.com/Free-TV/IPTV) |
| TV gratuite (FAST) | Pluto TV (≈ 3 100), Samsung TV Plus (≈ 2 700), Plex (≈ 2 900), Roku (≈ 250) + EPG | [matthuisman/i.mjh.nz](https://github.com/matthuisman/i.mjh.nz) (flux via jmp2.uk) |
| Films | Internet Archive : Feature Films, Film Noir, SF & Horreur, Comédies, Muets, Dessins animés, Films VF | [archive.org](https://archive.org/details/feature_films) |
| Séries | Internet Archive : séries TV classiques | [archive.org](https://archive.org/details/classic_tv) |
| Perso | Dossier local `MEDIA_DIR` (films/ et series/) | — |

Tu peux aussi ajouter **n'importe quelle URL M3U** ou **importer un fichier M3U** (le format TXT `Catégorie,#genre#` / `Nom,URL`, utilisé par exemple par [iptv-api](https://github.com/Guovin/iptv-api), est aussi accepté). Le classement est automatique :
- extension vidéo (`.mp4`, `.mkv`…) → **Film**
- extension vidéo + `S01E02` / `1x02` dans le nom → **Épisode de série** (regroupé par série et saison)
- le reste → **Chaîne live**

Les doublons (même URL dans plusieurs sources) sont automatiquement ignorés.

### Tes propres films & séries

Monte ou copie tes fichiers dans `./media` (Docker) ou `data/media` (sans Docker), puis ajoute la source
*« Dossier local »* :

```
media/
├── films/
│   ├── Action/Mon film (2020).mp4      → catégorie « Action »
│   └── Autre film.mkv                   → catégorie « Films locaux »
└── series/
    └── Ma Série/
        ├── Saison 1/Ma.Serie.S01E01.mkv
        └── Saison 2/Ma.Serie.S02E01.mkv
```

Les fichiers locaux sont servis directement par le panel (avec prise en charge de l'avance rapide / Range).

## ⚙️ Paramètres utiles

| Paramètre | Rôle |
|---|---|
| URL publique | URL renvoyée aux applis (sinon détectée automatiquement) |
| Mode de diffusion | `auto` (redirection, proxy si nécessaire), `never` (redirection seule), `always` (tout passe par le panel) |
| Masquer les flux morts | cache les chaînes marquées « mortes » par la vérification |
| Rafraîchissement auto | intervalle en heures (0 = désactivé) |
| EPG manuel | URL(s) XMLTV prioritaires |
| Fenêtre de connexion | durée (s) pendant laquelle une connexion compte comme active (limite de connexions) |

Variables d'environnement : `DATA_DIR`, `MEDIA_DIR`, `ADMIN_USER`, `ADMIN_PASSWORD`, `SECRET_KEY`.

## 🔌 API Xtream implémentée

- `player_api.php` : infos utilisateur/serveur, `get_live_categories`, `get_live_streams`, `get_vod_categories`,
  `get_vod_streams`, `get_vod_info`, `get_series_categories`, `get_series`, `get_series_info`, `get_short_epg`
- `get.php` (M3U / M3U Plus, sortie `ts` ou `m3u8`) et `xmltv.php`
- Flux : `/live/u/p/ID.ts|m3u8`, `/movie/u/p/ID.ext`, `/series/u/p/ID.ext`, `/u/p/ID`

## ⚖️ Légalité

Ce panel est livré **uniquement avec des sources gratuites et légales** : chaînes free-to-air, chaînes FAST
officiellement gratuites, et films / séries du domaine public. Tu es responsable des sources que tu ajoutes toi-même :
ne revends pas d'accès et ne rediffuse pas de contenus protégés (chaînes payantes, films/séries récents) sans les droits.
