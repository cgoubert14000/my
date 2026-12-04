# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-04T18:17:45+00:00 ; durée 24.37 min ; blocs 66082095 → 66089433 (1265 vus)

## Connexion
- Requêtes RPC : 13856 ; erreurs : 75 ; latence p50/p95 : 294.1/1,148.6 ms
- Rafraîchissements d'état : 1265 ; âge des données au dernier bloc : 3.8 s ; changements de frais LP observés (pools à frais dynamiques) : 1728
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 3290 ; cycles déclenchés par événement : 662 ; avance médiane sur le rafraîchissement multicall : 438 ms
- Gaz : base fee 0.008157 gwei ; prix ETH (pool le plus profond) : 1,543.74 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 389 pools, 235 jetons, 11206 routes
- Par DEX : uniswap_v3 114, aerodrome 160, aerodrome_slipstream 79, pancakeswap_v3 25, uniswap_v2 9, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 137 (rejetés 2) → 542 jetons ; pools candidats 3549 (énumérés 238, par paires 0), mesurés 391, sous le plancher de 10000.0 $ : 2 → gardés 389 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1550.225142, 'cbBTC': 50327.750798, 'AERO': 0.350954}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 98,116,827 | 1,543.743178 | 66089434 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 23,274,815 | 0.031079 | 66089434 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,495,877 | 0.031035 | 66089434 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,268,508 | 69.978820 | 66089434 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 5,388,554 | 1,544.591247 | 66089434 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,658,650 | 0.000020 | 66089434 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,516,668 | 0.031090 | 66089434 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,838,940 | 1,544.135654 | 66089434 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,617,784 | 0.997227 | 66089434 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,600,240 | 2.867823 | 66089434 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,189,488 | 46,511.440982 | 66089434 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| uniswap_v3 | USDC/cbBTC | 3000 | 2,025,975 | 0.000020 | 66089434 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,976,945 | 1,544.154560 | 66089434 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,614,210 | 0.031049 | 66089434 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,460,016 | 0.851581 | 66089434 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,393,309 | 1,243,152.818050 | 66089434 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,200,592 | 11.902949 | 66089434 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,129,281 | 0.000000 | 66089434 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 544 | 1,126,976 | 0.000020 | 66089434 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | WETH/VVV | 10000 | 1,106,590 | 70.161165 | 66089434 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,047,226 | 88.605037 | 66089434 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/VVV | 3000 | 1,027,302 | 0.045279 | 66089434 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | CLANKER/WETH | 10000 | 1,001,251 | 0.005741 | 66089434 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 942,786 | 404.040412 | 66089434 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v2 | WETH/USDC | 3000 | 936,280 | 1,543.792328 | 66089434 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 924,511 | 0.000020 | 66089434 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 881,516 | 13,020.489216 | 66089434 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 862,847 | 4,422.465917 | 66089434 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 810,541 | 31,005,989.918760 | 66089434 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 718,076 | 0.000000 | 66089434 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 712,682 | 543,195.396355 | 66089434 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 690,751 | 22,482,387.545312 | 66089434 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 681,606 | 977.603264 | 66089434 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 673,596 | 94.439840 | 66089434 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 654,288 | 0.001671 | 66089434 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 634,791 | 0.011469 | 66089434 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 633,914 | 0.036449 | 66089434 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 620,240 | 1,545.307224 | 66089434 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 564,906 | 34.090751 | 66089434 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 553,715 | 1,544.626356 | 66089434 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| pancakeswap_v3 | ELSA/USDC | 100 | 546,637 | 0.081057 | 66089434 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 522,582 | 0.803128 | 66089434 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 500,910 | 4,540,213.837441 | 66089434 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 459,029 | 4,389.654313 | 66089434 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 444,622 | 0.024725 | 66089434 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4091 | 443,788 | 544,619.804582 | 66089434 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/USDC | 10000 | 443,515 | 1,544.344490 | 66089434 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| uniswap_v3 | TIG/USDC | 10000 | 429,750 | 0.235767 | 66089434 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/NPC | 3000 | 419,895 | 173,690.065208 | 66089434 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| uniswap_v3 | WETH/cbZEC | 10000 | 380,920 | 1.700154 | 66089434 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | WETH/MORPHO | 3169 | 370,085 | 977.677690 | 66089434 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 349,382 | 0.000007 | 66089434 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | USDC/MAI (stable) | 3000 | 343,326 | 1.399436 | 66089434 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/USDC | 100 | 338,723 | 1,544.143691 | 66089434 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| uniswap_v3 | WETH/UNI | 10000 | 336,087 | 376.399160 | 66089434 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | AWE/USDC | 3000 | 319,656 | 0.042488 | 66089434 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 312,717 | 5,960.913689 | 66089434 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/REPPO | 3000 | 305,672 | 131.889647 | 66089434 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| uniswap_v3 | WETH/DEGEN | 3000 | 305,349 | 2,688,145.922607 | 66089434 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2709 | 279,386 | 69.975772 | 66089434 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 1926 ; routes examinées : 21582756 ; candidats optimisés : 48409 ; net attendu > 0 : 170 ; dernier cycle 372.8 ms
- Rejets (moteur) : {'spread_below_threshold': 21041188, 'liquidity_below_min': 224499, 'negative_expected_net': 48239, 'borrow_bound_too_small': 12948, 'cycle_budget_exhausted': 1163}
- Enregistrements de la session : 29112 ; net attendu > 0 : 134 ; simulés (eth_call de la vraie tx) : 5 (ok 2, échec 3) ; étiquettes ghost N+1 : 5/5 positives
- Décisions : {'REJECTED': 29112} ; motifs de rejet : {'below_safety_margin': 119, 'negative_expected_net': 28978, 'p_lower_below_threshold': 118, 'reliability_not_demonstrated': 16, 'simulation_failed': 3, 'stale_data': 8}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66086469 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.018267 cbBTC | 0.000004 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000004 cbBTC (0.1897 €) | 0.000004 cbBTC | 2.27 | 0.228 (n=20) | REJECTED | stale_data(4381ms>4000.0), reliability_not_demonstrated |
| 66086469 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.586346 WETH | 0.000139 WETH | 0.000000 WETH | 0.000006 WETH | 0.000134 WETH (0.1897 €) | 0.000134 WETH | 2.28 | 0.228 (n=20) | REJECTED | stale_data(4377ms>4000.0), reliability_not_demonstrated |
| 66086471 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 398.661732 USDC | 0.157154 USDC | 0.000000 USDC | 0.009128 USDC | 0.148026 USDC (0.1362 €) | — | 3.71 | 0.089 (n=123) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 66086471 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.258419 WETH | 0.000102 WETH | 0.000000 WETH | 0.000006 WETH | 0.000096 WETH (0.1360 €) | — | 3.71 | 0.089 (n=123) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.09<0.75) |
| 66086470 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.409332 WETH | 0.000069 WETH | 0.000000 WETH | 0.000006 WETH | 0.000064 WETH (0.0904 €) | — | 1.56 | 0.284 (n=22) | REJECTED | below_safety_margin(63659142645230<81866375234765), reliability_not_demonstrated |
| 66086471 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.409332 WETH | 0.000069 WETH | 0.000000 WETH | 0.000006 WETH | 0.000064 WETH (0.0904 €) | — | 1.56 | 0.284 (n=22) | REJECTED | below_safety_margin(63654292117730<81866375234765), reliability_not_demonstrated |
| 66086470 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.012363 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0903 €) | — | 1.59 | 0.284 (n=22) | REJECTED | below_safety_margin(197<247), reliability_not_demonstrated |
| 66086471 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.012363 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0903 €) | — | 1.59 | 0.284 (n=22) | REJECTED | below_safety_margin(197<247), reliability_not_demonstrated |
| 66086471 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 277.622908 USDC | 0.097098 USDC | 0.000000 USDC | 0.009128 USDC | 0.087970 USDC (0.0809 €) | — | 3.17 | 0.079 (n=519) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 66086471 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.180152 WETH | 0.000063 WETH | 0.000000 WETH | 0.000006 WETH | 0.000057 WETH (0.0808 €) | — | 3.16 | 0.079 (n=519) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.08<0.75) |
| 66086471 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 154.563778 USDC | 0.074459 USDC | 0.000000 USDC | 0.012010 USDC | 0.062449 USDC (0.0575 €) | — | 4.04 | 0.231 (n=1337) | REJECTED | p_lower_below_threshold(0.23<0.75) |
| 66086471 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.098363 WETH | 0.000048 WETH | 0.000000 WETH | 0.000008 WETH | 0.000040 WETH (0.0570 €) | — | 4.08 | 0.231 (n=1337) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.23<0.75) |
| 66086471 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002982 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0568 €) | — | 4.16 | 0.231 (n=1337) | REJECTED | p_lower_below_threshold(0.23<0.75) |
| 66086471 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.005939 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0344 €) | — | 1.26 | 0.283 (n=1706) | REJECTED | below_safety_margin(75<118), p_lower_below_threshold(0.28<0.75) |
| 66086471 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.196531 WETH | 0.000032 WETH | 0.000000 WETH | 0.000007 WETH | 0.000024 WETH (0.0342 €) | — | 1.23 | 0.283 (n=1706) | REJECTED | below_safety_margin(24101180658176<39306221155663), p_lower_below_threshold(0.28<0.75) |
| 66086471 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 303.216917 USDC | 0.048611 USDC | 0.000000 USDC | 0.011439 USDC | 0.037172 USDC (0.0342 €) | — | 1.23 | 0.283 (n=1706) | REJECTED | below_safety_margin(37172<60643), p_lower_below_threshold(0.28<0.75) |
| 66086471 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 229.998439 USDC | 0.039807 USDC | 0.000000 USDC | 0.009128 USDC | 0.030679 USDC (0.0282 €) | — | 1.33 | 0.116 (n=386) | REJECTED | below_safety_margin(30679<45999), p_lower_below_threshold(0.12<0.75) |
| 66086471 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.148671 WETH | 0.000026 WETH | 0.000000 WETH | 0.000006 WETH | 0.000020 WETH (0.0282 €) | — | 1.33 | 0.116 (n=386) | REJECTED | below_safety_margin(19843770560864<29734101955030), p_lower_below_threshold(0.12<0.75) |
| 66086471 | WETH→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.084415 WETH | 0.000027 WETH | 0.000000 WETH | 0.000008 WETH | 0.000019 WETH (0.0275 €) | — | 2.30 | 0.283 (n=1706) | REJECTED | p_lower_below_threshold(0.28<0.75) |
| 66086471 | cbBTC→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002464 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0275 €) | — | 2.43 | 0.283 (n=1706) | REJECTED | p_lower_below_threshold(0.28<0.75) |
| 66086471 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 122.567839 USDC | 0.041694 USDC | 0.000000 USDC | 0.012010 USDC | 0.029684 USDC (0.0273 €) | — | 2.42 | 0.283 (n=1706) | REJECTED | p_lower_below_threshold(0.28<0.75) |
| 66085918 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 236.483799 USDC | 0.033721 USDC | 0.000000 USDC | 0.008074 USDC | 0.025647 USDC (0.0236 €) | — | 1.08 | 0.116 (n=386) | REJECTED | below_safety_margin(25647<47296), p_lower_below_threshold(0.12<0.75) |
| 66085918 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 236.483799 USDC | 0.033721 USDC | 0.000000 USDC | 0.008074 USDC | 0.025647 USDC (0.0236 €) | — | 1.08 | 0.116 (n=386) | REJECTED | below_safety_margin(25647<47296), p_lower_below_threshold(0.12<0.75) |
| 66085918 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.153802 WETH | 0.000022 WETH | 0.000000 WETH | 0.000005 WETH | 0.000017 WETH (0.0235 €) | — | 1.08 | 0.116 (n=386) | REJECTED | below_safety_margin(16638743745900<30760338306250), p_lower_below_threshold(0.12<0.75) |
| 66085918 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.153802 WETH | 0.000022 WETH | 0.000000 WETH | 0.000005 WETH | 0.000017 WETH (0.0235 €) | — | 1.08 | 0.116 (n=386) | REJECTED | below_safety_margin(16638743745900<30760338306250), p_lower_below_threshold(0.12<0.75) |

## Fiabilité et décision
- Observations ghost : 8871 ; taux observé 0.237 ; borne inférieure crédible (0.9) 0.231 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.1% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
