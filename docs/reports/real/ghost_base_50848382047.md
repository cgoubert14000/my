# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-21T22:16:49+00:00 ; durée 322.77 min ; blocs 73408309 → 73505148 (21285 vus)

## Connexion
- Requêtes RPC : 213093 ; erreurs : 0 ; latence p50/p95 : 397.4/1,067.9 ms
- Rafraîchissements d'état : 21286 ; âge des données au dernier bloc : 3.88 s ; changements de frais LP observés (pools à frais dynamiques) : 7981
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 36330 ; cycles déclenchés par événement : 12739 ; avance médiane sur le rafraîchissement multicall : 336 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,478.41 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 379 pools, 220 jetons, 11714 routes
- Par DEX : uniswap_v3 115, aerodrome 146, aerodrome_slipstream 82, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3477 (énumérés 226, par paires 0), mesurés 381, sous le plancher de 10000.0 $ : 2 → gardés 379 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1483.647084, 'cbBTC': 45139.025306, 'AERO': 0.392918}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,104,818 | 1,478.405427 | 73505148 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,708,716 | 0.032939 | 73505148 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,004,862 | 50.315770 | 73505148 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,265,248 | 0.032890 | 73505148 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,594,092 | 1,482.094379 | 73505148 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,452,613 | 0.000022 | 73505148 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,596,863 | 1,482.216690 | 73505148 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,532,061 | 0.032952 | 73505148 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,416,773 | 2.594161 | 73505148 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,358,372 | 1.000003 | 73505148 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,146,716 | 44,369.138928 | 73505148 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 293 | 1,751,477 | 1,482.376545 | 73505148 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,648,780 | 0.000022 | 73505148 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,315,713 | 1,278,591.740793 | 73505148 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,265,399 | 50.254275 | 73505148 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,246,243 | 0.032894 | 73505148 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,234,870 | 0.034149 | 73505148 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,092,060 | 0.868483 | 73505148 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | USDC/SEND | 3000 | 1,053,163 | 87.608988 | 73505148 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,050,341 | 1,478.236586 | 73505148 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,006,639 | 18.712287 | 73505148 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 977,267 | 0.000000 | 73505148 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 948,299 | 0.005727 | 73505148 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 912,795 | 0.000022 | 73505148 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 874,059 | 483.058857 | 73505148 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 818,573 | 3,834.487192 | 73505148 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 779,474 | 0.000000 | 73505148 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 768,266 | 32,039,323.447842 | 73505148 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 766,831 | 14,668.290557 | 73505148 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4540 | 745,576 | 25.194663 | 73505148 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | XDP/USDC | 100 | 673,045 | 0.012635 | 73505148 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 664,152 | 589,230.621936 | 73505148 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 655,114 | 0.000022 | 73505148 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | QUID/USDC | 100 | 635,923 | 0.036589 | 73505148 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 618,838 | 24,293,690.274060 | 73505148 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 612,246 | 0.097640 | 73505148 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/MORPHO | 3000 | 607,546 | 929.182730 | 73505148 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 594,576 | 0.001689 | 73505148 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 590,626 | 99.918912 | 73505148 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | CRV/cbBTC | 3000 | 559,557 | 0.000003 | 73505148 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 536,508 | 0.353170 | 73505148 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 522,714 | 1.001494 | 73505148 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 500,339 | 0.798532 | 73505148 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 490,472 | 4,385,594.785624 | 73505148 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 448,574 | 3,806.770842 | 73505148 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 447,106 | 0.024819 | 73505148 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 412,063 | 1,482.028203 | 73505148 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 409,573 | 587,521.928005 | 73505148 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 370,337 | 343.642462 | 73505148 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 11 | 370,115 | 1.001408 | 73505148 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 366,149 | 1,482.108583 | 73505148 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 342,616 | 0.000009 | 73505148 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 317,060 | 0.032935 | 73505148 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | AWE/USDC | 3000 | 315,407 | 0.041366 | 73505148 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,360 | 1.358980 | 73505148 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/MORPHO | 10000 | 293,208 | 0.626068 | 73505148 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | WETH/SPX | 10000 | 290,028 | 5,929.166793 | 73505148 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/cbZEC | 10000 | 289,358 | 2.379855 | 73505148 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/DEGEN | 3000 | 281,345 | 3,100,075.084169 | 73505148 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | EURC/USDC | 500 | 274,202 | 1.070075 | 73505148 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |

## Recherche d'opportunités
- Cycles : 34024 ; routes examinées : 398557136 ; candidats optimisés : 216950 ; net attendu > 0 : 299 ; dernier cycle 1245.6 ms
- Rejets (moteur) : {'spread_below_threshold': 386971625, 'liquidity_below_min': 6418128, 'unquotable': 748528, 'negative_expected_net': 216651, 'borrow_bound_too_small': 34350, 'cycle_budget_exhausted': 385}
- Enregistrements de la session : 36028 ; net attendu > 0 : 68 ; simulés (eth_call de la vraie tx) : 3 (ok 3, échec 0) ; étiquettes ghost N+1 : 0/3 positives
- Décisions : {'REJECTED': 36028} ; motifs de rejet : {'below_safety_margin': 21, 'negative_expected_net': 35960, 'p_lower_below_threshold': 52, 'reliability_not_demonstrated': 16}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 73416293 | WETH→[aerodrome_slipstream]→USDC→[aerodrome]→VIRTUAL→[aerodrome_slipstream]→WETH | 0.058528 WETH | 0.000128 WETH | 0.000000 WETH | 0.000003 WETH | 0.000125 WETH (0.1702 €) | 0.000125 WETH | 21.34 | 0.014 (n=150) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 73416293 | USDC→[aerodrome]→VIRTUAL→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 86.457644 USDC | 0.188912 USDC | 0.000000 USDC | 0.004286 USDC | 0.184626 USDC (0.1699 €) | — | 21.35 | 0.014 (n=150) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 73416293 | WETH→[aerodrome_slipstream]→USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH | 0.057165 WETH | 0.000125 WETH | 0.000000 WETH | 0.000003 WETH | 0.000122 WETH (0.1669 €) | 0.000122 WETH | 21.43 | 0.014 (n=150) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 73416293 | USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 84.401287 USDC | 0.185320 USDC | 0.000000 USDC | 0.004286 USDC | 0.181034 USDC (0.1666 €) | — | 21.45 | 0.014 (n=150) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 73416293 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→VIRTUAL→[aerodrome_slipstream]→WETH | 0.058338 WETH | 0.000125 WETH | 0.000000 WETH | 0.000003 WETH | 0.000122 WETH (0.1662 €) | 0.000122 WETH | 20.90 | 0.220 (n=28) | REJECTED | reliability_not_demonstrated |
| 73416293 | USDC→[aerodrome]→VIRTUAL→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 86.059999 USDC | 0.184720 USDC | 0.000000 USDC | 0.004510 USDC | 0.180210 USDC (0.1658 €) | — | 20.94 | 0.220 (n=28) | REJECTED | reliability_not_demonstrated |
| 73416293 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH | 0.057054 WETH | 0.000123 WETH | 0.000000 WETH | 0.000003 WETH | 0.000120 WETH (0.1629 €) | — | 20.95 | 0.220 (n=28) | REJECTED | reliability_not_demonstrated |
| 73416293 | USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 84.055980 USDC | 0.181162 USDC | 0.000000 USDC | 0.004510 USDC | 0.176652 USDC (0.1625 €) | — | 21.02 | 0.220 (n=28) | REJECTED | reliability_not_demonstrated |
| 73416293 | WETH→[uniswap_v3]→USDC→[aerodrome]→VIRTUAL→[aerodrome_slipstream]→WETH | 0.057049 WETH | 0.000121 WETH | 0.000000 WETH | 0.000003 WETH | 0.000119 WETH (0.1615 €) | — | 20.78 | 0.014 (n=150) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 73416293 | USDC→[aerodrome]→VIRTUAL→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 84.301332 USDC | 0.179466 USDC | 0.000000 USDC | 0.004286 USDC | 0.175180 USDC (0.1612 €) | — | 20.78 | 0.014 (n=150) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 73416293 | WETH→[uniswap_v3]→USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH | 0.055686 WETH | 0.000119 WETH | 0.000000 WETH | 0.000003 WETH | 0.000116 WETH (0.1584 €) | — | 20.88 | 0.014 (n=150) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 73416293 | USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 82.294629 USDC | 0.176089 USDC | 0.000000 USDC | 0.004286 USDC | 0.171803 USDC (0.1581 €) | — | 20.88 | 0.014 (n=150) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 73416293 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→VIRTUAL→[aerodrome_slipstream]→WETH | 0.052655 WETH | 0.000107 WETH | 0.000000 WETH | 0.000003 WETH | 0.000104 WETH (0.1420 €) | — | 19.79 | 0.175 (n=78) | REJECTED | p_lower_below_threshold(0.17<0.75) |
| 73416293 | USDC→[aerodrome]→VIRTUAL→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 77.800751 USDC | 0.158210 USDC | 0.000000 USDC | 0.004286 USDC | 0.153924 USDC (0.1416 €) | — | 19.78 | 0.175 (n=78) | REJECTED | p_lower_below_threshold(0.17<0.75) |
| 73416293 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH | 0.051563 WETH | 0.000105 WETH | 0.000000 WETH | 0.000003 WETH | 0.000102 WETH (0.1394 €) | — | 19.84 | 0.175 (n=78) | REJECTED | p_lower_below_threshold(0.17<0.75) |
| 73416293 | USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 76.051629 USDC | 0.155419 USDC | 0.000000 USDC | 0.004286 USDC | 0.151133 USDC (0.1390 €) | — | 19.87 | 0.175 (n=78) | REJECTED | p_lower_below_threshold(0.17<0.75) |
| 73416293 | WETH→[uniswap_v3]→USDC→[aerodrome]→VIRTUAL→[aerodrome_slipstream]→WETH | 0.053083 WETH | 0.000103 WETH | 0.000000 WETH | 0.000003 WETH | 0.000101 WETH (0.1370 €) | — | 18.94 | 0.079 (n=235) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 73416293 | USDC→[aerodrome]→VIRTUAL→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 78.369630 USDC | 0.152859 USDC | 0.000000 USDC | 0.004286 USDC | 0.148573 USDC (0.1367 €) | — | 18.96 | 0.079 (n=235) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 73416293 | WETH→[uniswap_v3]→USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH | 0.051885 WETH | 0.000102 WETH | 0.000000 WETH | 0.000003 WETH | 0.000099 WETH (0.1344 €) | — | 19.01 | 0.079 (n=235) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 73416293 | USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 76.731215 USDC | 0.150021 USDC | 0.000000 USDC | 0.004286 USDC | 0.145735 USDC (0.1341 €) | — | 18.99 | 0.079 (n=235) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 73416293 | WETH→[uniswap_v2]→USDC→[aerodrome]→VIRTUAL→[aerodrome_slipstream]→WETH | 0.050300 WETH | 0.000099 WETH | 0.000000 WETH | 0.000003 WETH | 0.000097 WETH (0.1318 €) | — | 19.22 | 0.002 (n=5) | REJECTED | reliability_not_demonstrated |
| 73416293 | USDC→[aerodrome]→VIRTUAL→[aerodrome_slipstream]→WETH→[uniswap_v2]→USDC | 74.145323 USDC | 0.146629 USDC | 0.000000 USDC | 0.003826 USDC | 0.142803 USDC (0.1314 €) | — | 19.26 | 0.002 (n=5) | REJECTED | reliability_not_demonstrated |
| 73416293 | WETH→[uniswap_v2]→USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH | 0.049181 WETH | 0.000098 WETH | 0.000000 WETH | 0.000003 WETH | 0.000095 WETH (0.1295 €) | — | 19.32 | 0.002 (n=5) | REJECTED | reliability_not_demonstrated |
| 73416293 | USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH→[uniswap_v2]→USDC | 72.526656 USDC | 0.144154 USDC | 0.000000 USDC | 0.003826 USDC | 0.140328 USDC (0.1291 €) | — | 19.35 | 0.002 (n=5) | REJECTED | reliability_not_demonstrated |
| 73416293 | WETH→[aerodrome]→USDC→[aerodrome]→VIRTUAL→[aerodrome_slipstream]→WETH | 0.046748 WETH | 0.000097 WETH | 0.000000 WETH | 0.000003 WETH | 0.000095 WETH (0.1290 €) | — | 20.25 | 0.014 (n=150) | REJECTED | p_lower_below_threshold(0.01<0.75) |

## Fiabilité et décision
- Observations ghost : 9372 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
