# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-27T00:53:23+00:00 ; durée 302.44 min ; blocs 75621377 → 75712107 (28029 vus)

## Connexion
- Requêtes RPC : 230255 ; erreurs : 0 ; latence p50/p95 : 178.6/1,031.6 ms
- Rafraîchissements d'état : 28029 ; âge des données au dernier bloc : 5.68 s ; changements de frais LP observés (pools à frais dynamiques) : 4869
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 25204 ; cycles déclenchés par événement : 9041 ; avance médiane sur le rafraîchissement multicall : 196 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,577.32 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 375 pools, 219 jetons, 11650 routes
- Par DEX : uniswap_v3 114, aerodrome 149, aerodrome_slipstream 77, pancakeswap_v3 25, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 125 (rejetés 2) → 530 jetons ; pools candidats 3475 (énumérés 224, par paires 0), mesurés 377, sous le plancher de 10000.0 $ : 2 → gardés 375 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1578.613533, 'cbBTC': 49424.916894, 'AERO': 0.408274}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,379,327 | 1,577.324914 | 75712125 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,480,580 | 0.032014 | 75712125 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,696,771 | 47.438215 | 75712125 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,608,156 | 0.031934 | 75712125 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,938,760 | 1,578.873301 | 75712125 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,617,004 | 0.000020 | 75712125 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,780,965 | 1,578.290557 | 75712125 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,666,252 | 0.032025 | 75712125 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,592,451 | 0.998714 | 75712125 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,462,634 | 2.450549 | 75712125 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,168,261 | 49,502.576116 | 75712125 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 154 | 1,871,960 | 1,578.384888 | 75712125 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,757,136 | 0.000020 | 75712125 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,356,123 | 0.030162 | 75712125 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,338,931 | 0.031950 | 75712125 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,313,508 | 1,460,307.174485 | 75712125 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,252,315 | 47.446798 | 75712125 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,097,200 | 0.863662 | 75712125 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v2 | WETH/USDC | 3000 | 1,085,726 | 1,577.257135 | 75712125 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,054,221 | 0.000000 | 75712125 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,046,280 | 88.765375 | 75712125 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,045,555 | 16.860729 | 75712125 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 448 | 997,513 | 0.000020 | 75712125 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 965,906 | 0.005415 | 75712125 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 930,410 | 479.693227 | 75712125 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 870,541 | 3,869.687299 | 75712125 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 845,993 | 0.000000 | 75712125 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 835,488 | 30,330,205.430170 | 75712125 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 835,006 | 14,960.115189 | 75712125 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 794,163 | 23.154541 | 75712125 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 725,373 | 0.000020 | 75712125 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 703,766 | 601,578.477136 | 75712125 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 677,356 | 23,420,039.033071 | 75712125 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 672,689 | 1,001.374631 | 75712125 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 656,491 | 0.038573 | 75712125 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 635,242 | 0.001600 | 75712125 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 627,075 | 0.011047 | 75712125 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | USDC/NOCK | 3000 | 581,817 | 102.967535 | 75712125 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 572,305 | 0.405976 | 75712125 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | ELSA/USDC | 100 | 567,456 | 0.085048 | 75712125 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 557,689 | 0.000003 | 75712125 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 533,874 | 0.798265 | 75712125 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 527,652 | 4,320,459.480632 | 75712125 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 512,788 | 1.000854 | 75712125 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 476,081 | 0.027230 | 75712125 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 466,221 | 3,841.741290 | 75712125 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 453,005 | 1,579.030529 | 75712125 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 432,594 | 603,780.731923 | 75712125 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 410,771 | 349.840264 | 75712125 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 397,474 | 1.953728 | 75712125 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 11 | 383,914 | 1.000811 | 75712125 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 372,792 | 1,583.077549 | 75712125 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 372,170 | 0.000008 | 75712125 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 324,536 | 0.043796 | 75712125 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 317,808 | 0.322287 | 75712125 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,385 | 1.351522 | 75712125 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/USDC | 100 | 291,554 | 1,578.356845 | 75712125 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| uniswap_v3 | USDC/MORPHO | 10000 | 291,393 | 0.633977 | 75712125 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 288,069 | 0.032011 | 75712125 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | USDC/REPPO | 3000 | 284,429 | 56.185446 | 75712125 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |

## Recherche d'opportunités
- Cycles : 37069 ; routes examinées : 431853850 ; candidats optimisés : 280124 ; net attendu > 0 : 0 ; dernier cycle 1245.0 ms
- Rejets (moteur) : {'spread_below_threshold': 422282255, 'liquidity_below_min': 5086842, 'negative_expected_net': 280124, 'cycle_budget_exhausted': 25413, 'borrow_bound_too_small': 21890, 'unquotable': 20086}
- Enregistrements de la session : 75675 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 75675} ; motifs de rejet : {'negative_expected_net': 75675}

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
