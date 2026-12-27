# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-27T15:19:23+00:00 ; durée 82.23 min ; blocs 75947250 → 75971921 (6756 vus)

## Connexion
- Requêtes RPC : 62561 ; erreurs : 0 ; latence p50/p95 : 101.1/1,403.1 ms
- Rafraîchissements d'état : 6756 ; âge des données au dernier bloc : 3.91 s ; changements de frais LP observés (pools à frais dynamiques) : 2052
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 6798 ; cycles déclenchés par événement : 2179 ; avance médiane sur le rafraîchissement multicall : 146 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,595.82 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 374 pools, 217 jetons, 11654 routes
- Par DEX : uniswap_v3 115, aerodrome 147, aerodrome_slipstream 77, pancakeswap_v3 25, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 123 (rejetés 2) → 528 jetons ; pools candidats 3464 (énumérés 222, par paires 0), mesurés 376, sous le plancher de 10000.0 $ : 2 → gardés 374 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1584.126665, 'cbBTC': 49599.996884, 'AERO': 0.412475}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,911,256 | 1,595.816204 | 75971923 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,824,758 | 0.031989 | 75971923 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,640,419 | 49.275907 | 75971923 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,687,562 | 0.031984 | 75971923 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,998,779 | 1,595.397009 | 75971923 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,587,645 | 0.000020 | 75971923 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,779,099 | 1,594.901795 | 75971923 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,699,796 | 0.031976 | 75971923 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,629,198 | 0.997223 | 75971923 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,479,674 | 2.415385 | 75971923 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,154,021 | 51,331.142884 | 75971923 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 177 | 1,887,109 | 1,594.823176 | 75971923 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,773,974 | 0.000020 | 75971923 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,477,390 | 1,181,524.092251 | 75971923 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,041 | 0.863660 | 75971923 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,355,444 | 0.031998 | 75971923 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,352,862 | 0.030870 | 75971923 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,278,719 | 49.310661 | 75971923 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,164,407 | 0.000000 | 75971923 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,092,125 | 1,597.791793 | 75971923 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,062,658 | 16.145876 | 75971923 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,048,764 | 88.345373 | 75971923 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 568 | 1,008,242 | 0.000020 | 75971923 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 970,551 | 0.005369 | 75971923 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 939,259 | 483.971457 | 75971923 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/doginme | 10000 | 881,604 | 27,197,747.662246 | 75971923 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | WETH/AERO | 3000 | 879,800 | 3,848.195649 | 75971923 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 841,929 | 15,139.940145 | 75971923 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | DRB/WETH | 10000 | 837,248 | 0.000000 | 75971923 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 806,713 | 22.652322 | 75971923 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 732,786 | 0.000020 | 75971923 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 710,512 | 605,465.990590 | 75971923 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 684,032 | 23,486,886.074374 | 75971923 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 675,055 | 1,014.456771 | 75971923 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 649,398 | 0.037856 | 75971923 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 642,882 | 0.001598 | 75971923 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 617,292 | 0.010717 | 75971923 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | ELSA/USDC | 100 | 573,169 | 0.086457 | 75971923 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | USDC/NOCK | 3000 | 568,707 | 107.769319 | 75971923 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 563,217 | 0.393116 | 75971923 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 541,061 | 4,206,198.920366 | 75971923 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 540,136 | 0.798256 | 75971923 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | CRV/cbBTC | 3000 | 523,498 | 0.000003 | 75971923 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 510,631 | 1.000769 | 75971923 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 474,585 | 0.027113 | 75971923 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 472,345 | 3,843.424931 | 75971923 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 456,860 | 1,595.406483 | 75971923 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 436,017 | 608,848.268450 | 75971923 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 419,840 | 343.717808 | 75971923 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 400,934 | 1.963120 | 75971923 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 8 | 383,464 | 1.000744 | 75971923 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 376,947 | 0.000008 | 75971923 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | WETH/USDC | 3000 | 374,968 | 1,598.916385 | 75971923 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome | AWE/USDC | 3000 | 322,009 | 0.043116 | 75971923 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 317,543 | 0.319997 | 75971923 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,384 | 1.351532 | 75971923 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/MORPHO | 10000 | 291,656 | 0.638510 | 75971923 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 291,648 | 0.031991 | 75971923 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | WETH/USDC | 100 | 290,552 | 1,594.910746 | 75971923 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| uniswap_v3 | WETH/AERO | 10000 | 287,054 | 3,842.527397 | 75971923 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 8932 ; routes examinées : 104093528 ; candidats optimisés : 64359 ; net attendu > 0 : 0 ; dernier cycle 1955.3 ms
- Rejets (moteur) : {'spread_below_threshold': 101134832, 'liquidity_below_min': 1796988, 'negative_expected_net': 64359, 'cycle_budget_exhausted': 28059, 'unquotable': 330, 'borrow_bound_too_small': 30}
- Enregistrements de la session : 1872 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 1872} ; motifs de rejet : {'negative_expected_net': 1872}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 75953301 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 0.999999 USDC | -0.000058 USDC | 0.000000 USDC | 0.003584 USDC | -0.0034 | -36.42 |
| 75953301 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 0.999999 USDC | -0.000058 USDC | 0.000000 USDC | 0.003584 USDC | -0.0034 | -36.42 |
| 75953302 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 0.999999 USDC | -0.000058 USDC | 0.000000 USDC | 0.003584 USDC | -0.0034 | -36.42 |
| 75953303 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 0.999999 USDC | -0.000058 USDC | 0.000000 USDC | 0.003584 USDC | -0.0034 | -36.42 |
| 75953304 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 0.999999 USDC | -0.000058 USDC | 0.000000 USDC | 0.003584 USDC | -0.0034 | -36.42 |
| 75953304 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 0.999999 USDC | -0.000058 USDC | 0.000000 USDC | 0.003584 USDC | -0.0034 | -36.42 |
| 75953305 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 0.999999 USDC | -0.000058 USDC | 0.000000 USDC | 0.003584 USDC | -0.0034 | -36.42 |
| 75953306 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 0.999999 USDC | -0.000058 USDC | 0.000000 USDC | 0.003584 USDC | -0.0034 | -36.42 |
| 75953301 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 0.999999 USDC | -0.000149 USDC | 0.000000 USDC | 0.003584 USDC | -0.0034 | -37.33 |
| 75953301 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 0.999999 USDC | -0.000149 USDC | 0.000000 USDC | 0.003584 USDC | -0.0034 | -37.33 |

## Fiabilité et décision
- Observations ghost : 9434 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
