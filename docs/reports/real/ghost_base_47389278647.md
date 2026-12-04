# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-04T20:08:01+00:00 ; durée 134.62 min ; blocs 66082095 → 66122501 (8076 vus)

## Connexion
- Requêtes RPC : 83140 ; erreurs : 100 ; latence p50/p95 : 287.4/1,191.0 ms
- Rafraîchissements d'état : 8076 ; âge des données au dernier bloc : 4.62 s ; changements de frais LP observés (pools à frais dynamiques) : 8663
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 20494 ; cycles déclenchés par événement : 3847 ; avance médiane sur le rafraîchissement multicall : 333 ms
- Gaz : base fee 0.007383 gwei ; prix ETH (pool le plus profond) : 1,532.46 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 389 pools, 235 jetons, 11206 routes
- Par DEX : uniswap_v3 114 (quarantaine 1), aerodrome 160, aerodrome_slipstream 79, pancakeswap_v3 25, uniswap_v2 9, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 137 (rejetés 2) → 542 jetons ; pools candidats 3549 (énumérés 238, par paires 0), mesurés 391, sous le plancher de 10000.0 $ : 2 → gardés 389 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1550.225142, 'cbBTC': 50327.750798, 'AERO': 0.350954}
- Pools en quarantaine : 1 — uniswap_v3:VIRTUAL/WETH@0x9c087E: simulation failed ×5 (model/chain mismatch) — until block 66122342

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 97,546,068 | 1,532.461487 | 66122501 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,576,128 | 0.031757 | 66122501 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,377,323 | 66.626560 | 66122501 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,272,548 | 0.031691 | 66122501 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 5,316,869 | 1,533.658821 | 66122501 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,543,288 | 0.000021 | 66122501 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,418,010 | 0.031762 | 66122501 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,816,011 | 1,533.870568 | 66122501 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,567,736 | 2.940886 | 66122501 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,543,041 | 0.997261 | 66122501 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,178,419 | 46,301.094822 | 66122501 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 324 | 1,963,276 | 1,533.823287 | 66122501 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2535 | 1,558,956 | 0.031696 | 66122501 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,460,387 | 0.851603 | 66122501 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,386,177 | 1,237,688.211782 | 66122501 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,197,395 | 11.977575 | 66122501 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,121,966 | 66.767574 | 66122501 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,111,092 | 0.000000 | 66122501 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,072,432 | 0.000021 | 66122501 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/VVV | 3000 | 1,060,709 | 0.043488 | 66122501 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,047,102 | 88.625991 | 66122501 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/cbBTC | 3000 | 979,799 | 0.000021 | 66122501 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | CLANKER/WETH | 10000 | 977,620 | 0.005627 | 66122501 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| uniswap_v2 | WETH/USDC | 3000 | 932,853 | 1,531.049522 | 66122501 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 924,648 | 432.523058 | 66122501 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 898,717 | 0.000021 | 66122501 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/AERO | 3000 | 851,216 | 4,512.500215 | 66122501 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 842,423 | 13,625.847834 | 66122501 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 804,053 | 31,066,964.224790 | 66122501 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | WETH/BRETT | 10000 | 707,234 | 543,755.512628 | 66122501 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 701,264 | 0.000000 | 66122501 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 682,429 | 22,666,649.274316 | 66122501 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 679,632 | 956.239796 | 66122501 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 679,295 | 92.861970 | 66122501 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 637,788 | 0.036819 | 66122501 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 635,680 | 0.001671 | 66122501 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 629,284 | 0.011280 | 66122501 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | WETH/USDC | 3000 | 617,969 | 1,531.720679 | 66122501 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/SAPIEN | 4690 | 560,524 | 34.429724 | 66122501 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | ELSA/USDC | 100 | 549,876 | 0.081787 | 66122501 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | WETH/USDC | 500 | 549,746 | 1,533.765079 | 66122501 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/wstETH | 3000 | 519,151 | 0.801929 | 66122501 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 489,515 | 4,685,168.119251 | 66122501 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 451,291 | 4,480.948488 | 66122501 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 441,551 | 0.024480 | 66122501 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/USDC | 10000 | 441,233 | 1,542.970691 | 66122501 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| aerodrome_slipstream | WETH/BRETT | 4055 | 440,315 | 545,901.991849 | 66122501 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | TIG/USDC | 10000 | 433,528 | 0.234947 | 66122501 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/NPC | 3000 | 414,878 | 175,332.394231 | 66122501 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| uniswap_v3 | WETH/cbZEC | 10000 | 380,698 | 1.656911 | 66122501 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | WETH/MORPHO | 3166 | 369,488 | 956.417537 | 66122501 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| aerodrome | USDC/MAI (stable) | 3000 | 344,648 | 1.390195 | 66122501 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 340,178 | 0.000007 | 66122501 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/UNI | 10000 | 338,438 | 375.584152 | 66122501 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/USDC | 100 | 336,697 | 1,533.706990 | 66122501 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | AWE/USDC | 3000 | 317,115 | 0.041816 | 66122501 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 307,387 | 6,079.577149 | 66122501 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/REPPO | 3000 | 306,305 | 131.515943 | 66122501 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| uniswap_v3 | WETH/DEGEN | 3000 | 304,810 | 2,658,685.729109 | 66122501 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2796 | 285,092 | 66.647872 | 66122501 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 11922 ; routes examinées : 133597932 ; candidats optimisés : 349225 ; net attendu > 0 : 1500 ; dernier cycle 506.8 ms
- Rejets (moteur) : {'spread_below_threshold': 129934545, 'liquidity_below_min': 1738303, 'negative_expected_net': 347725, 'borrow_bound_too_small': 125238, 'pool_quarantined': 19832, 'cycle_budget_exhausted': 12796}
- Enregistrements de la session : 240551 ; net attendu > 0 : 1446 ; simulés (eth_call de la vraie tx) : 93 (ok 57, échec 36) ; étiquettes ghost N+1 : 46/79 positives
- Décisions : {'REJECTED': 240551} ; motifs de rejet : {'below_safety_margin': 1079, 'negative_expected_net': 239105, 'p_lower_below_threshold': 1390, 'price_impact': 3, 'reliability_not_demonstrated': 56, 'sim_below_estimate': 16, 'simulated_net_nonpositive': 2, 'simulation_failed': 36, 'stale_data': 19}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66101379 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 611.967707 USDC | 0.355389 USDC | 0.000000 USDC | 0.005904 USDC | 0.349485 USDC (0.3215 €) | — | 5.71 | 0.081 (n=520) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 66101379 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.397201 WETH | 0.000230 WETH | 0.000000 WETH | 0.000004 WETH | 0.000226 WETH (0.3210 €) | -0.000002 WETH | 5.70 | 0.081 (n=520) | REJECTED | sim_below_estimate(1710173099394<230326231354807), simulated_net_nonpositive, p_lower_below_threshold(0.08<0.75) |
| 66101379 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 511.854482 USDC | 0.321285 USDC | 0.000000 USDC | 0.004981 USDC | 0.316304 USDC (0.2910 €) | — | 6.18 | 0.095 (n=124) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 66101379 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.332058 WETH | 0.000208 WETH | 0.000000 WETH | 0.000003 WETH | 0.000205 WETH (0.2906 €) | 0.000205 WETH | 6.17 | 0.095 (n=124) | REJECTED | p_lower_below_threshold(0.09<0.75) |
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
| 66101997 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→AERO→[aerodrome]→USDC | 300.255260 USDC | 0.136811 USDC | 0.000000 USDC | 0.006108 USDC | 0.130703 USDC (0.1202 €) | 0.130703 USDC | 4.35 | 0.190 (n=345) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 66101997 | cbBTC→[aerodrome_slipstream]→AERO→[aerodrome]→USDC→[uniswap_v3]→cbBTC | 0.006219 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000003 cbBTC (0.1202 €) | — | 4.29 | 0.190 (n=345) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 66089558 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 494.726212 USDC | 0.128751 USDC | 0.000000 USDC | 0.006100 USDC | 0.122651 USDC (0.1128 €) | — | 2.48 | 0.116 (n=386) | REJECTED | p_lower_below_threshold(0.12<0.75) |
| 66089558 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.320780 WETH | 0.000083 WETH | 0.000000 WETH | 0.000004 WETH | 0.000079 WETH (0.1127 €) | — | 2.47 | 0.116 (n=386) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.12<0.75) |
| 66105657 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 489.601349 USDC | 0.113930 USDC | 0.000000 USDC | 0.005999 USDC | 0.107931 USDC (0.0993 €) | — | 2.20 | 0.284 (n=1713) | REJECTED | p_lower_below_threshold(0.28<0.75) |

## Fiabilité et décision
- Observations ghost : 8945 ; taux observé 0.239 ; borne inférieure crédible (0.9) 0.234 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ✅ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
