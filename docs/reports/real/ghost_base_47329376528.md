# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-04T13:52:00+00:00 ; durée 103.94 min ; blocs 65978517 → 66009684 (10256 vus)

## Connexion
- Requêtes RPC : 81913 ; erreurs : 18 ; latence p50/p95 : 411.9/1,144.3 ms
- Rafraîchissements d'état : 10256 ; âge des données au dernier bloc : 7.75 s ; changements de frais LP observés (pools à frais dynamiques) : 6240
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 29877 ; cycles déclenchés par événement : 6418 ; avance médiane sur le rafraîchissement multicall : 249 ms
- Gaz : base fee 0.005030 gwei ; prix ETH (pool le plus profond) : 1,588.83 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 392 pools, 237 jetons, 11064 routes
- Par DEX : uniswap_v3 114, aerodrome 161, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 9, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 138 (rejetés 2) → 543 jetons ; pools candidats 3557 (énumérés 240, par paires 0), mesurés 394, sous le plancher de 10000.0 $ : 2 → gardés 392 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1564.700023, 'cbBTC': 51064.075234, 'AERO': 0.354851}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 99,947,982 | 1,588.832612 | 66009706 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 24,572,747 | 0.030340 | 66009706 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,806,254 | 0.030361 | 66009706 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,470,510 | 69.570336 | 66009706 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 5,438,391 | 1,585.401165 | 66009706 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,513,561 | 0.000019 | 66009706 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,713,131 | 0.030340 | 66009706 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,916,978 | 1,585.657264 | 66009706 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,760,054 | 0.997202 | 66009706 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,654,105 | 2.752904 | 66009706 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,258,481 | 46,303.966774 | 66009706 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| uniswap_v3 | USDC/cbBTC | 3000 | 2,125,124 | 0.000019 | 66009706 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/USDC | 138 | 2,028,298 | 1,585.725964 | 66009706 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,681,154 | 0.030358 | 66009706 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,460,405 | 0.851654 | 66009706 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,423,203 | 1,262,095.061626 | 66009706 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,226,710 | 11.307189 | 66009706 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 556 | 1,182,376 | 0.000019 | 66009706 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,174,644 | 0.000000 | 66009706 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,139,058 | 69.488472 | 66009706 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,056,558 | 0.043858 | 66009706 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,048,371 | 88.411584 | 66009706 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 1,042,957 | 0.005827 | 66009706 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 972,530 | 0.000019 | 66009706 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 961,986 | 423.502130 | 66009706 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v2 | WETH/USDC | 3000 | 949,769 | 1,588.804456 | 66009706 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 904,997 | 13,945.316935 | 66009706 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 896,884 | 4,362.778517 | 66009706 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 834,834 | 30,940,402.959265 | 66009706 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 753,982 | 0.000000 | 66009706 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 739,073 | 532,018.622072 | 66009706 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 715,081 | 22,263,340.493129 | 66009706 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 698,950 | 988.623092 | 66009706 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 691,402 | 89.638159 | 66009706 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 687,615 | 0.001660 | 66009706 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 647,809 | 0.011832 | 66009706 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 634,571 | 0.036512 | 66009706 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 629,259 | 1,589.447405 | 66009706 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/SAPIEN | 4570 | 592,645 | 32.068193 | 66009706 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 568,480 | 1,585.512773 | 66009706 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| pancakeswap_v3 | ELSA/USDC | 100 | 543,704 | 0.080379 | 66009706 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 537,976 | 0.802738 | 66009706 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 509,030 | 4,656,791.034071 | 66009706 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 475,360 | 4,362.975422 | 66009706 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 462,727 | 0.026190 | 66009706 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 461,719 | 535,561.407914 | 66009706 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/USDC | 10000 | 452,141 | 1,578.390283 | 66009706 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| uniswap_v2 | WETH/NPC | 3000 | 437,071 | 169,787.298691 | 66009706 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| uniswap_v3 | TIG/USDC | 10000 | 425,566 | 0.231223 | 66009706 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | WETH/cbZEC | 10000 | 384,038 | 1.705470 | 66009706 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | WETH/MORPHO | 3169 | 381,326 | 988.437654 | 66009706 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 365,661 | 0.000007 | 66009706 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/UNI | 10000 | 352,474 | 367.395947 | 66009706 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/USDC | 100 | 347,271 | 1,585.808439 | 66009706 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,540 | 1.500333 | 66009706 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 326,560 | 0.044344 | 66009706 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 323,518 | 5,899.628374 | 66009706 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 318,563 | 2,617,629.506616 | 66009706 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 306,250 | 131.541994 | 66009706 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome_slipstream | WETH/VVV | 2946 | 288,151 | 69.637474 | 66009706 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 16673 ; routes examinées : 184470072 ; candidats optimisés : 157530 ; net attendu > 0 : 75 ; dernier cycle 101.2 ms
- Rejets (moteur) : {'spread_below_threshold': 180075836, 'liquidity_below_min': 2555173, 'negative_expected_net': 157455, 'borrow_bound_too_small': 19973, 'cycle_budget_exhausted': 1237}
- Enregistrements de la session : 37214 ; net attendu > 0 : 75 ; simulés (eth_call de la vraie tx) : 3 (ok 3, échec 0) ; étiquettes ghost N+1 : 3/3 positives
- Décisions : {'REJECTED': 37214} ; motifs de rejet : {'below_safety_margin': 63, 'negative_expected_net': 37139, 'p_lower_below_threshold': 75}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66009602 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.002817 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0145 €) | — | 1.06 | 0.113 (n=382) | REJECTED | below_safety_margin(30<56), p_lower_below_threshold(0.11<0.75) |
| 66009603 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.002817 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0145 €) | — | 1.06 | 0.113 (n=382) | REJECTED | below_safety_margin(30<56), p_lower_below_threshold(0.11<0.75) |
| 66009602 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 165.848537 USDC | 0.019307 USDC | 0.000000 USDC | 0.003639 USDC | 0.015668 USDC (0.0144 €) | — | 0.94 | 0.113 (n=382) | REJECTED | below_safety_margin(15668<33169), p_lower_below_threshold(0.11<0.75) |
| 66009603 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 165.848537 USDC | 0.019307 USDC | 0.000000 USDC | 0.003651 USDC | 0.015656 USDC (0.0144 €) | — | 0.94 | 0.113 (n=382) | REJECTED | below_safety_margin(15656<33169), p_lower_below_threshold(0.11<0.75) |
| 66009682 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 177.006289 USDC | 0.016462 USDC | 0.000000 USDC | 0.005115 USDC | 0.011347 USDC (0.0104 €) | — | 0.64 | 0.160 (n=48) | REJECTED | below_safety_margin(11347<35401), p_lower_below_threshold(0.16<0.75) |
| 66009682 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 177.006289 USDC | 0.016462 USDC | 0.000000 USDC | 0.005115 USDC | 0.011347 USDC (0.0104 €) | — | 0.64 | 0.160 (n=48) | REJECTED | below_safety_margin(11347<35401), p_lower_below_threshold(0.16<0.75) |
| 66009682 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.125017 WETH | 0.000010 WETH | 0.000000 WETH | 0.000003 WETH | 0.000007 WETH (0.0104 €) | — | 0.57 | 0.160 (n=48) | REJECTED | below_safety_margin(7123053029155<25003370698205), p_lower_below_threshold(0.16<0.75) |
| 66009682 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.125017 WETH | 0.000010 WETH | 0.000000 WETH | 0.000003 WETH | 0.000007 WETH (0.0104 €) | — | 0.57 | 0.160 (n=48) | REJECTED | below_safety_margin(7123053029155<25003370698205), p_lower_below_threshold(0.16<0.75) |
| 66009682 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002790 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0101 €) | — | 0.75 | 0.160 (n=48) | REJECTED | below_safety_margin(21<55), p_lower_below_threshold(0.16<0.75) |
| 66009682 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002790 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0101 €) | — | 0.75 | 0.160 (n=48) | REJECTED | below_safety_margin(21<55), p_lower_below_threshold(0.16<0.75) |
| 66009682 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.002790 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0077 €) | — | 0.57 | 0.113 (n=382) | REJECTED | below_safety_margin(16<55), p_lower_below_threshold(0.11<0.75) |
| 66009682 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.002790 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0077 €) | — | 0.57 | 0.113 (n=382) | REJECTED | below_safety_margin(16<55), p_lower_below_threshold(0.11<0.75) |
| 66009682 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 170.250870 USDC | 0.011997 USDC | 0.000000 USDC | 0.003647 USDC | 0.008350 USDC (0.0077 €) | — | 0.49 | 0.113 (n=382) | REJECTED | below_safety_margin(8350<34050), p_lower_below_threshold(0.11<0.75) |
| 66009682 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 170.250870 USDC | 0.011997 USDC | 0.000000 USDC | 0.003647 USDC | 0.008350 USDC (0.0077 €) | — | 0.49 | 0.113 (n=382) | REJECTED | below_safety_margin(8350<34050), p_lower_below_threshold(0.11<0.75) |
| 66009682 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.002790 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0067 €) | — | 0.50 | 0.113 (n=382) | REJECTED | below_safety_margin(14<55), p_lower_below_threshold(0.11<0.75) |
| 66009682 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.002790 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0067 €) | — | 0.50 | 0.113 (n=382) | REJECTED | below_safety_margin(14<55), p_lower_below_threshold(0.11<0.75) |
| 66009682 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 123.996875 USDC | 0.010862 USDC | 0.000000 USDC | 0.003647 USDC | 0.007215 USDC (0.0066 €) | — | 0.58 | 0.113 (n=382) | REJECTED | below_safety_margin(7215<24799), p_lower_below_threshold(0.11<0.75) |
| 66009682 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 123.996875 USDC | 0.010862 USDC | 0.000000 USDC | 0.003647 USDC | 0.007215 USDC (0.0066 €) | — | 0.58 | 0.113 (n=382) | REJECTED | below_safety_margin(7215<24799), p_lower_below_threshold(0.11<0.75) |
| 66009682 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 140.458072 USDC | 0.011240 USDC | 0.000000 USDC | 0.004873 USDC | 0.006367 USDC (0.0059 €) | — | 0.45 | 0.283 (n=1694) | REJECTED | below_safety_margin(6367<28091), p_lower_below_threshold(0.28<0.75) |
| 66009682 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 140.458072 USDC | 0.011240 USDC | 0.000000 USDC | 0.004873 USDC | 0.006367 USDC (0.0059 €) | — | 0.45 | 0.283 (n=1694) | REJECTED | below_safety_margin(6367<28091), p_lower_below_threshold(0.28<0.75) |
| 66009682 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.002790 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0058 €) | — | 0.43 | 0.283 (n=1694) | REJECTED | below_safety_margin(12<55), p_lower_below_threshold(0.28<0.75) |
| 66009682 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.002790 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0058 €) | — | 0.43 | 0.283 (n=1694) | REJECTED | below_safety_margin(12<55), p_lower_below_threshold(0.28<0.75) |
| 66009682 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.100114 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0056 €) | — | 0.39 | 0.283 (n=1694) | REJECTED | below_safety_margin(3864896389747<20022853733309), p_lower_below_threshold(0.28<0.75) |
| 66009682 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.100114 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0056 €) | — | 0.39 | 0.283 (n=1694) | REJECTED | below_safety_margin(3864896389747<20022853733309), p_lower_below_threshold(0.28<0.75) |
| 65990383 | WETH→[aerodrome_slipstream]→USDT→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.002459 WETH | 0.000001 WETH | 0.000000 WETH | 0.000001 WETH | 0.000001 WETH (0.0010 €) | 0.000001 WETH | 2.82 | 0.360 (n=664) | REJECTED | p_lower_below_threshold(0.36<0.75) |

## Fiabilité et décision
- Observations ghost : 8823 ; taux observé 0.235 ; borne inférieure crédible (0.9) 0.229 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 22.9% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
