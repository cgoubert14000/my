# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-14T20:29:29+00:00 ; durée 264.46 min ; blocs 70369609 → 70448948 (21187 vus)

## Connexion
- Requêtes RPC : 182744 ; erreurs : 15 ; latence p50/p95 : 299.4/928.9 ms
- Rafraîchissements d'état : 21187 ; âge des données au dernier bloc : 4.61 s ; changements de frais LP observés (pools à frais dynamiques) : 9626
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 23588 ; cycles déclenchés par événement : 9491 ; avance médiane sur le rafraîchissement multicall : 280 ms
- Gaz : base fee 0.005001 gwei ; prix ETH (pool le plus profond) : 1,438.82 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 378 pools, 225 jetons, 10848 routes
- Par DEX : uniswap_v3 114, aerodrome 153, aerodrome_slipstream 76, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 130 (rejetés 2) → 535 jetons ; pools candidats 3504 (énumérés 228, par paires 0), mesurés 381, sous le plancher de 10000.0 $ : 3 → gardés 378 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1457.902852, 'cbBTC': 47048.216709, 'AERO': 0.335958}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,159,015 | 1,438.817946 | 70448964 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,075,970 | 0.030865 | 70448964 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,087,146 | 64.277362 | 70448964 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,074,727 | 0.030940 | 70448964 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,256,583 | 0.000021 | 70448964 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,252,030 | 1,435.181885 | 70448964 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,896,562 | 0.030853 | 70448964 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,490,863 | 1,435.497389 | 70448964 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,452,874 | 0.998480 | 70448964 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,329,286 | 3.027982 | 70448964 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,191,640 | 40,321.312841 | 70448964 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 193 | 1,727,610 | 1,435.327302 | 70448964 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,651,838 | 0.000021 | 70448964 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,361,252 | 0.864951 | 70448964 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,324,934 | 1,194,237.439076 | 70448964 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,270,237 | 0.030921 | 70448964 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,131,455 | 64.406122 | 70448964 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,107,182 | 0.044790 | 70448964 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,081,546 | 15.404153 | 70448964 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,040,288 | 89.790852 | 70448964 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,036,037 | 1,438.943291 | 70448964 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,012,972 | 0.000000 | 70448964 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 472 | 946,366 | 0.000021 | 70448964 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 944,371 | 0.005893 | 70448964 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 857,989 | 462.932399 | 70448964 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 787,042 | 14,987.743587 | 70448964 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 778,187 | 4,353.360384 | 70448964 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 738,689 | 33,082,235.364993 | 70448964 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4590 | 719,041 | 26.100628 | 70448964 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | DRB/WETH | 10000 | 704,560 | 0.000000 | 70448964 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 690,459 | 0.000021 | 70448964 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 657,810 | 559,364.391339 | 70448964 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| aerodrome | USDC/NOCK | 3000 | 657,514 | 80.623569 | 70448964 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 636,963 | 0.105587 | 70448964 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 628,954 | 0.035957 | 70448964 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 628,129 | 22,658,182.167395 | 70448964 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 600,249 | 0.001596 | 70448964 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 573,975 | 0.009289 | 70448964 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 550,200 | 1,083.551759 | 70448964 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 486,851 | 0.290802 | 70448964 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 486,650 | 0.799504 | 70448964 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 478,485 | 4,359,455.619689 | 70448964 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 466,332 | 0.000003 | 70448964 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 452,223 | 0.025298 | 70448964 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 420,190 | 1,435.285174 | 70448964 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 416,883 | 4,323.151249 | 70448964 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 408,786 | 560,416.932630 | 70448964 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 11 | 373,854 | 1.001708 | 70448964 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 363,364 | 1,438.862860 | 70448964 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 356,956 | 367.248643 | 70448964 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 337,853 | 2.204938 | 70448964 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 331,048 | 0.000007 | 70448964 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | cbBTC/EDGE | 7000 | 314,416 | 704,046.527291 | 70448964 | `0x594b83709464A83F37aC77E69DDD447a8A33c0EE` |
| aerodrome | AWE/USDC | 3000 | 308,656 | 0.039614 | 70448964 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,782 | 1.355658 | 70448964 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 292,188 | 0.030866 | 70448964 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | USDC/USDT | 100 | 291,740 | 1.001771 | 70448964 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 287,849 | 6,111.513143 | 70448964 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 278,138 | 2,968,130.132882 | 70448964 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2790 | 265,157 | 64.286618 | 70448964 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 30677 ; routes examinées : 332784096 ; candidats optimisés : 257466 ; net attendu > 0 : 30 ; dernier cycle 1884.7 ms
- Rejets (moteur) : {'spread_below_threshold': 323374851, 'liquidity_below_min': 5291334, 'negative_expected_net': 257436, 'unquotable': 236236, 'borrow_bound_too_small': 33550, 'cycle_budget_exhausted': 2507}
- Enregistrements de la session : 21602 ; net attendu > 0 : 30 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 21602} ; motifs de rejet : {'below_safety_margin': 30, 'negative_expected_net': 21572, 'p_lower_below_threshold': 30}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 70406856 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 314.012063 USDC | 0.060344 USDC | 0.000000 USDC | 0.003257 USDC | 0.057087 USDC (0.0525 €) | — | 1.82 | 0.126 (n=407) | REJECTED | below_safety_margin(57087<62802), p_lower_below_threshold(0.13<0.75) |
| 70406856 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 314.012063 USDC | 0.060344 USDC | 0.000000 USDC | 0.003257 USDC | 0.057087 USDC (0.0525 €) | — | 1.82 | 0.126 (n=407) | REJECTED | below_safety_margin(57087<62802), p_lower_below_threshold(0.13<0.75) |
| 70406856 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.219031 WETH | 0.000042 WETH | 0.000000 WETH | 0.000002 WETH | 0.000040 WETH (0.0525 €) | — | 1.81 | 0.126 (n=407) | REJECTED | below_safety_margin(39689438027822<43806178524872), p_lower_below_threshold(0.13<0.75) |
| 70406856 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.219031 WETH | 0.000042 WETH | 0.000000 WETH | 0.000002 WETH | 0.000040 WETH (0.0525 €) | — | 1.81 | 0.126 (n=407) | REJECTED | below_safety_margin(39689438027822<43806178524872), p_lower_below_threshold(0.13<0.75) |
| 70406856 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 153.471467 USDC | 0.032243 USDC | 0.000000 USDC | 0.003257 USDC | 0.028986 USDC (0.0267 €) | — | 1.89 | 0.106 (n=135) | REJECTED | below_safety_margin(28986<30694), p_lower_below_threshold(0.11<0.75) |
| 70406856 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 153.471467 USDC | 0.032243 USDC | 0.000000 USDC | 0.003257 USDC | 0.028986 USDC (0.0267 €) | — | 1.89 | 0.106 (n=135) | REJECTED | below_safety_margin(28986<30694), p_lower_below_threshold(0.11<0.75) |
| 70406856 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.106961 WETH | 0.000022 WETH | 0.000000 WETH | 0.000002 WETH | 0.000020 WETH (0.0267 €) | — | 1.88 | 0.106 (n=135) | REJECTED | below_safety_margin(20155474240395<21392278790895), p_lower_below_threshold(0.11<0.75) |
| 70406856 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.106961 WETH | 0.000022 WETH | 0.000000 WETH | 0.000002 WETH | 0.000020 WETH (0.0267 €) | — | 1.88 | 0.106 (n=135) | REJECTED | below_safety_margin(20155474240395<21392278790895), p_lower_below_threshold(0.11<0.75) |
| 70406856 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 216.278811 USDC | 0.025671 USDC | 0.000000 USDC | 0.003257 USDC | 0.022414 USDC (0.0206 €) | — | 1.04 | 0.106 (n=135) | REJECTED | below_safety_margin(22414<43255), p_lower_below_threshold(0.11<0.75) |
| 70406856 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 216.278811 USDC | 0.025671 USDC | 0.000000 USDC | 0.003257 USDC | 0.022414 USDC (0.0206 €) | — | 1.04 | 0.106 (n=135) | REJECTED | below_safety_margin(22414<43255), p_lower_below_threshold(0.11<0.75) |
| 70406856 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.150701 WETH | 0.000018 WETH | 0.000000 WETH | 0.000002 WETH | 0.000016 WETH (0.0206 €) | — | 1.03 | 0.106 (n=135) | REJECTED | below_safety_margin(15584560184322<30140116259962), p_lower_below_threshold(0.11<0.75) |
| 70406856 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.150701 WETH | 0.000018 WETH | 0.000000 WETH | 0.000002 WETH | 0.000016 WETH (0.0206 €) | — | 1.03 | 0.106 (n=135) | REJECTED | below_safety_margin(15584560184322<30140116259962), p_lower_below_threshold(0.11<0.75) |
| 70406704 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 143.504870 USDC | 0.012603 USDC | 0.000000 USDC | 0.003258 USDC | 0.009345 USDC (0.0086 €) | — | 0.65 | 0.126 (n=407) | REJECTED | below_safety_margin(9345<28700), p_lower_below_threshold(0.13<0.75) |
| 70406704 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 143.504870 USDC | 0.012603 USDC | 0.000000 USDC | 0.003258 USDC | 0.009345 USDC (0.0086 €) | — | 0.65 | 0.126 (n=407) | REJECTED | below_safety_margin(9345<28700), p_lower_below_threshold(0.13<0.75) |
| 70406704 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.100206 WETH | 0.000009 WETH | 0.000000 WETH | 0.000002 WETH | 0.000006 WETH (0.0086 €) | — | 0.65 | 0.126 (n=407) | REJECTED | below_safety_margin(6495025240043<20041159289724), p_lower_below_threshold(0.13<0.75) |
| 70406704 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.100206 WETH | 0.000009 WETH | 0.000000 WETH | 0.000002 WETH | 0.000006 WETH (0.0086 €) | — | 0.65 | 0.126 (n=407) | REJECTED | below_safety_margin(6495025240043<20041159289724), p_lower_below_threshold(0.13<0.75) |
| 70406704 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 106.242888 USDC | 0.011776 USDC | 0.000000 USDC | 0.003258 USDC | 0.008518 USDC (0.0078 €) | — | 0.80 | 0.126 (n=407) | REJECTED | below_safety_margin(8518<21248), p_lower_below_threshold(0.13<0.75) |
| 70406704 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 106.242888 USDC | 0.011776 USDC | 0.000000 USDC | 0.003258 USDC | 0.008518 USDC (0.0078 €) | — | 0.80 | 0.126 (n=407) | REJECTED | below_safety_margin(8518<21248), p_lower_below_threshold(0.13<0.75) |
| 70406704 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.073945 WETH | 0.000008 WETH | 0.000000 WETH | 0.000002 WETH | 0.000006 WETH (0.0078 €) | — | 0.80 | 0.126 (n=407) | REJECTED | below_safety_margin(5920405931449<14788967143440), p_lower_below_threshold(0.13<0.75) |
| 70406704 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.073945 WETH | 0.000008 WETH | 0.000000 WETH | 0.000002 WETH | 0.000006 WETH (0.0078 €) | — | 0.80 | 0.126 (n=407) | REJECTED | below_safety_margin(5920405931449<14788967143440), p_lower_below_threshold(0.13<0.75) |
| 70406856 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 74.879729 USDC | 0.010669 USDC | 0.000000 USDC | 0.003257 USDC | 0.007412 USDC (0.0068 €) | — | 0.99 | 0.126 (n=407) | REJECTED | below_safety_margin(7412<14975), p_lower_below_threshold(0.13<0.75) |
| 70406856 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 74.879729 USDC | 0.010669 USDC | 0.000000 USDC | 0.003257 USDC | 0.007412 USDC (0.0068 €) | — | 0.99 | 0.126 (n=407) | REJECTED | below_safety_margin(7412<14975), p_lower_below_threshold(0.13<0.75) |
| 70406856 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.052588 WETH | 0.000007 WETH | 0.000000 WETH | 0.000002 WETH | 0.000005 WETH (0.0068 €) | — | 0.98 | 0.126 (n=407) | REJECTED | below_safety_margin(5154076280919<10517535636268), p_lower_below_threshold(0.13<0.75) |
| 70406856 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.052588 WETH | 0.000007 WETH | 0.000000 WETH | 0.000002 WETH | 0.000005 WETH (0.0068 €) | — | 0.98 | 0.126 (n=407) | REJECTED | below_safety_margin(5154076280919<10517535636268), p_lower_below_threshold(0.13<0.75) |
| 70406856 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.050645 WETH | 0.000008 WETH | 0.000000 WETH | 0.000003 WETH | 0.000005 WETH (0.0061 €) | — | 0.91 | 0.294 (n=1770) | REJECTED | below_safety_margin(4627693964508<10128928896496), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9252 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
