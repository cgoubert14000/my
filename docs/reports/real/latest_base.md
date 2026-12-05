# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T07:32:41+00:00 ; durée 124.9 min ; blocs 66290424 → 66327891 (6313 vus)

## Connexion
- Requêtes RPC : 57917 ; erreurs : 0 ; latence p50/p95 : 456.8/1,906.6 ms
- Rafraîchissements d'état : 6313 ; âge des données au dernier bloc : 8.01 s ; changements de frais LP observés (pools à frais dynamiques) : 5756
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 15848 ; cycles déclenchés par événement : 4627 ; avance médiane sur le rafraîchissement multicall : 378 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,413.09 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 370 pools, 228 jetons, 11366 routes
- Par DEX : uniswap_v3 105, aerodrome 155, aerodrome_slipstream 76, pancakeswap_v3 24, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3538 (énumérés 230, par paires 0), mesurés 373, sous le plancher de 10000.0 $ : 3 → gardés 370 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1412.148764, 'cbBTC': 45035.840348, 'AERO': 0.31355}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,107,688 | 1,413.088958 | 66327924 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,438,281 | 0.031317 | 66327924 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,097,516 | 61.973279 | 66327924 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,946,311 | 0.031326 | 66327924 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,410,383 | 1,413.989941 | 66327924 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,663,228 | 0.000022 | 66327924 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,908,277 | 0.031311 | 66327924 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,512,864 | 1,413.915459 | 66327924 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,382,528 | 3.235119 | 66327924 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,250,764 | 1.000154 | 66327924 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,048,734 | 44,510.539624 | 66327924 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 363 | 1,805,644 | 1,413.889279 | 66327924 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,462,710 | 0.852912 | 66327924 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,433,029 | 0.031311 | 66327924 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,302,534 | 1,191,873.847087 | 66327924 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,089,113 | 61.759680 | 66327924 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,084,081 | 15.299033 | 66327924 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,077,660 | 0.000000 | 66327924 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,040,955 | 89.675923 | 66327924 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,004,096 | 1,412.556437 | 66327924 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | USDC/VVV | 3000 | 1,002,023 | 0.043826 | 66327924 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 974,911 | 0.000022 | 66327924 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 886,509 | 0.005582 | 66327924 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| uniswap_v3 | USDC/cbBTC | 3000 | 867,137 | 0.000022 | 66327924 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 851,585 | 437.257439 | 66327924 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 833,599 | 0.000022 | 66327924 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 781,494 | 13,982.663042 | 66327924 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 780,044 | 4,559.982282 | 66327924 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 739,122 | 31,472,529.984559 | 66327924 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 681,388 | 0.000000 | 66327924 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome | USDC/NOCK | 3000 | 673,728 | 94.402767 | 66327924 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 649,048 | 551,186.209740 | 66327924 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 624,684 | 23,000,666.415287 | 66327924 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 620,408 | 0.010972 | 66327924 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 596,797 | 0.001684 | 66327924 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | WETH/USDC | 3000 | 592,574 | 1,412.690384 | 66327924 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| pancakeswap_v3 | QUID/USDC | 100 | 587,616 | 0.032356 | 66327924 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 549,961 | 0.081742 | 66327924 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4555 | 513,404 | 38.419712 | 66327924 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 488,831 | 1,413.981762 | 66327924 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/wstETH | 3000 | 478,174 | 0.803745 | 66327924 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 462,774 | 4,463,142.406733 | 66327924 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | WETH/USDC | 10000 | 413,602 | 1,402.784135 | 66327924 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| aerodrome | WETH/AERO | 10000 | 413,141 | 4,526.879987 | 66327924 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/MORPHO | 3000 | 407,373 | 1,020.299326 | 66327924 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 403,558 | 553,634.526395 | 66327924 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | FLOCK/USDC | 3000 | 400,671 | 0.021326 | 66327924 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v2 | WETH/NPC | 3000 | 396,722 | 163,143.195627 | 66327924 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| uniswap_v3 | TIG/USDC | 10000 | 395,834 | 0.197996 | 66327924 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 364,544 | 0.031317 | 66327924 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/MAI (stable) | 3000 | 348,859 | 1.361247 | 66327924 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/cbZEC | 10000 | 333,017 | 1.666196 | 66327924 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 318,067 | 369.621634 | 66327924 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 313,884 | 0.000007 | 66327924 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 300,768 | 0.037616 | 66327924 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 282,706 | 6,111.298263 | 66327924 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 279,051 | 2,700,452.741607 | 66327924 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 272,084 | 153.326933 | 66327924 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome_slipstream | WETH/VVV | 2739 | 271,791 | 61.991419 | 66327924 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | USDC/USDT | 100 | 268,210 | 1.002930 | 66327924 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |

## Recherche d'opportunités
- Cycles : 10939 ; routes examinées : 120093156 ; candidats optimisés : 43714 ; net attendu > 0 : 4 ; dernier cycle 659.5 ms
- Rejets (moteur) : {'spread_below_threshold': 115520858, 'liquidity_below_min': 3051626, 'negative_expected_net': 43710, 'borrow_bound_too_small': 11609, 'cycle_budget_exhausted': 9}
- Enregistrements de la session : 4760 ; net attendu > 0 : 4 ; simulés (eth_call de la vraie tx) : 2 (ok 0, échec 2) ; étiquettes ghost N+1 : 0/2 positives
- Décisions : {'REJECTED': 4760} ; motifs de rejet : {'below_safety_margin': 2, 'negative_expected_net': 4756, 'p_lower_below_threshold': 4, 'simulation_failed': 2}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66314142 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.030940 WETH | 0.000005 WETH | 0.000000 WETH | 0.000002 WETH | 0.000003 WETH (0.0038 €) | — | 0.96 | 0.117 (n=392) | REJECTED | below_safety_margin(2955047787861<6188077348726), p_lower_below_threshold(0.12<0.75) |
| 66314142 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.001097 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0037 €) | — | 0.82 | 0.117 (n=392) | REJECTED | below_safety_margin(9<21), p_lower_below_threshold(0.12<0.75) |
| 66314142 | USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 9.586906 USDC | 0.006665 USDC | 0.000000 USDC | 0.004071 USDC | 0.002594 USDC (0.0024 €) | — | 2.71 | 0.231 (n=98) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.23<0.75) |
| 66314142 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH | 0.006835 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0024 €) | — | 2.70 | 0.231 (n=98) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.23<0.75) |

## Fiabilité et décision
- Observations ghost : 9000 ; taux observé 0.243 ; borne inférieure crédible (0.9) 0.237 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.7% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
