# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-14T18:15:41+00:00 ; durée 130.66 min ; blocs 70369609 → 70408814 (11109 vus)

## Connexion
- Requêtes RPC : 94298 ; erreurs : 5 ; latence p50/p95 : 224.5/863.2 ms
- Rafraîchissements d'état : 11109 ; âge des données au dernier bloc : 3.73 s ; changements de frais LP observés (pools à frais dynamiques) : 5615
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 13483 ; cycles déclenchés par événement : 5136 ; avance médiane sur le rafraîchissement multicall : 273 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,437.98 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 378 pools, 225 jetons, 10848 routes
- Par DEX : uniswap_v3 114, aerodrome 153, aerodrome_slipstream 76, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 130 (rejetés 2) → 535 jetons ; pools candidats 3504 (énumérés 228, par paires 0), mesurés 381, sous le plancher de 10000.0 $ : 3 → gardés 378 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1457.902852, 'cbBTC': 47048.216709, 'AERO': 0.335958}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,359,042 | 1,437.981654 | 70408814 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,023,309 | 0.030956 | 70408814 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,060,299 | 64.772942 | 70408814 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,049,616 | 0.030940 | 70408814 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,252,434 | 1,438.591756 | 70408814 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,242,917 | 0.000022 | 70408814 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,890,765 | 0.030964 | 70408814 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,489,434 | 1,439.047781 | 70408814 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,444,183 | 0.998714 | 70408814 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,342,650 | 2.993535 | 70408814 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,180,647 | 40,681.544855 | 70408814 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 115 | 1,726,289 | 1,439.069958 | 70408814 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,647,529 | 0.000021 | 70408814 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,325,557 | 1,191,727.801420 | 70408814 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,265,993 | 0.030922 | 70408814 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,126,475 | 64.439247 | 70408814 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,100,463 | 0.045005 | 70408814 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,083,431 | 15.334750 | 70408814 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,040,484 | 89.757132 | 70408814 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,035,729 | 1,438.370798 | 70408814 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,012,056 | 0.000000 | 70408814 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 956,162 | 0.005985 | 70408814 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 532 | 943,351 | 0.000022 | 70408814 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 900,981 | 0.864059 | 70408814 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 858,957 | 459.524961 | 70408814 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 787,775 | 14,863.300089 | 70408814 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 784,515 | 4,309.616611 | 70408814 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 738,155 | 33,095,565.810814 | 70408814 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4530 | 732,293 | 25.447998 | 70408814 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | DRB/WETH | 10000 | 710,284 | 0.000000 | 70408814 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 688,200 | 0.000022 | 70408814 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 657,690 | 80.580277 | 70408814 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 657,427 | 559,364.391339 | 70408814 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 639,898 | 22,425,765.839775 | 70408814 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 633,972 | 0.104605 | 70408814 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 627,930 | 0.035861 | 70408814 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 599,952 | 0.001606 | 70408814 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 579,701 | 0.009468 | 70408814 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 550,965 | 1,079.162385 | 70408814 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 486,851 | 0.290802 | 70408814 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 486,367 | 0.799504 | 70408814 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 477,042 | 4,380,734.578461 | 70408814 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 464,927 | 0.000003 | 70408814 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 452,968 | 0.025359 | 70408814 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 419,938 | 1,438.620949 | 70408814 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 419,153 | 4,312.613223 | 70408814 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 408,566 | 562,733.582095 | 70408814 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 8 | 374,154 | 1.001695 | 70408814 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 363,259 | 1,442.257468 | 70408814 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 358,583 | 363.927947 | 70408814 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 346,485 | 2.086105 | 70408814 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 332,584 | 0.000007 | 70408814 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | cbBTC/EDGE | 7000 | 314,763 | 698,354.653008 | 70408814 | `0x594b83709464A83F37aC77E69DDD447a8A33c0EE` |
| aerodrome | AWE/USDC | 3000 | 309,058 | 0.039718 | 70408814 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 301,167 | 1.355657 | 70408814 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 295,359 | 1.001677 | 70408814 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 291,393 | 0.030957 | 70408814 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | WETH/SPX | 10000 | 287,681 | 6,111.513143 | 70408814 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 277,770 | 2,972,197.452051 | 70408814 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2736 | 263,860 | 64.716944 | 70408814 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 16244 ; routes examinées : 176214912 ; candidats optimisés : 137196 ; net attendu > 0 : 30 ; dernier cycle 1285.6 ms
- Rejets (moteur) : {'spread_below_threshold': 170823122, 'liquidity_below_min': 2966403, 'negative_expected_net': 137166, 'borrow_bound_too_small': 19117, 'unquotable': 17648, 'cycle_budget_exhausted': 2274}
- Enregistrements de la session : 21590 ; net attendu > 0 : 30 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 21590} ; motifs de rejet : {'below_safety_margin': 30, 'negative_expected_net': 21560, 'p_lower_below_threshold': 30}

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
