# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-04T18:54:22+00:00 ; durée 60.97 min ; blocs 66082095 → 66100395 (3462 vus)

## Connexion
- Requêtes RPC : 36943 ; erreurs : 75 ; latence p50/p95 : 331.0/1,195.4 ms
- Rafraîchissements d'état : 3462 ; âge des données au dernier bloc : 7.7 s ; changements de frais LP observés (pools à frais dynamiques) : 3887
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 9106 ; cycles déclenchés par événement : 1896 ; avance médiane sur le rafraîchissement multicall : 262 ms
- Gaz : base fee 0.005556 gwei ; prix ETH (pool le plus profond) : 1,542.02 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 389 pools, 235 jetons, 11206 routes
- Par DEX : uniswap_v3 114, aerodrome 160, aerodrome_slipstream 79, pancakeswap_v3 25, uniswap_v2 9, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 137 (rejetés 2) → 542 jetons ; pools candidats 3549 (énumérés 238, par paires 0), mesurés 391, sous le plancher de 10000.0 $ : 2 → gardés 389 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1550.225142, 'cbBTC': 50327.750798, 'AERO': 0.350954}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 98,118,012 | 1,542.015219 | 66100413 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 23,096,952 | 0.031280 | 66100413 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,443,186 | 0.031202 | 66100413 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,272,237 | 69.739248 | 66100413 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 5,350,910 | 1,539.790214 | 66100413 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,641,672 | 0.000020 | 66100413 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,493,592 | 0.031293 | 66100413 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,836,601 | 1,539.577793 | 66100413 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,598,412 | 0.997244 | 66100413 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,590,584 | 2.889240 | 66100413 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,188,363 | 46,455.113492 | 66100413 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 410 | 1,974,597 | 1,539.639440 | 66100413 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2560 | 1,586,227 | 0.031213 | 66100413 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,460,868 | 0.851603 | 66100413 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,394,726 | 1,237,851.709846 | 66100413 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,204,095 | 11.819756 | 66100413 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,129,097 | 0.000000 | 66100413 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,118,057 | 0.000020 | 66100413 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | WETH/VVV | 10000 | 1,107,661 | 69.786117 | 66100413 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,047,226 | 88.605037 | 66100413 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,043,747 | 0.000020 | 66100413 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,031,135 | 0.045202 | 66100413 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | CLANKER/WETH | 10000 | 982,717 | 0.005686 | 66100413 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 937,056 | 416.543219 | 66100413 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v2 | WETH/USDC | 3000 | 935,764 | 1,542.707846 | 66100413 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 917,660 | 0.000020 | 66100413 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 867,896 | 13,294.179196 | 66100413 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 864,448 | 4,449.930784 | 66100413 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 809,381 | 31,033,138.978244 | 66100413 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 716,154 | 0.000000 | 66100413 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 711,884 | 543,195.396355 | 66100413 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 686,700 | 22,666,649.274316 | 66100413 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 683,301 | 960.566863 | 66100413 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 669,022 | 95.735754 | 66100413 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 648,605 | 0.001666 | 66100413 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 632,879 | 0.036350 | 66100413 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 632,383 | 0.011382 | 66100413 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | WETH/USDC | 3000 | 619,892 | 1,543.435565 | 66100413 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/SAPIEN | 4790 | 565,104 | 34.077347 | 66100413 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 552,843 | 1,539.987518 | 66100413 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| pancakeswap_v3 | ELSA/USDC | 100 | 550,592 | 0.081936 | 66100413 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 522,387 | 0.801929 | 66100413 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 497,297 | 4,596,210.122655 | 66100413 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 456,984 | 4,417.785937 | 66100413 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 443,330 | 0.024622 | 66100413 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4076 | 443,292 | 545,029.489281 | 66100413 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/USDC | 10000 | 443,164 | 1,544.723138 | 66100413 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| uniswap_v3 | TIG/USDC | 10000 | 434,282 | 0.235767 | 66100413 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/NPC | 3000 | 418,597 | 174,381.328377 | 66100413 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| uniswap_v3 | WETH/cbZEC | 10000 | 390,927 | 1.652032 | 66100413 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | WETH/MORPHO | 3241 | 371,415 | 961.098347 | 66100413 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 346,799 | 0.000007 | 66100413 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | USDC/MAI (stable) | 3000 | 344,648 | 1.390195 | 66100413 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/USDC | 100 | 338,413 | 1,539.580586 | 66100413 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| uniswap_v3 | WETH/UNI | 10000 | 335,250 | 376.399160 | 66100413 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | AWE/USDC | 3000 | 319,352 | 0.042408 | 66100413 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 312,367 | 5,960.913689 | 66100413 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 306,916 | 2,655,742.430531 | 66100413 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 305,816 | 131.804732 | 66100413 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome_slipstream | WETH/VVV | 2787 | 279,596 | 69.755887 | 66100413 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 5357 ; routes examinées : 60030542 ; candidats optimisés : 117405 ; net attendu > 0 : 264 ; dernier cycle 515.9 ms
- Rejets (moteur) : {'spread_below_threshold': 58603250, 'liquidity_below_min': 649172, 'negative_expected_net': 117141, 'borrow_bound_too_small': 26002, 'cycle_budget_exhausted': 4119}
- Enregistrements de la session : 58636 ; net attendu > 0 : 226 ; simulés (eth_call de la vraie tx) : 19 (ok 5, échec 14) ; étiquettes ghost N+1 : 14/17 positives
- Décisions : {'REJECTED': 58636} ; motifs de rejet : {'below_safety_margin': 173, 'negative_expected_net': 58410, 'p_lower_below_threshold': 200, 'reliability_not_demonstrated': 26, 'simulation_failed': 14, 'stale_data': 8}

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
