# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-21T12:57:00+00:00 ; durée 109.08 min ; blocs 73304477 → 73337207 (10192 vus)

## Connexion
- Requêtes RPC : 81845 ; erreurs : 0 ; latence p50/p95 : 191.6/946.5 ms
- Rafraîchissements d'état : 10192 ; âge des données au dernier bloc : 3.68 s ; changements de frais LP observés (pools à frais dynamiques) : 3223
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 11482 ; cycles déclenchés par événement : 4739 ; avance médiane sur le rafraîchissement multicall : 237 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,491.66 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 220 jetons, 11762 routes
- Par DEX : uniswap_v3 117, aerodrome 146, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3476 (énumérés 225, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1487.459317, 'cbBTC': 45127.548934, 'AERO': 0.395591}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,385,619 | 1,491.659466 | 73337222 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,810,276 | 0.033049 | 73337222 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,120,621 | 49.570692 | 73337222 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,309,819 | 0.033077 | 73337222 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,624,003 | 1,488.259020 | 73337222 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,452,820 | 0.000022 | 73337222 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,605,491 | 1,488.613287 | 73337222 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,549,858 | 0.033046 | 73337222 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,475,883 | 2.507437 | 73337222 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,371,513 | 1.000003 | 73337222 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,160,098 | 44,610.382086 | 73337222 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 107 | 1,767,862 | 1,488.606517 | 73337222 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,608,988 | 0.000022 | 73337222 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,669 | 0.867624 | 73337222 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,326,949 | 1,279,671.162473 | 73337222 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,275,457 | 49.648201 | 73337222 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,252,919 | 0.033094 | 73337222 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,249,935 | 0.033108 | 73337222 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,054,980 | 1,491.792407 | 73337222 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,053,577 | 87.540120 | 73337222 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,009,498 | 18.562430 | 73337222 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 995,081 | 0.000000 | 73337222 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 919,808 | 0.000022 | 73337222 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 912,036 | 0.005392 | 73337222 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 882,311 | 482.070926 | 73337222 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 837,261 | 3,734.466089 | 73337222 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 796,002 | 0.000000 | 73337222 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 775,497 | 32,018,580.530351 | 73337222 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 772,835 | 14,576.653083 | 73337222 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4590 | 762,249 | 24.409088 | 73337222 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | XDP/USDC | 100 | 671,482 | 0.012575 | 73337222 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 669,456 | 590,916.601015 | 73337222 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 659,316 | 0.000022 | 73337222 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | QUID/USDC | 100 | 637,491 | 0.036747 | 73337222 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 623,022 | 24,384,087.181248 | 73337222 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 617,976 | 0.099372 | 73337222 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/MORPHO | 3000 | 616,114 | 907.129569 | 73337222 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 613,754 | 92.530178 | 73337222 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 596,821 | 0.001683 | 73337222 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 567,977 | 0.000003 | 73337222 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 554,086 | 0.376686 | 73337222 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 543,132 | 1.001228 | 73337222 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 504,840 | 0.798482 | 73337222 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 494,189 | 4,397,549.835548 | 73337222 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 458,304 | 3,757.429803 | 73337222 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 455,589 | 0.025505 | 73337222 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 415,550 | 1,488.013682 | 73337222 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 412,623 | 587,528.747559 | 73337222 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 374,642 | 339.509676 | 73337222 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 11 | 370,492 | 1.001306 | 73337222 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 367,786 | 1,492.201986 | 73337222 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 347,354 | 0.000009 | 73337222 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 319,800 | 0.033051 | 73337222 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | AWE/USDC | 3000 | 312,662 | 0.040649 | 73337222 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/MORPHO | 10000 | 301,741 | 0.610679 | 73337222 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,489 | 1.357960 | 73337222 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/cbZEC | 10000 | 294,731 | 2.314692 | 73337222 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | WETH/SPX | 10000 | 288,102 | 6,116.930967 | 73337222 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 284,897 | 3,076,499.415099 | 73337222 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/AERO | 10000 | 275,772 | 3,763.279937 | 73337222 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 14930 ; routes examinées : 175606660 ; candidats optimisés : 71577 ; net attendu > 0 : 0 ; dernier cycle 149.0 ms
- Rejets (moteur) : {'spread_below_threshold': 171363815, 'liquidity_below_min': 1956146, 'borrow_bound_too_small': 206270, 'unquotable': 137236, 'negative_expected_net': 71577, 'cycle_budget_exhausted': 92}
- Enregistrements de la session : 12087 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 12087} ; motifs de rejet : {'negative_expected_net': 12087}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 73333440 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.001976 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0024 | -8.90 |
| 73333441 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.001976 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0024 | -8.90 |
| 73333441 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.001976 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0024 | -8.90 |
| 73333440 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 2.915363 USDC | 0.000528 USDC | 0.000000 USDC | 0.003154 USDC | -0.0024 | -9.01 |
| 73333441 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 2.915363 USDC | 0.000528 USDC | 0.000000 USDC | 0.003154 USDC | -0.0024 | -9.01 |
| 73333441 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 2.915363 USDC | 0.000528 USDC | 0.000000 USDC | 0.003154 USDC | -0.0024 | -9.01 |
| 73333436 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 2.755000 USDC | 0.000465 USDC | 0.000000 USDC | 0.003154 USDC | -0.0025 | -9.76 |
| 73333436 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 2.755000 USDC | 0.000465 USDC | 0.000000 USDC | 0.003154 USDC | -0.0025 | -9.76 |
| 73333437 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 2.755000 USDC | 0.000465 USDC | 0.000000 USDC | 0.003154 USDC | -0.0025 | -9.76 |
| 73333438 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 2.755000 USDC | 0.000465 USDC | 0.000000 USDC | 0.003154 USDC | -0.0025 | -9.76 |

## Fiabilité et décision
- Observations ghost : 9369 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
