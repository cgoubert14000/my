# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-21T02:23:53+00:00 ; durée 198.13 min ; blocs 73087821 → 73147255 (13519 vus)

## Connexion
- Requêtes RPC : 126983 ; erreurs : 8 ; latence p50/p95 : 425.8/1,557.7 ms
- Rafraîchissements d'état : 13519 ; âge des données au dernier bloc : 7.39 s ; changements de frais LP observés (pools à frais dynamiques) : 5229
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 22193 ; cycles déclenchés par événement : 7438 ; avance médiane sur le rafraîchissement multicall : 278 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,516.36 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 224 jetons, 12064 routes
- Par DEX : uniswap_v3 116, aerodrome 150, aerodrome_slipstream 83, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3479 (énumérés 230, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1527.910853, 'cbBTC': 46122.955867, 'AERO': 0.406696}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,221,553 | 1,516.361489 | 73147275 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,143,933 | 0.032903 | 73147275 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,238,166 | 49.575795 | 73147275 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,465,624 | 0.032982 | 73147275 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,685,306 | 1,516.798345 | 73147275 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,443,858 | 0.000022 | 73147275 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,697,371 | 0.032896 | 73147275 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,648,894 | 1,516.474789 | 73147275 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,486,295 | 2.486622 | 73147275 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,421,414 | 1.000003 | 73147275 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,188,548 | 44,909.331836 | 73147275 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 193 | 1,793,055 | 1,516.687392 | 73147275 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,630,089 | 0.000022 | 73147275 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,357,722 | 0.868329 | 73147275 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,346,762 | 1,283,780.910752 | 73147275 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,298,615 | 49.534117 | 73147275 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,277,659 | 0.032957 | 73147275 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,256,450 | 0.032754 | 73147275 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,063,675 | 1,516.368825 | 73147275 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,053,610 | 87.534585 | 73147275 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,020,129 | 18.025181 | 73147275 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 998,255 | 0.000000 | 73147275 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 939,970 | 0.005448 | 73147275 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 472 | 937,229 | 0.000022 | 73147275 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 899,618 | 476.238355 | 73147275 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 846,579 | 3,769.504836 | 73147275 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 813,519 | 0.000000 | 73147275 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 791,616 | 14,468.611796 | 73147275 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 790,911 | 31,706,702.284726 | 73147275 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 688,366 | 28.003327 | 73147275 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/BRETT | 10000 | 678,630 | 595,943.361343 | 73147275 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 672,556 | 0.000022 | 73147275 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 649,507 | 0.011791 | 73147275 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | ELSA/USDC | 100 | 635,994 | 0.104995 | 73147275 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 632,168 | 24,461,211.904987 | 73147275 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 626,118 | 907.736174 | 73147275 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 617,452 | 91.425353 | 73147275 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 610,918 | 0.034308 | 73147275 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 610,239 | 0.001688 | 73147275 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 582,067 | 0.000003 | 73147275 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 556,175 | 0.380458 | 73147275 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 541,856 | 1.001060 | 73147275 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 513,200 | 0.798482 | 73147275 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 502,915 | 4,387,997.899529 | 73147275 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 464,003 | 3,742.501719 | 73147275 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 455,511 | 0.025459 | 73147275 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 421,647 | 1,517.257556 | 73147275 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4043 | 417,585 | 592,591.453352 | 73147275 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 376,985 | 347.223357 | 73147275 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 8 | 372,640 | 1.001048 | 73147275 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 370,848 | 1,521.245328 | 73147275 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 353,337 | 0.000009 | 73147275 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 316,916 | 2.293185 | 73147275 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 311,584 | 0.040370 | 73147275 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/MORPHO | 10000 | 305,765 | 0.593976 | 73147275 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,493 | 1.357931 | 73147275 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 291,062 | 6,193.274443 | 73147275 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 286,931 | 3,130,179.728369 | 73147275 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/AERO | 10000 | 278,282 | 3,745.405686 | 73147275 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |
| uniswap_v3 | EURC/USDC | 500 | 267,769 | 1.068467 | 73147275 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |

## Recherche d'opportunités
- Cycles : 20956 ; routes examinées : 252813184 ; candidats optimisés : 116634 ; net attendu > 0 : 0 ; dernier cycle 221.1 ms
- Rejets (moteur) : {'spread_below_threshold': 246099608, 'liquidity_below_min': 3603139, 'borrow_bound_too_small': 483970, 'negative_expected_net': 116634, 'cycle_budget_exhausted': 113}
- Enregistrements de la session : 14280 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 14280} ; motifs de rejet : {'negative_expected_net': 14280}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 73096249 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096249 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096269 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096270 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096270 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096271 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096272 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096273 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096297 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096298 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |

## Fiabilité et décision
- Observations ghost : 9369 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
