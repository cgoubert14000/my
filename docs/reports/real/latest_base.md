# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-26T21:10:14+00:00 ; durée 79.3 min ; blocs 75621377 → 75645178 (7112 vus)

## Connexion
- Requêtes RPC : 58134 ; erreurs : 0 ; latence p50/p95 : 180.3/999.0 ms
- Rafraîchissements d'état : 7112 ; âge des données au dernier bloc : 3.44 s ; changements de frais LP observés (pools à frais dynamiques) : 1066
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 4652 ; cycles déclenchés par événement : 1815 ; avance médiane sur le rafraîchissement multicall : 199 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,578.60 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 375 pools, 219 jetons, 11650 routes
- Par DEX : uniswap_v3 114, aerodrome 149, aerodrome_slipstream 77, pancakeswap_v3 25, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 125 (rejetés 2) → 530 jetons ; pools candidats 3475 (énumérés 224, par paires 0), mesurés 377, sous le plancher de 10000.0 $ : 2 → gardés 375 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1578.613533, 'cbBTC': 49424.916894, 'AERO': 0.408274}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,402,762 | 1,578.599205 | 75645179 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,530,976 | 0.031938 | 75645179 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,710,513 | 47.345679 | 75645179 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,627,535 | 0.031929 | 75645179 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,940,581 | 1,576.560389 | 75645179 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,506,030 | 0.000020 | 75645179 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,767,466 | 1,575.833258 | 75645179 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,671,836 | 0.031925 | 75645179 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,600,185 | 0.999519 | 75645179 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,474,020 | 2.429058 | 75645179 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,169,768 | 49,513.732907 | 75645179 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 138 | 1,874,718 | 1,575.978562 | 75645179 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,828,187 | 0.000020 | 75645179 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,357,458 | 0.029891 | 75645179 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,342,103 | 0.031934 | 75645179 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,314,692 | 1,460,035.056995 | 75645179 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,272,712 | 47.446798 | 75645179 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,097,200 | 0.863662 | 75645179 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v2 | WETH/USDC | 3000 | 1,086,154 | 1,578.710401 | 75645179 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,055,609 | 0.000000 | 75645179 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,046,280 | 88.765375 | 75645179 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,045,574 | 16.859814 | 75645179 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 412 | 1,000,225 | 0.000020 | 75645179 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 966,964 | 0.005417 | 75645179 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 930,283 | 481.477904 | 75645179 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 875,359 | 3,834.398594 | 75645179 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 846,232 | 0.000000 | 75645179 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 835,424 | 15,075.710294 | 75645179 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 819,102 | 32,378,954.626378 | 75645179 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4550 | 808,778 | 22.564038 | 75645179 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 727,338 | 0.000020 | 75645179 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 704,760 | 600,481.170657 | 75645179 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 684,350 | 23,039,124.525369 | 75645179 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 676,541 | 997.022506 | 75645179 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 653,646 | 0.038286 | 75645179 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 638,422 | 0.001606 | 75645179 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 601,437 | 0.010185 | 75645179 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | USDC/NOCK | 3000 | 597,457 | 97.647015 | 75645179 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | CRV/cbBTC | 3000 | 576,733 | 0.000003 | 75645179 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 575,139 | 0.409998 | 75645179 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | ELSA/USDC | 100 | 571,623 | 0.086091 | 75645179 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 534,306 | 0.798265 | 75645179 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 520,654 | 4,444,304.073666 | 75645179 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 511,288 | 1.000844 | 75645179 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 478,473 | 0.027432 | 75645179 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 468,465 | 3,839.595587 | 75645179 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 453,298 | 1,576.728307 | 75645179 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4064 | 433,381 | 603,989.414276 | 75645179 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 408,788 | 353.304383 | 75645179 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 398,547 | 1.948464 | 75645179 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 11 | 383,917 | 1.000919 | 75645179 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 374,116 | 0.000008 | 75645179 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | WETH/USDC | 3000 | 373,119 | 1,580.930353 | 75645179 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome | AWE/USDC | 3000 | 320,301 | 0.042660 | 75645179 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 318,184 | 0.321690 | 75645179 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| uniswap_v3 | WETH/USDC | 100 | 311,194 | 1,575.898228 | 75645179 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,385 | 1.351522 | 75645179 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/MORPHO | 10000 | 292,724 | 0.633977 | 75645179 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 288,841 | 0.031939 | 75645179 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | USDC/REPPO | 3000 | 285,841 | 55.596307 | 75645179 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |

## Recherche d'opportunités
- Cycles : 8925 ; routes examinées : 103976250 ; candidats optimisés : 124099 ; net attendu > 0 : 0 ; dernier cycle 1285.9 ms
- Rejets (moteur) : {'spread_below_threshold': 101901344, 'liquidity_below_min': 921332, 'negative_expected_net': 124099, 'borrow_bound_too_small': 21648, 'unquotable': 19844, 'cycle_budget_exhausted': 7643}
- Enregistrements de la session : 73856 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 73856} ; motifs de rejet : {'negative_expected_net': 73856}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 75631500 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 3.653583 USDC | 0.001582 USDC | 0.000000 USDC | 0.003547 USDC | -0.0018 | -5.38 |
| 75631337 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 3.653583 USDC | 0.001582 USDC | 0.000000 USDC | 0.003548 USDC | -0.0018 | -5.38 |
| 75631338 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 3.653583 USDC | 0.001582 USDC | 0.000000 USDC | 0.003548 USDC | -0.0018 | -5.38 |
| 75631339 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 3.653583 USDC | 0.001582 USDC | 0.000000 USDC | 0.003548 USDC | -0.0018 | -5.38 |
| 75631340 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 3.653583 USDC | 0.001582 USDC | 0.000000 USDC | 0.003548 USDC | -0.0018 | -5.38 |
| 75631363 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 3.653583 USDC | 0.001582 USDC | 0.000000 USDC | 0.003548 USDC | -0.0018 | -5.38 |
| 75631365 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 3.653583 USDC | 0.001582 USDC | 0.000000 USDC | 0.003548 USDC | -0.0018 | -5.38 |
| 75631364 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 3.653583 USDC | 0.001582 USDC | 0.000000 USDC | 0.003548 USDC | -0.0018 | -5.38 |
| 75631365 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 3.653583 USDC | 0.001582 USDC | 0.000000 USDC | 0.003548 USDC | -0.0018 | -5.38 |
| 75631366 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 3.653583 USDC | 0.001582 USDC | 0.000000 USDC | 0.003548 USDC | -0.0018 | -5.38 |

## Fiabilité et décision
- Observations ghost : 9434 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
