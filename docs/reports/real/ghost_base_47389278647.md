# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-04T18:39:06+00:00 ; durée 45.71 min ; blocs 66082095 → 66095815 (2506 vus)

## Connexion
- Requêtes RPC : 27020 ; erreurs : 75 ; latence p50/p95 : 406.4/1,249.3 ms
- Rafraîchissements d'état : 2506 ; âge des données au dernier bloc : 8.51 s ; changements de frais LP observés (pools à frais dynamiques) : 2964
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 6742 ; cycles déclenchés par événement : 1403 ; avance médiane sur le rafraîchissement multicall : 289 ms
- Gaz : base fee 0.005004 gwei ; prix ETH (pool le plus profond) : 1,549.70 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 389 pools, 235 jetons, 11206 routes
- Par DEX : uniswap_v3 114, aerodrome 160, aerodrome_slipstream 79, pancakeswap_v3 25, uniswap_v2 9, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 137 (rejetés 2) → 542 jetons ; pools candidats 3549 (énumérés 238, par paires 0), mesurés 391, sous le plancher de 10000.0 $ : 2 → gardés 389 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1550.225142, 'cbBTC': 50327.750798, 'AERO': 0.350954}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 98,533,043 | 1,549.704172 | 66095837 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 23,271,468 | 0.031215 | 66095837 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,499,329 | 0.031157 | 66095837 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,302,624 | 69.758905 | 66095837 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 5,375,284 | 1,548.671547 | 66095837 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,688,710 | 0.000020 | 66095837 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,512,817 | 0.031223 | 66095837 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,849,140 | 1,548.152310 | 66095837 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,616,343 | 0.997244 | 66095837 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,602,391 | 2.863083 | 66095837 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,199,520 | 46,444.756490 | 66095837 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| uniswap_v3 | USDC/cbBTC | 3000 | 2,007,057 | 0.000020 | 66095837 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/USDC | 231 | 1,984,044 | 1,548.421822 | 66095837 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,616,154 | 0.031170 | 66095837 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,460,868 | 0.851603 | 66095837 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,401,681 | 1,237,851.709846 | 66095837 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,205,075 | 11.789942 | 66095837 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,136,193 | 0.000000 | 66095837 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,125,210 | 0.000020 | 66095837 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | WETH/VVV | 10000 | 1,112,892 | 70.161165 | 66095837 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,047,226 | 88.605037 | 66095837 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/VVV | 3000 | 1,034,492 | 0.044984 | 66095837 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | CLANKER/WETH | 10000 | 1,005,071 | 0.005741 | 66095837 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 944,599 | 408.943012 | 66095837 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v2 | WETH/USDC | 3000 | 938,095 | 1,549.915319 | 66095837 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 924,033 | 0.000020 | 66095837 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 878,762 | 13,096.787095 | 66095837 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 871,588 | 4,433.031921 | 66095837 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 813,416 | 31,033,138.978244 | 66095837 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 719,734 | 0.000000 | 66095837 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 715,434 | 543,195.396355 | 66095837 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 693,409 | 22,482,871.827201 | 66095837 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 685,454 | 959.272522 | 66095837 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 669,022 | 95.735754 | 66095837 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 654,228 | 0.001672 | 66095837 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 634,914 | 0.011468 | 66095837 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 633,686 | 0.036427 | 66095837 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 621,436 | 1,550.682649 | 66095837 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/SAPIEN | 4505 | 569,529 | 33.742502 | 66095837 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 555,346 | 1,548.669462 | 66095837 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| pancakeswap_v3 | ELSA/USDC | 100 | 549,931 | 0.081791 | 66095837 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 524,992 | 0.801929 | 66095837 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 500,408 | 4,584,596.306069 | 66095837 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 460,295 | 4,400.731848 | 66095837 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 446,514 | 0.024875 | 66095837 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 445,502 | 544,312.854448 | 66095837 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/USDC | 10000 | 444,740 | 1,544.723138 | 66095837 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| uniswap_v3 | TIG/USDC | 10000 | 434,282 | 0.235767 | 66095837 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/NPC | 3000 | 420,665 | 174,397.699654 | 66095837 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| uniswap_v3 | WETH/cbZEC | 10000 | 383,842 | 1.658468 | 66095837 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | WETH/MORPHO | 3600 | 372,307 | 960.575558 | 66095837 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 349,647 | 0.000007 | 66095837 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | USDC/MAI (stable) | 3000 | 343,326 | 1.399436 | 66095837 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/USDC | 100 | 339,899 | 1,548.220428 | 66095837 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| uniswap_v3 | WETH/UNI | 10000 | 336,716 | 376.399160 | 66095837 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | AWE/USDC | 3000 | 320,464 | 0.042704 | 66095837 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 313,924 | 5,960.913689 | 66095837 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 306,411 | 2,690,140.518291 | 66095837 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 305,816 | 131.804732 | 66095837 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome_slipstream | WETH/VVV | 2703 | 280,923 | 69.733216 | 66095837 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 3908 ; routes examinées : 43793048 ; candidats optimisés : 79418 ; net attendu > 0 : 242 ; dernier cycle 1255.9 ms
- Rejets (moteur) : {'spread_below_threshold': 42693522, 'liquidity_below_min': 501182, 'negative_expected_net': 79176, 'borrow_bound_too_small': 21000, 'cycle_budget_exhausted': 3020}
- Enregistrements de la session : 47701 ; net attendu > 0 : 206 ; simulés (eth_call de la vraie tx) : 19 (ok 5, échec 14) ; étiquettes ghost N+1 : 14/17 positives
- Décisions : {'REJECTED': 47701} ; motifs de rejet : {'below_safety_margin': 153, 'negative_expected_net': 47495, 'p_lower_below_threshold': 180, 'reliability_not_demonstrated': 26, 'simulation_failed': 14, 'stale_data': 8}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66086469 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.018267 cbBTC | 0.000004 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000004 cbBTC (0.1897 €) | 0.000004 cbBTC | 2.27 | 0.228 (n=20) | REJECTED | stale_data(4381ms>4000.0), reliability_not_demonstrated |
| 66086469 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.586346 WETH | 0.000139 WETH | 0.000000 WETH | 0.000006 WETH | 0.000134 WETH (0.1897 €) | 0.000134 WETH | 2.28 | 0.228 (n=20) | REJECTED | stale_data(4377ms>4000.0), reliability_not_demonstrated |
| 66090297 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH | 0.051047 WETH | 0.000115 WETH | 0.000000 WETH | 0.000005 WETH | 0.000111 WETH (0.1572 €) | — | 21.68 | 0.196 (n=27) | REJECTED | simulation_failed:FlashRepaymentImpossible, reliability_not_demonstrated |
| 66090297 | USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 78.645987 USDC | 0.177624 USDC | 0.000000 USDC | 0.006967 USDC | 0.170657 USDC (0.1570 €) | — | 21.70 | 0.196 (n=27) | REJECTED | reliability_not_demonstrated |
| 66090297 | WETH→[uniswap_v3]→USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH | 0.049831 WETH | 0.000112 WETH | 0.000000 WETH | 0.000005 WETH | 0.000107 WETH (0.1527 €) | — | 21.57 | 0.006 (n=128) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.01<0.75) |
| 66090297 | USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 76.840976 USDC | 0.172712 USDC | 0.000000 USDC | 0.006967 USDC | 0.165745 USDC (0.1525 €) | — | 21.57 | 0.006 (n=128) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 66090297 | WETH→[uniswap_v3]→USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH | 0.049824 WETH | 0.000109 WETH | 0.000000 WETH | 0.000005 WETH | 0.000105 WETH (0.1485 €) | — | 20.98 | 0.006 (n=128) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.01<0.75) |
| 66090297 | USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 76.664964 USDC | 0.168171 USDC | 0.000000 USDC | 0.006967 USDC | 0.161204 USDC (0.1483 €) | — | 21.03 | 0.006 (n=128) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 66090297 | WETH→[aerodrome_slipstream]→USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH | 0.049471 WETH | 0.000109 WETH | 0.000000 WETH | 0.000005 WETH | 0.000104 WETH (0.1483 €) | — | 21.10 | 0.006 (n=128) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 66090297 | USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 76.078663 USDC | 0.167934 USDC | 0.000000 USDC | 0.006967 USDC | 0.160967 USDC (0.1481 €) | — | 21.16 | 0.006 (n=128) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 66090297 | WETH→[sushiswap_v3]→USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH | 0.046125 WETH | 0.000105 WETH | 0.000000 WETH | 0.000005 WETH | 0.000101 WETH (0.1431 €) | — | 21.84 | 0.006 (n=128) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 66090297 | USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH→[sushiswap_v3]→USDC | 71.084319 USDC | 0.162257 USDC | 0.000000 USDC | 0.006967 USDC | 0.155290 USDC (0.1429 €) | — | 21.85 | 0.006 (n=128) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 66086471 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 398.661732 USDC | 0.157154 USDC | 0.000000 USDC | 0.009128 USDC | 0.148026 USDC (0.1362 €) | — | 3.71 | 0.089 (n=123) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 66086471 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.258419 WETH | 0.000102 WETH | 0.000000 WETH | 0.000006 WETH | 0.000096 WETH (0.1360 €) | — | 3.71 | 0.089 (n=123) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.09<0.75) |
| 66090297 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH | 0.045430 WETH | 0.000093 WETH | 0.000000 WETH | 0.000005 WETH | 0.000088 WETH (0.1248 €) | — | 19.35 | 0.129 (n=72) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 66090297 | USDC→[aerodrome]→VIRTUAL→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 69.831648 USDC | 0.142789 USDC | 0.000000 USDC | 0.007305 USDC | 0.135484 USDC (0.1246 €) | — | 19.40 | 0.129 (n=72) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 66089558 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 494.726212 USDC | 0.128751 USDC | 0.000000 USDC | 0.006100 USDC | 0.122651 USDC (0.1128 €) | — | 2.48 | 0.116 (n=386) | REJECTED | p_lower_below_threshold(0.12<0.75) |
| 66089558 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.320780 WETH | 0.000083 WETH | 0.000000 WETH | 0.000004 WETH | 0.000079 WETH (0.1127 €) | — | 2.47 | 0.116 (n=386) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.12<0.75) |
| 66086470 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.409332 WETH | 0.000069 WETH | 0.000000 WETH | 0.000006 WETH | 0.000064 WETH (0.0904 €) | — | 1.56 | 0.284 (n=22) | REJECTED | below_safety_margin(63659142645230<81866375234765), reliability_not_demonstrated |
| 66086471 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.409332 WETH | 0.000069 WETH | 0.000000 WETH | 0.000006 WETH | 0.000064 WETH (0.0904 €) | — | 1.56 | 0.284 (n=22) | REJECTED | below_safety_margin(63654292117730<81866375234765), reliability_not_demonstrated |
| 66086470 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.012363 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0903 €) | — | 1.59 | 0.284 (n=22) | REJECTED | below_safety_margin(197<247), reliability_not_demonstrated |
| 66086471 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.012363 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0903 €) | — | 1.59 | 0.284 (n=22) | REJECTED | below_safety_margin(197<247), reliability_not_demonstrated |
| 66089558 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 351.484841 USDC | 0.098967 USDC | 0.000000 USDC | 0.006100 USDC | 0.092867 USDC (0.0854 €) | — | 2.64 | 0.284 (n=22) | REJECTED | reliability_not_demonstrated |
| 66089558 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.228114 WETH | 0.000064 WETH | 0.000000 WETH | 0.000004 WETH | 0.000060 WETH (0.0854 €) | — | 2.63 | 0.284 (n=22) | REJECTED | simulation_failed:FlashRepaymentImpossible, reliability_not_demonstrated |
| 66086471 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 277.622908 USDC | 0.097098 USDC | 0.000000 USDC | 0.009128 USDC | 0.087970 USDC (0.0809 €) | — | 3.17 | 0.079 (n=519) | REJECTED | p_lower_below_threshold(0.08<0.75) |

## Fiabilité et décision
- Observations ghost : 8883 ; taux observé 0.238 ; borne inférieure crédible (0.9) 0.232 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.2% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
