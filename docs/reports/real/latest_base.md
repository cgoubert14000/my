# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-20T19:20:45+00:00 ; durée 127.97 min ; blocs 72981923 → 73020302 (7376 vus)

## Connexion
- Requêtes RPC : 75148 ; erreurs : 28 ; latence p50/p95 : 668.2/1,793.0 ms
- Rafraîchissements d'état : 7376 ; âge des données au dernier bloc : 9.17 s ; changements de frais LP observés (pools à frais dynamiques) : 3465
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 9450 ; cycles déclenchés par événement : 3465 ; avance médiane sur le rafraîchissement multicall : 403 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,551.26 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 388 pools, 226 jetons, 12198 routes
- Par DEX : uniswap_v3 117, aerodrome 150, aerodrome_slipstream 84, pancakeswap_v3 27, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 128 (rejetés 2) → 533 jetons ; pools candidats 3497 (énumérés 231, par paires 0), mesurés 391, sous le plancher de 10000.0 $ : 3 → gardés 388 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1543.333687, 'cbBTC': 46766.536829, 'AERO': 0.414939}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,599,105 | 1,551.263857 | 73020331 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,486,568 | 0.033133 | 73020331 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,415,546 | 49.431778 | 73020331 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,612,379 | 0.033066 | 73020331 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,763,873 | 1,553.590124 | 73020331 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,424,367 | 0.000021 | 73020331 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,740,473 | 0.033133 | 73020331 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,684,453 | 1,553.152061 | 73020331 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,542,178 | 2.384048 | 73020331 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,459,979 | 1.000003 | 73020331 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,236,186 | 45,019.285690 | 73020331 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 200 | 1,837,785 | 1,553.309319 | 73020331 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,701,332 | 0.000021 | 73020331 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,383,039 | 1,274,001.397723 | 73020331 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,360,340 | 0.869297 | 73020331 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,331,242 | 49.500833 | 73020331 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,303,537 | 0.033083 | 73020331 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,263,925 | 0.031648 | 73020331 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,102,059 | 0.000000 | 73020331 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,075,784 | 1,550.903472 | 73020331 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,053,815 | 87.500460 | 73020331 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,018,327 | 18.120598 | 73020331 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | CLANKER/WETH | 10000 | 966,381 | 0.005528 | 73020331 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 544 | 954,613 | 0.000021 | 73020331 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 921,461 | 473.772116 | 73020331 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 876,852 | 3,699.888613 | 73020331 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 816,539 | 31,178,118.362469 | 73020331 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 816,117 | 0.000000 | 73020331 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 808,152 | 14,313.730722 | 73020331 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 712,154 | 26.732053 | 73020331 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/BRETT | 10000 | 696,835 | 589,332.803079 | 73020331 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 682,188 | 0.000021 | 73020331 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/TOSHI | 10000 | 650,076 | 24,245,730.668456 | 73020331 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 644,934 | 890.440011 | 73020331 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | ELSA/USDC | 100 | 632,834 | 0.103999 | 73020331 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | XDP/USDC | 100 | 631,719 | 0.011178 | 73020331 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | USDC/NOCK | 3000 | 623,001 | 89.803913 | 73020331 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 621,529 | 0.001696 | 73020331 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 618,088 | 0.034977 | 73020331 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | CRV/cbBTC | 3000 | 588,932 | 0.000003 | 73020331 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 558,962 | 0.379498 | 73020331 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 541,479 | 1.000725 | 73020331 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 525,013 | 0.798482 | 73020331 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 517,757 | 4,332,704.141316 | 73020331 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 479,299 | 3,703.398349 | 73020331 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 462,825 | 0.026100 | 73020331 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 430,051 | 1,553.796213 | 73020331 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 429,688 | 593,262.520379 | 73020331 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 387,208 | 343.707537 | 73020331 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | WETH/USDC | 3000 | 375,092 | 1,554.187030 | 73020331 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/USDT | 8 | 372,722 | 1.000678 | 73020331 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 361,577 | 0.000009 | 73020331 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 348,023 | 2.313725 | 73020331 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/MORPHO | 10000 | 316,491 | 0.573442 | 73020331 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | AWE/USDC | 3000 | 314,703 | 0.041182 | 73020331 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,493 | 1.357931 | 73020331 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 300,491 | 6,081.255449 | 73020331 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 291,934 | 3,152,680.780044 | 73020331 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/AERO | 10000 | 289,755 | 3,706.772481 | 73020331 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |
| aerodrome_slipstream | WETH/VVV | 8484 | 287,653 | 49.431537 | 73020331 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 10840 ; routes examinées : 132226320 ; candidats optimisés : 68141 ; net attendu > 0 : 0 ; dernier cycle 406.1 ms
- Rejets (moteur) : {'spread_below_threshold': 128434508, 'liquidity_below_min': 2207833, 'borrow_bound_too_small': 249341, 'negative_expected_net': 68141, 'cycle_budget_exhausted': 154}
- Enregistrements de la session : 1540 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 1540} ; motifs de rejet : {'negative_expected_net': 1540}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 73008420 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 1.084174 USDC | 0.000070 USDC | 0.000000 USDC | 0.003472 USDC | -0.0031 | -31.38 |
| 73008420 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 1.084174 USDC | 0.000070 USDC | 0.000000 USDC | 0.003472 USDC | -0.0031 | -31.38 |
| 73008421 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 1.084174 USDC | 0.000070 USDC | 0.000000 USDC | 0.003472 USDC | -0.0031 | -31.38 |
| 73008422 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 1.084174 USDC | 0.000070 USDC | 0.000000 USDC | 0.003472 USDC | -0.0031 | -31.38 |
| 73008422 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 1.084174 USDC | 0.000070 USDC | 0.000000 USDC | 0.003472 USDC | -0.0031 | -31.38 |
| 73008423 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 1.084174 USDC | 0.000070 USDC | 0.000000 USDC | 0.003472 USDC | -0.0031 | -31.38 |
| 73008424 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 1.084174 USDC | 0.000070 USDC | 0.000000 USDC | 0.003472 USDC | -0.0031 | -31.38 |
| 73008420 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.000744 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0031 | -29.58 |
| 73008420 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.000744 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0031 | -29.58 |
| 73008421 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.000744 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0031 | -29.58 |

## Fiabilité et décision
- Observations ghost : 9366 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
