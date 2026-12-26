# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-26T00:54:31+00:00 ; durée 267.62 min ; blocs 75200169 → 75280460 (22321 vus)

## Connexion
- Requêtes RPC : 201135 ; erreurs : 0 ; latence p50/p95 : 242.9/973.0 ms
- Rafraîchissements d'état : 22321 ; âge des données au dernier bloc : 3.99 s ; changements de frais LP observés (pools à frais dynamiques) : 6493
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 26101 ; cycles déclenchés par événement : 10019 ; avance médiane sur le rafraîchissement multicall : 305 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,587.68 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 377 pools, 219 jetons, 11656 routes
- Par DEX : uniswap_v3 117, aerodrome 148, aerodrome_slipstream 77, pancakeswap_v3 25, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3467 (énumérés 223, par paires 0), mesurés 379, sous le plancher de 10000.0 $ : 2 → gardés 377 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1573.424571, 'cbBTC': 49376.473263, 'AERO': 0.407205}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,508,723 | 1,587.682634 | 75280460 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,675,314 | 0.031839 | 75280460 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,642,499 | 48.748330 | 75280460 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,674,102 | 0.031860 | 75280460 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 5,031,444 | 0.000020 | 75280460 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,999,159 | 1,589.488027 | 75280460 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,783,407 | 1,588.940577 | 75280460 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,687,271 | 0.031826 | 75280460 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,623,255 | 0.999508 | 75280460 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,497,683 | 2.392058 | 75280460 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,212,027 | 48,189.782489 | 75280460 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 115 | 1,881,876 | 1,588.990098 | 75280460 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,836,610 | 0.000020 | 75280460 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,359,000 | 0.030695 | 75280460 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,353,493 | 0.031843 | 75280460 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,324,853 | 1,454,317.736448 | 75280460 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,271,538 | 48.695234 | 75280460 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,097,033 | 0.863949 | 75280460 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v2 | WETH/USDC | 3000 | 1,089,185 | 1,587.663900 | 75280460 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,065,714 | 16.022831 | 75280460 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,059,747 | 0.000000 | 75280460 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,057,413 | 86.906105 | 75280460 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 400 | 1,008,713 | 0.000020 | 75280460 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 991,888 | 0.005547 | 75280460 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 940,471 | 471.371354 | 75280460 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 885,411 | 3,794.459436 | 75280460 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 873,775 | 0.000000 | 75280460 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 849,399 | 14,836.546506 | 75280460 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 837,651 | 21.456478 | 75280460 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 822,824 | 32,177,501.630402 | 75280460 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 736,223 | 0.000020 | 75280460 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 716,444 | 581,451.948746 | 75280460 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 691,914 | 22,800,075.492126 | 75280460 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 675,122 | 1,000.135702 | 75280460 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | XDP/USDC | 100 | 672,688 | 0.012628 | 75280460 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 651,605 | 0.038075 | 75280460 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 646,415 | 0.001617 | 75280460 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 597,186 | 97.735577 | 75280460 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 595,563 | 0.433386 | 75280460 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | ELSA/USDC | 100 | 585,664 | 0.089791 | 75280460 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 563,278 | 0.000003 | 75280460 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 537,514 | 0.797868 | 75280460 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 532,244 | 4,301,351.003264 | 75280460 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 486,061 | 0.028080 | 75280460 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | USDC/USDT | 100 | 483,875 | 1.000564 | 75280460 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/AERO | 10000 | 481,470 | 3,787.687205 | 75280460 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 455,879 | 1,589.520738 | 75280460 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 443,208 | 582,631.344242 | 75280460 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 410,787 | 353.904755 | 75280460 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 399,160 | 1.943946 | 75280460 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 8 | 386,095 | 1.000593 | 75280460 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 378,164 | 0.000008 | 75280460 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | WETH/USDC | 3000 | 374,877 | 1,593.442579 | 75280460 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 329,412 | 0.336098 | 75280460 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | AWE/USDC | 3000 | 322,114 | 0.043144 | 75280460 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | EURC/USDC | 500 | 301,568 | 1.069495 | 75280460 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| uniswap_v3 | WETH/USDC | 100 | 297,988 | 1,588.973224 | 75280460 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | WETH/SPX | 10000 | 297,591 | 5,882.510654 | 75280460 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,385 | 1.351522 | 75280460 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 291,233 | 0.031840 | 75280460 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 32339 ; routes examinées : 376943384 ; candidats optimisés : 267697 ; net attendu > 0 : 35 ; dernier cycle 233.3 ms
- Rejets (moteur) : {'spread_below_threshold': 367768874, 'liquidity_below_min': 5836848, 'negative_expected_net': 267662, 'borrow_bound_too_small': 5024, 'cycle_budget_exhausted': 707}
- Enregistrements de la session : 41538 ; net attendu > 0 : 35 ; simulés (eth_call de la vraie tx) : 3 (ok 0, échec 3) ; étiquettes ghost N+1 : 0/3 positives
- Décisions : {'REJECTED': 41538} ; motifs de rejet : {'below_safety_margin': 26, 'negative_expected_net': 41503, 'p_lower_below_threshold': 35, 'simulation_failed': 3}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 75279470 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 578.159551 USDC | 0.156663 USDC | 0.000000 USDC | 0.004068 USDC | 0.152595 USDC (0.1404 €) | — | 2.64 | 0.129 (n=413) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 75279470 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.363241 WETH | 0.000098 WETH | 0.000000 WETH | 0.000003 WETH | 0.000096 WETH (0.1401 €) | — | 2.64 | 0.129 (n=413) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.13<0.75) |
| 75279470 | WETH→[uniswap_v3]→VIRTUAL→[aerodrome_slipstream]→WETH | 0.123506 WETH | 0.000076 WETH | 0.000000 WETH | 0.000002 WETH | 0.000074 WETH (0.1079 €) | — | 5.98 | 0.101 (n=134) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.10<0.75) |
| 75279470 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 252.876767 USDC | 0.066503 USDC | 0.000000 USDC | 0.004796 USDC | 0.061707 USDC (0.0568 €) | — | 2.44 | 0.296 (n=1786) | REJECTED | p_lower_below_threshold(0.30<0.75) |
| 75279470 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.159837 WETH | 0.000042 WETH | 0.000000 WETH | 0.000003 WETH | 0.000039 WETH (0.0567 €) | — | 2.43 | 0.296 (n=1786) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.30<0.75) |
| 75279470 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.004657 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0564 €) | — | 2.64 | 0.296 (n=1786) | REJECTED | p_lower_below_threshold(0.30<0.75) |
| 75279470 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 336.459396 USDC | 0.048111 USDC | 0.000000 USDC | 0.003585 USDC | 0.044526 USDC (0.0410 €) | — | 1.32 | 0.103 (n=139) | REJECTED | below_safety_margin(44526<67291), p_lower_below_threshold(0.10<0.75) |
| 75279470 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.211146 WETH | 0.000030 WETH | 0.000000 WETH | 0.000002 WETH | 0.000028 WETH (0.0409 €) | — | 1.33 | 0.103 (n=139) | REJECTED | below_safety_margin(27986919255792<42229117873205), p_lower_below_threshold(0.10<0.75) |
| 75279470 | cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.006113 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0340 €) | — | 1.21 | 0.296 (n=1786) | REJECTED | below_safety_margin(74<122), p_lower_below_threshold(0.30<0.75) |
| 75279470 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 291.564847 USDC | 0.041516 USDC | 0.000000 USDC | 0.004796 USDC | 0.036720 USDC (0.0338 €) | — | 1.26 | 0.296 (n=1786) | REJECTED | below_safety_margin(36720<58312), p_lower_below_threshold(0.30<0.75) |
| 75279470 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.194506 WETH | 0.000026 WETH | 0.000000 WETH | 0.000003 WETH | 0.000023 WETH (0.0337 €) | — | 1.19 | 0.296 (n=1786) | REJECTED | below_safety_margin(23086864313820<38901206604333), p_lower_below_threshold(0.30<0.75) |
| 75279470 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 206.249713 USDC | 0.021991 USDC | 0.000000 USDC | 0.003585 USDC | 0.018406 USDC (0.0169 €) | — | 0.89 | 0.103 (n=139) | REJECTED | below_safety_margin(18406<41249), p_lower_below_threshold(0.10<0.75) |
| 75279470 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.130458 WETH | 0.000014 WETH | 0.000000 WETH | 0.000002 WETH | 0.000012 WETH (0.0169 €) | — | 0.89 | 0.103 (n=139) | REJECTED | below_safety_margin(11568278077898<26091537866853), p_lower_below_threshold(0.10<0.75) |
| 75279470 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 119.794467 USDC | 0.019623 USDC | 0.000000 USDC | 0.003585 USDC | 0.016038 USDC (0.0148 €) | — | 1.34 | 0.129 (n=413) | REJECTED | below_safety_margin(16038<23958), p_lower_below_threshold(0.13<0.75) |
| 75279470 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.075239 WETH | 0.000012 WETH | 0.000000 WETH | 0.000002 WETH | 0.000010 WETH (0.0147 €) | — | 1.34 | 0.129 (n=413) | REJECTED | below_safety_margin(10080155608157<15047863121049), p_lower_below_threshold(0.13<0.75) |
| 75279470 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.034408 WETH | 0.000011 WETH | 0.000000 WETH | 0.000003 WETH | 0.000008 WETH (0.0113 €) | — | 2.25 | 0.296 (n=1786) | REJECTED | p_lower_below_threshold(0.30<0.75) |
| 75279470 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 59.839424 USDC | 0.017270 USDC | 0.000000 USDC | 0.005038 USDC | 0.012232 USDC (0.0113 €) | — | 2.04 | 0.296 (n=1786) | REJECTED | p_lower_below_threshold(0.30<0.75) |
| 75279470 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.001021 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0106 €) | — | 2.25 | 0.296 (n=1786) | REJECTED | p_lower_below_threshold(0.30<0.75) |
| 75279470 | USDC→[uniswap_v3]→WETH→[sushiswap_v3]→USDC | 64.945332 USDC | 0.010237 USDC | 0.000000 USDC | 0.003585 USDC | 0.006652 USDC (0.0061 €) | — | 1.02 | 0.103 (n=139) | REJECTED | below_safety_margin(6652<12989), p_lower_below_threshold(0.10<0.75) |
| 75279470 | WETH→[sushiswap_v3]→USDC→[uniswap_v3]→WETH | 0.040927 WETH | 0.000006 WETH | 0.000000 WETH | 0.000002 WETH | 0.000004 WETH (0.0061 €) | — | 1.02 | 0.103 (n=139) | REJECTED | below_safety_margin(4178846938164<8185303014633), p_lower_below_threshold(0.10<0.75) |
| 75279449 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 187.015937 USDC | 0.008892 USDC | 0.000000 USDC | 0.003594 USDC | 0.005298 USDC (0.0049 €) | — | 0.28 | 0.129 (n=413) | REJECTED | below_safety_margin(5298<37403), p_lower_below_threshold(0.13<0.75) |
| 75279449 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 187.015937 USDC | 0.008892 USDC | 0.000000 USDC | 0.003594 USDC | 0.005298 USDC (0.0049 €) | — | 0.28 | 0.129 (n=413) | REJECTED | below_safety_margin(5298<37403), p_lower_below_threshold(0.13<0.75) |
| 75279449 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.118248 WETH | 0.000006 WETH | 0.000000 WETH | 0.000002 WETH | 0.000003 WETH (0.0049 €) | — | 0.28 | 0.129 (n=413) | REJECTED | below_safety_margin(3324808045078<23649653777789), p_lower_below_threshold(0.13<0.75) |
| 75279449 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.118248 WETH | 0.000006 WETH | 0.000000 WETH | 0.000002 WETH | 0.000003 WETH (0.0049 €) | — | 0.28 | 0.129 (n=413) | REJECTED | below_safety_margin(3324808045078<23649653777789), p_lower_below_threshold(0.13<0.75) |
| 75279470 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 58.903869 USDC | 0.008981 USDC | 0.000000 USDC | 0.004796 USDC | 0.004185 USDC (0.0039 €) | — | 0.71 | 0.296 (n=1786) | REJECTED | below_safety_margin(4185<11780), p_lower_below_threshold(0.30<0.75) |

## Fiabilité et décision
- Observations ghost : 9433 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
