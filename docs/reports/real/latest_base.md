# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-21T13:33:21+00:00 ; durée 145.43 min ; blocs 73304477 → 73348096 (13135 vus)

## Connexion
- Requêtes RPC : 105940 ; erreurs : 0 ; latence p50/p95 : 378.1/1,010.0 ms
- Rafraîchissements d'état : 13135 ; âge des données au dernier bloc : 7.57 s ; changements de frais LP observés (pools à frais dynamiques) : 4442
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 15799 ; cycles déclenchés par événement : 6332 ; avance médiane sur le rafraîchissement multicall : 311 ms
- Gaz : base fee 0.005009 gwei ; prix ETH (pool le plus profond) : 1,483.22 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 220 jetons, 11762 routes
- Par DEX : uniswap_v3 117, aerodrome 146, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3476 (énumérés 225, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1487.459317, 'cbBTC': 45127.548934, 'AERO': 0.395591}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,073,610 | 1,483.217835 | 73348114 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,651,693 | 0.032961 | 73348114 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,085,805 | 49.494034 | 73348114 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,286,859 | 0.033026 | 73348114 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,602,836 | 1,482.401838 | 73348114 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,446,202 | 0.000022 | 73348114 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,597,605 | 1,482.228547 | 73348114 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,539,834 | 0.032948 | 73348114 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,464,447 | 2.530762 | 73348114 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,364,336 | 1.000003 | 73348114 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,148,119 | 44,600.147152 | 73348114 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 123 | 1,755,723 | 1,482.230379 | 73348114 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,603,258 | 0.000022 | 73348114 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,651 | 0.867645 | 73348114 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,319,439 | 1,279,671.162473 | 73348114 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,267,958 | 49.585656 | 73348114 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,248,275 | 0.033011 | 73348114 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,247,401 | 0.033427 | 73348114 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,053,319 | 87.583014 | 73348114 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,051,995 | 1,483.602128 | 73348114 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,007,581 | 18.662568 | 73348114 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 989,734 | 0.000000 | 73348114 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 412 | 917,281 | 0.000022 | 73348114 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 914,998 | 0.005428 | 73348114 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 877,779 | 481.082552 | 73348114 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 830,863 | 3,754.329271 | 73348114 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 790,988 | 0.000000 | 73348114 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 771,108 | 32,018,580.530351 | 73348114 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 770,306 | 14,576.653083 | 73348114 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4525 | 764,610 | 24.311635 | 73348114 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | XDP/USDC | 100 | 677,074 | 0.012777 | 73348114 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 666,229 | 589,423.845187 | 73348114 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 657,468 | 0.000022 | 73348114 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | QUID/USDC | 100 | 632,503 | 0.036259 | 73348114 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 619,593 | 24,377,610.457312 | 73348114 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 616,599 | 0.098973 | 73348114 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | USDC/NOCK | 3000 | 613,165 | 92.708125 | 73348114 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/MORPHO | 3000 | 611,805 | 915.157097 | 73348114 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 595,641 | 0.001686 | 73348114 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 566,254 | 0.000003 | 73348114 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 553,312 | 0.375620 | 73348114 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 543,108 | 1.001306 | 73348114 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 501,983 | 0.798482 | 73348114 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 491,397 | 4,397,463.814264 | 73348114 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 454,893 | 3,757.429803 | 73348114 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 453,401 | 0.025328 | 73348114 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 413,467 | 1,482.418312 | 73348114 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4046 | 410,832 | 586,307.339811 | 73348114 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 373,026 | 340.633817 | 73348114 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 11 | 370,465 | 1.001316 | 73348114 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 366,744 | 1,485.016126 | 73348114 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 345,740 | 0.000009 | 73348114 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 318,738 | 0.032962 | 73348114 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | AWE/USDC | 3000 | 312,809 | 0.040688 | 73348114 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,489 | 1.357960 | 73348114 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/MORPHO | 10000 | 298,008 | 0.612404 | 73348114 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| uniswap_v3 | WETH/cbZEC | 10000 | 296,333 | 2.314692 | 73348114 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | WETH/SPX | 10000 | 287,046 | 6,092.466223 | 73348114 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 283,755 | 3,066,731.253999 | 73348114 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/AERO | 10000 | 273,318 | 3,763.279937 | 73348114 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 19466 ; routes examinées : 228959092 ; candidats optimisés : 111510 ; net attendu > 0 : 0 ; dernier cycle 400.2 ms
- Rejets (moteur) : {'spread_below_threshold': 222922133, 'liquidity_below_min': 2930562, 'unquotable': 237028, 'borrow_bound_too_small': 211021, 'negative_expected_net': 111510, 'cycle_budget_exhausted': 92}
- Enregistrements de la session : 45474 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 45474} ; motifs de rejet : {'negative_expected_net': 45474}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 73341359 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341360 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341360 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341356 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341357 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341359 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341358 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341325 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341326 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341327 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |

## Fiabilité et décision
- Observations ghost : 9369 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
