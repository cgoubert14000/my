# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T10:17:15+00:00 ; durée 289.48 min ; blocs 66290424 → 66377264 (15105 vus)

## Connexion
- Requêtes RPC : 135619 ; erreurs : 0 ; latence p50/p95 : 429.2/1,692.8 ms
- Rafraîchissements d'état : 15105 ; âge des données au dernier bloc : 7.65 s ; changements de frais LP observés (pools à frais dynamiques) : 12522
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 33719 ; cycles déclenchés par événement : 10357 ; avance médiane sur le rafraîchissement multicall : 305 ms
- Gaz : base fee 0.005004 gwei ; prix ETH (pool le plus profond) : 1,406.20 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 370 pools, 228 jetons, 11366 routes
- Par DEX : uniswap_v3 105, aerodrome 155, aerodrome_slipstream 76, pancakeswap_v3 24, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3538 (énumérés 230, par paires 0), mesurés 373, sous le plancher de 10000.0 $ : 3 → gardés 370 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1412.148764, 'cbBTC': 45035.840348, 'AERO': 0.31355}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,580,786 | 1,406.205519 | 66377288 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,239,866 | 0.031517 | 66377288 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,060,002 | 62.132959 | 66377288 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,895,672 | 0.031438 | 66377288 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,363,637 | 1,407.870676 | 66377288 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,632,297 | 0.000022 | 66377288 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,856,561 | 0.031524 | 66377288 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,496,355 | 1,407.307685 | 66377288 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,373,224 | 3.260117 | 66377288 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,321,397 | 1.000032 | 66377288 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,047,705 | 44,122.121904 | 66377288 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 115 | 1,796,711 | 1,407.338789 | 66377288 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,462,481 | 0.853158 | 66377288 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2575 | 1,420,326 | 0.031450 | 66377288 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,297,834 | 1,188,850.903128 | 66377288 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,093,444 | 14.964044 | 66377288 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,083,272 | 62.152254 | 66377288 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,072,105 | 0.000000 | 66377288 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,040,955 | 89.675923 | 66377288 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,002,437 | 1,406.465311 | 66377288 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | USDC/VVV | 3000 | 997,335 | 0.044126 | 66377288 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/cbBTC | 568 | 987,391 | 0.000022 | 66377288 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 906,048 | 0.005694 | 66377288 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| uniswap_v3 | USDC/cbBTC | 3000 | 861,838 | 0.000022 | 66377288 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 846,562 | 439.811176 | 66377288 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 832,692 | 0.000022 | 66377288 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/AERO | 3000 | 775,540 | 4,578.084948 | 66377288 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 773,119 | 13,945.987849 | 66377288 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 737,526 | 31,237,176.947337 | 66377288 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 681,725 | 0.000000 | 66377288 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome | USDC/NOCK | 3000 | 675,978 | 93.775363 | 66377288 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 649,179 | 543,191.317254 | 66377288 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 626,460 | 22,704,040.593314 | 66377288 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 616,936 | 0.010844 | 66377288 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | WETH/USDC | 3000 | 591,095 | 1,406.392632 | 66377288 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 589,341 | 0.001680 | 66377288 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 587,606 | 0.032358 | 66377288 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 553,660 | 0.082645 | 66377288 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 511,734 | 38.573378 | 66377288 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 476,611 | 1,407.938409 | 66377288 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/wstETH | 3000 | 476,061 | 0.803012 | 66377288 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 459,991 | 4,473,437.276345 | 66377288 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | WETH/USDC | 10000 | 412,076 | 1,396.430940 | 66377288 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| aerodrome | WETH/AERO | 10000 | 410,548 | 4,550.493473 | 66377288 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 404,703 | 545,399.071896 | 66377288 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | TIG/USDC | 10000 | 404,071 | 0.206248 | 66377288 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 401,902 | 1,037.999352 | 66377288 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | FLOCK/USDC | 3000 | 396,186 | 0.020992 | 66377288 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v2 | WETH/NPC | 3000 | 393,860 | 163,917.633260 | 66377288 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 361,131 | 0.031514 | 66377288 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/MAI (stable) | 3000 | 348,859 | 1.361247 | 66377288 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/UNI | 10000 | 317,758 | 369.323009 | 66377288 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 311,113 | 0.000007 | 66377288 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 310,150 | 1.730102 | 66377288 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 301,382 | 0.037769 | 66377288 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 282,129 | 1.003087 | 66377288 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 280,793 | 6,134.637118 | 66377288 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 278,181 | 2,691,272.552611 | 66377288 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2709 | 270,152 | 62.118193 | 66377288 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | USDC/REPPO | 3000 | 269,921 | 154.938280 | 66377288 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |

## Recherche d'opportunités
- Cycles : 25461 ; routes examinées : 285150208 ; candidats optimisés : 141360 ; net attendu > 0 : 50 ; dernier cycle 320.1 ms
- Rejets (moteur) : {'spread_below_threshold': 275160314, 'liquidity_below_min': 6581452, 'negative_expected_net': 141310, 'borrow_bound_too_small': 32788, 'cycle_budget_exhausted': 36}
- Enregistrements de la session : 28656 ; net attendu > 0 : 44 ; simulés (eth_call de la vraie tx) : 5 (ok 3, échec 2) ; étiquettes ghost N+1 : 3/5 positives
- Décisions : {'REJECTED': 28656} ; motifs de rejet : {'below_safety_margin': 32, 'negative_expected_net': 28612, 'p_lower_below_threshold': 44, 'simulation_failed': 2, 'stale_data': 8}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66360524 | WETH→[aerodrome]→LCAP→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.014278 WETH | 0.000010 WETH | 0.000000 WETH | 0.000003 WETH | 0.000007 WETH (0.0090 €) | 0.000007 WETH | 4.94 | 0.200 (n=144) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 66360524 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→LCAP→[aerodrome]→USDC | 19.585461 USDC | 0.014020 USDC | 0.000000 USDC | 0.004275 USDC | 0.009745 USDC (0.0090 €) | — | 4.98 | 0.200 (n=144) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 66360524 | WETH→[aerodrome]→LCAP→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.013107 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0075 €) | 0.000006 WETH | 4.50 | 0.192 (n=347) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 66360524 | USDC→[uniswap_v3]→WETH→[aerodrome]→LCAP→[aerodrome]→USDC | 18.191916 USDC | 0.012421 USDC | 0.000000 USDC | 0.004275 USDC | 0.008146 USDC (0.0075 €) | — | 4.48 | 0.192 (n=347) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 66360524 | WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.010595 WETH | 0.000008 WETH | 0.000000 WETH | 0.000003 WETH | 0.000005 WETH (0.0061 €) | 0.000005 WETH | 4.54 | 0.236 (n=1353) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66360524 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC | 14.596558 USDC | 0.011338 USDC | 0.000000 USDC | 0.004702 USDC | 0.006636 USDC (0.0061 €) | — | 4.55 | 0.236 (n=1353) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66360524 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.019121 WETH | 0.000008 WETH | 0.000000 WETH | 0.000003 WETH | 0.000005 WETH (0.0061 €) | — | 2.49 | 0.359 (n=170) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 66360524 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 26.316009 USDC | 0.011064 USDC | 0.000000 USDC | 0.004488 USDC | 0.006576 USDC (0.0060 €) | — | 2.50 | 0.359 (n=170) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 66360524 | WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.009915 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0051 €) | — | 4.06 | 0.347 (n=660) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 66360524 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC | 13.676266 USDC | 0.010255 USDC | 0.000000 USDC | 0.004702 USDC | 0.005553 USDC (0.0051 €) | — | 4.06 | 0.347 (n=660) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 66360524 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.016226 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0040 €) | — | 1.92 | 0.281 (n=255) | REJECTED | below_safety_margin(3107315850867<3245109174759), p_lower_below_threshold(0.28<0.75) |
| 66360524 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 22.206100 USDC | 0.008775 USDC | 0.000000 USDC | 0.004488 USDC | 0.004287 USDC (0.0039 €) | — | 1.93 | 0.281 (n=255) | REJECTED | below_safety_margin(4287<4441), p_lower_below_threshold(0.28<0.75) |
| 66314142 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.030940 WETH | 0.000005 WETH | 0.000000 WETH | 0.000002 WETH | 0.000003 WETH (0.0038 €) | — | 0.96 | 0.117 (n=392) | REJECTED | below_safety_margin(2955047787861<6188077348726), p_lower_below_threshold(0.12<0.75) |
| 66314142 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.001097 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0037 €) | — | 0.82 | 0.117 (n=392) | REJECTED | below_safety_margin(9<21), p_lower_below_threshold(0.12<0.75) |
| 66314142 | USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 9.586906 USDC | 0.006665 USDC | 0.000000 USDC | 0.004071 USDC | 0.002594 USDC (0.0024 €) | — | 2.71 | 0.231 (n=98) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.23<0.75) |
| 66314142 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH | 0.006835 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0024 €) | — | 2.70 | 0.231 (n=98) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.23<0.75) |
| 66359139 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→AERO→[aerodrome]→USDC | 56.308231 USDC | 0.006629 USDC | 0.000000 USDC | 0.004068 USDC | 0.002561 USDC (0.0024 €) | — | 0.45 | 0.359 (n=170) | REJECTED | below_safety_margin(2561<11261), p_lower_below_threshold(0.36<0.75) |
| 66359140 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→AERO→[aerodrome]→USDC | 56.308231 USDC | 0.006629 USDC | 0.000000 USDC | 0.004068 USDC | 0.002561 USDC (0.0024 €) | — | 0.45 | 0.359 (n=170) | REJECTED | below_safety_margin(2561<11261), p_lower_below_threshold(0.36<0.75) |
| 66359139 | cbBTC→[aerodrome_slipstream]→AERO→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC | 0.001133 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0021 €) | — | 0.44 | 0.359 (n=170) | REJECTED | below_safety_margin(5<22), p_lower_below_threshold(0.36<0.75) |
| 66359140 | cbBTC→[aerodrome_slipstream]→AERO→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC | 0.001133 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0021 €) | — | 0.44 | 0.359 (n=170) | REJECTED | below_safety_margin(5<22), p_lower_below_threshold(0.36<0.75) |
| 66359139 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.032597 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0013 €) | — | 0.32 | 0.288 (n=1731) | REJECTED | below_safety_margin(1029400687829<6519459482653), p_lower_below_threshold(0.29<0.75) |
| 66359140 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.032597 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0013 €) | — | 0.32 | 0.288 (n=1731) | REJECTED | below_safety_margin(1029400687829<6519459482653), p_lower_below_threshold(0.29<0.75) |
| 66359139 | cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000774 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0012 €) | — | 0.39 | 0.288 (n=1731) | REJECTED | below_safety_margin(3<15), p_lower_below_threshold(0.29<0.75) |
| 66359140 | cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000774 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0012 €) | — | 0.39 | 0.288 (n=1731) | REJECTED | below_safety_margin(3<15), p_lower_below_threshold(0.29<0.75) |
| 66359139 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 35.792900 USDC | 0.005536 USDC | 0.000000 USDC | 0.004261 USDC | 0.001275 USDC (0.0012 €) | — | 0.36 | 0.288 (n=1731) | REJECTED | below_safety_margin(1275<7158), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9003 ; taux observé 0.243 ; borne inférieure crédible (0.9) 0.237 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.7% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
