# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T10:35:32+00:00 ; durée 307.76 min ; blocs 66290424 → 66382743 (16045 vus)

## Connexion
- Requêtes RPC : 143900 ; erreurs : 8 ; latence p50/p95 : 596.3/1,363.5 ms
- Rafraîchissements d'état : 16046 ; âge des données au dernier bloc : 4.09 s ; changements de frais LP observés (pools à frais dynamiques) : 13825
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 36094 ; cycles déclenchés par événement : 10815 ; avance médiane sur le rafraîchissement multicall : 345 ms
- Gaz : base fee 0.041903 gwei ; prix ETH (pool le plus profond) : 1,378.93 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 370 pools, 228 jetons, 11366 routes
- Par DEX : uniswap_v3 105, aerodrome 155, aerodrome_slipstream 76, pancakeswap_v3 24, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3538 (énumérés 230, par paires 0), mesurés 373, sous le plancher de 10000.0 $ : 3 → gardés 370 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1412.148764, 'cbBTC': 45035.840348, 'AERO': 0.31355}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 70,509,309 | 1,378.933971 | 66382765 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,400,059 | 0.032242 | 66382765 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 5,927,958 | 62.437869 | 66382765 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,710,923 | 0.032316 | 66382765 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,287,779 | 1,379.074523 | 66382765 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,510,108 | 0.000023 | 66382765 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,752,437 | 0.032240 | 66382765 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,451,059 | 1,378.681509 | 66382765 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,340,071 | 3.353149 | 66382765 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,225,844 | 1.000031 | 66382765 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,017,686 | 43,699.324746 | 66382765 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 402 | 1,765,098 | 1,377.953890 | 66382765 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,463,772 | 0.853160 | 66382765 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2805 | 1,374,965 | 0.032303 | 66382765 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,273,792 | 1,186,750.070449 | 66382765 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,084,681 | 15.277376 | 66382765 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,061,119 | 62.494519 | 66382765 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,052,671 | 0.000000 | 66382765 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,040,946 | 89.677448 | 66382765 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 992,718 | 1,377.821004 | 66382765 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | USDC/VVV | 3000 | 981,196 | 0.045423 | 66382765 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 949,586 | 0.000023 | 66382765 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 874,224 | 0.005653 | 66382765 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 828,057 | 445.025783 | 66382765 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | USDC/cbBTC | 3000 | 824,650 | 0.000023 | 66382765 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 799,120 | 0.000023 | 66382765 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/AERO | 3000 | 755,221 | 4,618.580220 | 66382765 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 744,315 | 13,772.467141 | 66382765 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 724,355 | 31,101,093.187607 | 66382765 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 673,092 | 94.581291 | 66382765 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 669,107 | 0.000000 | 66382765 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 634,461 | 548,456.216188 | 66382765 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 613,724 | 0.010749 | 66382765 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 612,676 | 22,807,756.818181 | 66382765 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | WETH/USDC | 3000 | 585,336 | 1,378.640518 | 66382765 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| pancakeswap_v3 | QUID/USDC | 100 | 582,369 | 0.031930 | 66382765 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 570,831 | 0.001714 | 66382765 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 541,474 | 0.079889 | 66382765 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 5000 | 501,838 | 39.498153 | 66382765 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 468,177 | 1,380.117528 | 66382765 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/wstETH | 3000 | 466,830 | 0.803012 | 66382765 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 453,547 | 4,424,875.175391 | 66382765 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | WETH/USDC | 10000 | 405,776 | 1,367.880557 | 66382765 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| aerodrome | WETH/AERO | 10000 | 400,867 | 4,595.569934 | 66382765 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | TIG/USDC | 10000 | 399,611 | 0.201701 | 66382765 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome_slipstream | WETH/BRETT | 4154 | 394,868 | 552,208.063753 | 66382765 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/MORPHO | 3000 | 392,258 | 1,045.947679 | 66382765 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | FLOCK/USDC | 3000 | 385,776 | 0.020221 | 66382765 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v2 | WETH/NPC | 3000 | 385,696 | 164,366.972170 | 66382765 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 349,591 | 0.032243 | 66382765 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/MAI (stable) | 3000 | 348,859 | 1.361247 | 66382765 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/UNI | 10000 | 311,582 | 369.323009 | 66382765 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 303,050 | 1.749062 | 66382765 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 300,921 | 0.000007 | 66382765 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 297,644 | 0.036838 | 66382765 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 285,615 | 1.004414 | 66382765 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/DEGEN | 3000 | 275,538 | 2,639,619.643629 | 66382765 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | WETH/SPX | 10000 | 275,348 | 6,134.637118 | 66382765 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/REPPO | 3000 | 268,918 | 155.692008 | 66382765 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome_slipstream | WETH/VVV | 2769 | 264,493 | 62.483767 | 66382765 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 26859 ; routes examinées : 301039876 ; candidats optimisés : 146454 ; net attendu > 0 : 116 ; dernier cycle 320.1 ms
- Rejets (moteur) : {'spread_below_threshold': 290210159, 'liquidity_below_min': 6993990, 'negative_expected_net': 146338, 'borrow_bound_too_small': 35958, 'cycle_budget_exhausted': 36}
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
