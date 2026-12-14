# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-14T20:53:51+00:00 ; durée 288.81 min ; blocs 70369609 → 70456249 (22891 vus)

## Connexion
- Requêtes RPC : 198637 ; erreurs : 15 ; latence p50/p95 : 216.6/862.3 ms
- Rafraîchissements d'état : 22891 ; âge des données au dernier bloc : 5.63 s ; changements de frais LP observés (pools à frais dynamiques) : 10195
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 25094 ; cycles déclenchés par événement : 10142 ; avance médiane sur le rafraîchissement multicall : 314 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,437.37 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 378 pools, 225 jetons, 10848 routes
- Par DEX : uniswap_v3 114, aerodrome 153 (quarantaine 2), aerodrome_slipstream 76, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 130 (rejetés 2) → 535 jetons ; pools candidats 3504 (énumérés 228, par paires 0), mesurés 381, sous le plancher de 10000.0 $ : 3 → gardés 378 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1457.902852, 'cbBTC': 47048.216709, 'AERO': 0.335958}
- Pools en quarantaine : 2 — aerodrome:fBOMB/AERO@0xbBf71A: simulation failed ×5 (model/chain mismatch) — until block 70456197; aerodrome:fBOMB/USDC@0xFf8e0b: simulation failed ×5 (model/chain mismatch) — until block 70456197

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,101,041 | 1,437.365802 | 70456267 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,075,138 | 0.030821 | 70456267 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,078,808 | 0.030893 | 70456267 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,067,242 | 64.569442 | 70456267 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,257,856 | 0.000021 | 70456267 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,253,133 | 1,435.925979 | 70456267 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,892,761 | 0.030826 | 70456267 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,488,605 | 1,435.625512 | 70456267 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,453,907 | 0.998543 | 70456267 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,328,697 | 3.029514 | 70456267 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,189,428 | 40,321.312841 | 70456267 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 115 | 1,726,121 | 1,435.755769 | 70456267 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,652,371 | 0.000021 | 70456267 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,323,597 | 1,194,237.439076 | 70456267 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,271,276 | 0.030878 | 70456267 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,129,465 | 64.406122 | 70456267 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,102,757 | 0.045002 | 70456267 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,092,142 | 0.865664 | 70456267 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,081,410 | 15.409181 | 70456267 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,040,283 | 89.791777 | 70456267 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,035,515 | 1,437.619112 | 70456267 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,011,944 | 0.000000 | 70456267 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 412 | 946,809 | 0.000021 | 70456267 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 943,183 | 0.005891 | 70456267 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 856,853 | 463.551631 | 70456267 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 786,436 | 15,030.860473 | 70456267 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 777,690 | 4,353.360384 | 70456267 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 737,944 | 33,082,235.364993 | 70456267 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 719,587 | 26.074577 | 70456267 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | DRB/WETH | 10000 | 705,105 | 0.000000 | 70456267 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 690,740 | 0.000021 | 70456267 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 657,314 | 80.672486 | 70456267 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 657,146 | 559,364.391339 | 70456267 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 635,175 | 0.104984 | 70456267 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 628,954 | 0.035957 | 70456267 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 627,492 | 22,658,182.167395 | 70456267 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 600,674 | 0.001597 | 70456267 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 573,719 | 0.009291 | 70456267 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 549,020 | 1,085.690220 | 70456267 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 486,851 | 0.290802 | 70456267 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 486,159 | 0.799504 | 70456267 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 477,789 | 4,363,356.742886 | 70456267 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 452,682 | 0.000003 | 70456267 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 451,340 | 0.025227 | 70456267 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 419,775 | 1,435.801758 | 70456267 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 416,566 | 4,323.151249 | 70456267 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4073 | 408,426 | 562,197.654352 | 70456267 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 8 | 373,856 | 1.001753 | 70456267 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 363,180 | 1,437.863253 | 70456267 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 356,051 | 368.208711 | 70456267 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 339,059 | 2.193240 | 70456267 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 331,017 | 0.000007 | 70456267 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | cbBTC/EDGE | 7000 | 314,383 | 704,046.527291 | 70456267 | `0x594b83709464A83F37aC77E69DDD447a8A33c0EE` |
| aerodrome | AWE/USDC | 3000 | 308,656 | 0.039614 | 70456267 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,782 | 1.355658 | 70456267 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 292,188 | 0.030821 | 70456267 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | USDC/USDT | 100 | 291,741 | 1.001765 | 70456267 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 287,558 | 6,111.513143 | 70456267 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 277,984 | 2,965,585.683192 | 70456267 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8409 | 264,357 | 64.693330 | 70456267 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 33032 ; routes examinées : 358331136 ; candidats optimisés : 360849 ; net attendu > 0 : 123 ; dernier cycle 146.9 ms
- Rejets (moteur) : {'spread_below_threshold': 347593733, 'liquidity_below_min': 6098011, 'negative_expected_net': 360726, 'unquotable': 288046, 'pool_quarantined': 125280, 'borrow_bound_too_small': 36516, 'cycle_budget_exhausted': 2905}
- Enregistrements de la session : 108543 ; net attendu > 0 : 123 ; simulés (eth_call de la vraie tx) : 51 (ok 0, échec 51) ; étiquettes ghost N+1 : 0/15 positives
- Décisions : {'REJECTED': 108543} ; motifs de rejet : {'below_safety_margin': 72, 'negative_expected_net': 108420, 'p_lower_below_threshold': 123, 'price_impact': 50, 'simulation_failed': 51}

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
| 70455126 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.242363 WETH | 0.000019 WETH | 0.000000 WETH | 0.000003 WETH | 0.000016 WETH (0.0216 €) | — | 0.67 | 0.294 (n=1770) | REJECTED | below_safety_margin(16358506951820<48472640980448), p_lower_below_threshold(0.29<0.75) |
| 70455126 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→WETH | 0.271056 WETH | 0.000019 WETH | 0.000000 WETH | 0.000003 WETH | 0.000016 WETH (0.0216 €) | — | 0.60 | 0.294 (n=1770) | REJECTED | below_safety_margin(16330763763314<54211134826346), p_lower_below_threshold(0.29<0.75) |
| 70455126 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 339.563573 USDC | 0.027839 USDC | 0.000000 USDC | 0.004374 USDC | 0.023465 USDC (0.0216 €) | — | 0.69 | 0.294 (n=1770) | REJECTED | below_safety_margin(23465<67912), p_lower_below_threshold(0.29<0.75) |
| 70455126 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.007099 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0215 €) | — | 0.70 | 0.294 (n=1770) | REJECTED | below_safety_margin(50<141), p_lower_below_threshold(0.29<0.75) |
| 70455126 | cbBTC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.007905 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0215 €) | — | 0.63 | 0.294 (n=1770) | REJECTED | below_safety_margin(50<158), p_lower_below_threshold(0.29<0.75) |
| 70455126 | USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 410.920263 USDC | 0.027753 USDC | 0.000000 USDC | 0.004594 USDC | 0.023159 USDC (0.0213 €) | — | 0.56 | 0.294 (n=1770) | REJECTED | below_safety_margin(23159<82184), p_lower_below_threshold(0.29<0.75) |
| 70406856 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 216.278811 USDC | 0.025671 USDC | 0.000000 USDC | 0.003257 USDC | 0.022414 USDC (0.0206 €) | — | 1.04 | 0.106 (n=135) | REJECTED | below_safety_margin(22414<43255), p_lower_below_threshold(0.11<0.75) |
| 70406856 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 216.278811 USDC | 0.025671 USDC | 0.000000 USDC | 0.003257 USDC | 0.022414 USDC (0.0206 €) | — | 1.04 | 0.106 (n=135) | REJECTED | below_safety_margin(22414<43255), p_lower_below_threshold(0.11<0.75) |
| 70406856 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.150701 WETH | 0.000018 WETH | 0.000000 WETH | 0.000002 WETH | 0.000016 WETH (0.0206 €) | — | 1.03 | 0.106 (n=135) | REJECTED | below_safety_margin(15584560184322<30140116259962), p_lower_below_threshold(0.11<0.75) |
| 70406856 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.150701 WETH | 0.000018 WETH | 0.000000 WETH | 0.000002 WETH | 0.000016 WETH (0.0206 €) | — | 1.03 | 0.106 (n=135) | REJECTED | below_safety_margin(15584560184322<30140116259962), p_lower_below_threshold(0.11<0.75) |
| 70455126 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 125.597488 USDC | 0.017088 USDC | 0.000000 USDC | 0.004374 USDC | 0.012714 USDC (0.0117 €) | — | 1.01 | 0.294 (n=1770) | REJECTED | below_safety_margin(12714<25119), p_lower_below_threshold(0.29<0.75) |
| 70455126 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.086706 WETH | 0.000012 WETH | 0.000000 WETH | 0.000003 WETH | 0.000009 WETH (0.0116 €) | — | 1.01 | 0.294 (n=1770) | REJECTED | below_safety_margin(8794213890150<17341239345399), p_lower_below_threshold(0.29<0.75) |
| 70455126 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.002352 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0116 €) | — | 1.15 | 0.294 (n=1770) | REJECTED | below_safety_margin(27<47), p_lower_below_threshold(0.29<0.75) |
| 70455126 | cbBTC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.002631 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0112 €) | — | 0.99 | 0.294 (n=1770) | REJECTED | below_safety_margin(26<52), p_lower_below_threshold(0.29<0.75) |
| 70455126 | USDC→[aerodrome_slipstream]→cbBTC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 123.911570 USDC | 0.016490 USDC | 0.000000 USDC | 0.004374 USDC | 0.012116 USDC (0.0111 €) | — | 0.98 | 0.294 (n=1770) | REJECTED | below_safety_margin(12116<24782), p_lower_below_threshold(0.29<0.75) |
| 70455126 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC→[uniswap_v3]→WETH | 0.088195 WETH | 0.000011 WETH | 0.000000 WETH | 0.000003 WETH | 0.000008 WETH (0.0111 €) | — | 0.95 | 0.294 (n=1770) | REJECTED | below_safety_margin(8409425090668<17638917594560), p_lower_below_threshold(0.29<0.75) |
| 70452678 | USDC→[uniswap_v3]→ICNT→[pancakeswap_v3]→USDC | 36.825423 USDC | 0.013263 USDC | 0.000000 USDC | 0.003240 USDC | 0.010023 USDC (0.0092 €) | — | 2.72 | 0.126 (n=407) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.13<0.75) |

## Fiabilité et décision
- Observations ghost : 9267 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
