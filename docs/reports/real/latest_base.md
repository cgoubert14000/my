# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-17T12:56:33+00:00 ; durée 311.5 min ; blocs 71515614 → 71609041 (20932 vus)

## Connexion
- Requêtes RPC : 211526 ; erreurs : 225 ; latence p50/p95 : 136.9/1,369.6 ms
- Rafraîchissements d'état : 20932 ; âge des données au dernier bloc : 9.92 s ; changements de frais LP observés (pools à frais dynamiques) : 10613
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 68960 ; cycles déclenchés par événement : 16932 ; avance médiane sur le rafraîchissement multicall : 119 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,441.23 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 222 jetons, 11466 routes
- Par DEX : uniswap_v3 117, aerodrome 147, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 126 (rejetés 2) → 531 jetons ; pools candidats 3497 (énumérés 227, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1404.532098, 'cbBTC': 45210.35625, 'AERO': 0.333424}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,877,081 | 1,441.230938 | 71609074 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,896,785 | 0.031567 | 71609074 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,549,295 | 54.706746 | 71609074 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,005,433 | 0.031488 | 71609074 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,352,726 | 0.000022 | 71609074 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,216,836 | 1,440.693071 | 71609074 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,860,892 | 0.031583 | 71609074 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,467,287 | 1,440.962359 | 71609074 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 225 | 2,402,173 | 0.999221 | 71609074 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,319,731 | 2.974756 | 71609074 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,152,506 | 41,940.962066 | 71609074 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 107 | 1,756,082 | 1,440.819635 | 71609074 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,587,075 | 0.000022 | 71609074 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,341,745 | 1,168,407.864559 | 71609074 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2520 | 1,259,109 | 0.031504 | 71609074 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,239,260 | 54.626024 | 71609074 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,223,329 | 0.038204 | 71609074 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,121,059 | 0.869784 | 71609074 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | USDC/SEND | 3000 | 1,073,512 | 84.318959 | 71609074 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,043,056 | 16.957963 | 71609074 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,037,437 | 1,440.186540 | 71609074 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,016,650 | 0.000000 | 71609074 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 980,853 | 0.006150 | 71609074 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 977,360 | 0.000022 | 71609074 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 868,780 | 442.739720 | 71609074 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 793,589 | 14,038.943900 | 71609074 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4640 | 765,997 | 24.113105 | 71609074 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 751,738 | 31,676,677.991430 | 71609074 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | WETH/AERO | 3000 | 741,521 | 4,279.432819 | 71609074 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 713,950 | 0.000000 | 71609074 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 678,343 | 0.000022 | 71609074 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 655,640 | 567,709.801268 | 71609074 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 648,727 | 0.109263 | 71609074 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 635,329 | 22,300,905.519404 | 71609074 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 627,489 | 88.523717 | 71609074 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 603,724 | 0.033687 | 71609074 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 603,068 | 0.010201 | 71609074 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 596,558 | 1,006.480551 | 71609074 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 596,190 | 0.001641 | 71609074 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 545,968 | 0.000003 | 71609074 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 497,608 | 1.000933 | 71609074 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 488,781 | 4,194,010.643739 | 71609074 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 487,584 | 0.799116 | 71609074 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 483,151 | 0.286251 | 71609074 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 469,903 | 0.026703 | 71609074 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 415,468 | 4,247.883226 | 71609074 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 410,040 | 1,440.804343 | 71609074 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 406,800 | 570,806.002938 | 71609074 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 11 | 371,221 | 1.001003 | 71609074 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 362,366 | 1,444.539188 | 71609074 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 361,419 | 357.184083 | 71609074 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 340,465 | 2.149112 | 71609074 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 333,093 | 0.000007 | 71609074 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 323,052 | 0.043396 | 71609074 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71609074 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | WETH/VVV | 8409 | 280,915 | 54.718613 | 71609074 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | WETH/SPX | 10000 | 280,241 | 6,035.180611 | 71609074 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/TALNT | 3000 | 258,524 | 30.847061 | 71609074 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| uniswap_v3 | WETH/DEGEN | 3000 | 258,256 | 3,028,354.147054 | 71609074 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 256,743 | 0.031570 | 71609074 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 37863 ; routes examinées : 434137158 ; candidats optimisés : 193733 ; net attendu > 0 : 96 ; dernier cycle 2129.7 ms
- Rejets (moteur) : {'spread_below_threshold': 421569025, 'liquidity_below_min': 6791456, 'negative_expected_net': 193637, 'unquotable': 130051, 'borrow_bound_too_small': 38235, 'cycle_budget_exhausted': 35825}
- Enregistrements de la session : 28292 ; net attendu > 0 : 73 ; simulés (eth_call de la vraie tx) : 3 (ok 0, échec 3) ; étiquettes ghost N+1 : 0/3 positives
- Décisions : {'REJECTED': 28292} ; motifs de rejet : {'below_safety_margin': 49, 'negative_expected_net': 28219, 'p_lower_below_threshold': 69, 'reliability_not_demonstrated': 4, 'simulation_failed': 3, 'stale_data': 3}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 71556564 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.258707 WETH | 0.000110 WETH | 0.000000 WETH | 0.000002 WETH | 0.000108 WETH (0.1401 €) | — | 4.18 | 0.095 (n=132) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.10<0.75) |
| 71556564 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 364.287007 USDC | 0.155314 USDC | 0.000000 USDC | 0.003166 USDC | 0.152148 USDC (0.1400 €) | — | 4.18 | 0.095 (n=132) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 71556564 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.004325 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0571 €) | — | 3.19 | 0.243 (n=1402) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 71556564 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.139771 WETH | 0.000047 WETH | 0.000000 WETH | 0.000003 WETH | 0.000044 WETH (0.0570 €) | — | 3.15 | 0.243 (n=1402) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.24<0.75) |
| 71556564 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 203.986942 USDC | 0.066413 USDC | 0.000000 USDC | 0.004450 USDC | 0.061963 USDC (0.0570 €) | — | 3.04 | 0.243 (n=1402) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 71556564 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 209.338050 USDC | 0.056977 USDC | 0.000000 USDC | 0.004664 USDC | 0.052313 USDC (0.0481 €) | — | 2.50 | 0.294 (n=1776) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 71556564 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.155284 WETH | 0.000040 WETH | 0.000000 WETH | 0.000003 WETH | 0.000037 WETH (0.0481 €) | — | 2.39 | 0.294 (n=1776) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.29<0.75) |
| 71556564 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.004335 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0480 €) | — | 2.68 | 0.294 (n=1776) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 71556564 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.207192 WETH | 0.000040 WETH | 0.000000 WETH | 0.000003 WETH | 0.000037 WETH (0.0477 €) | — | 1.77 | 0.294 (n=1776) | REJECTED | below_safety_margin(36769572356205<41438330486086), p_lower_below_threshold(0.29<0.75) |
| 71556564 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.006380 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0476 €) | — | 1.80 | 0.294 (n=1776) | REJECTED | below_safety_margin(115<127), p_lower_below_threshold(0.29<0.75) |
| 71556564 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 281.641138 USDC | 0.055789 USDC | 0.000000 USDC | 0.004236 USDC | 0.051553 USDC (0.0474 €) | — | 1.83 | 0.294 (n=1776) | REJECTED | below_safety_margin(51553<56328), p_lower_below_threshold(0.29<0.75) |
| 71556564 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.175762 WETH | 0.000034 WETH | 0.000000 WETH | 0.000002 WETH | 0.000032 WETH (0.0414 €) | — | 1.82 | 0.129 (n=412) | REJECTED | below_safety_margin(31901728720385<35152440330924), p_lower_below_threshold(0.13<0.75) |
| 71556564 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 246.468120 USDC | 0.048081 USDC | 0.000000 USDC | 0.003166 USDC | 0.044915 USDC (0.0413 €) | — | 1.82 | 0.129 (n=412) | REJECTED | below_safety_margin(44915<49293), p_lower_below_threshold(0.13<0.75) |
| 71556564 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.004328 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0211 €) | — | 1.18 | 0.129 (n=412) | REJECTED | below_safety_margin(51<86), p_lower_below_threshold(0.13<0.75) |
| 71556564 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 204.668292 USDC | 0.026058 USDC | 0.000000 USDC | 0.003593 USDC | 0.022465 USDC (0.0207 €) | — | 1.10 | 0.129 (n=412) | REJECTED | below_safety_margin(22465<40933), p_lower_below_threshold(0.13<0.75) |
| 71556564 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.128918 WETH | 0.000017 WETH | 0.000000 WETH | 0.000002 WETH | 0.000015 WETH (0.0192 €) | — | 1.15 | 0.129 (n=412) | REJECTED | below_safety_margin(14797889452952<25783543833797), p_lower_below_threshold(0.13<0.75) |
| 71556564 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 180.665716 USDC | 0.024007 USDC | 0.000000 USDC | 0.003166 USDC | 0.020841 USDC (0.0192 €) | — | 1.15 | 0.129 (n=412) | REJECTED | below_safety_margin(20841<36133), p_lower_below_threshold(0.13<0.75) |
| 71575959 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.004965 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0159 €) | — | 0.77 | 0.294 (n=1777) | REJECTED | below_safety_margin(38<99), p_lower_below_threshold(0.29<0.75) |
| 71575959 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.178720 WETH | 0.000015 WETH | 0.000000 WETH | 0.000003 WETH | 0.000012 WETH (0.0159 €) | — | 0.68 | 0.294 (n=1777) | REJECTED | below_safety_margin(12110631250104<35743970474381), p_lower_below_threshold(0.29<0.75) |
| 71575959 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 253.798366 USDC | 0.021695 USDC | 0.000000 USDC | 0.004518 USDC | 0.017177 USDC (0.0158 €) | — | 0.68 | 0.294 (n=1777) | REJECTED | below_safety_margin(17177<50759), p_lower_below_threshold(0.29<0.75) |
| 71556564 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.001518 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0141 €) | — | 2.24 | 0.374 (n=691) | REJECTED | p_lower_below_threshold(0.37<0.75) |
| 71556564 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 69.567628 USDC | 0.019793 USDC | 0.000000 USDC | 0.004664 USDC | 0.015129 USDC (0.0139 €) | — | 2.17 | 0.374 (n=691) | REJECTED | p_lower_below_threshold(0.37<0.75) |
| 71556564 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.048583 WETH | 0.000014 WETH | 0.000000 WETH | 0.000003 WETH | 0.000011 WETH (0.0139 €) | — | 2.21 | 0.374 (n=691) | REJECTED | p_lower_below_threshold(0.37<0.75) |
| 71556564 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→WETH | 0.120560 WETH | 0.000013 WETH | 0.000000 WETH | 0.000003 WETH | 0.000010 WETH (0.0135 €) | — | 0.86 | 0.374 (n=691) | REJECTED | below_safety_margin(10397700776586<24111907212498), p_lower_below_threshold(0.37<0.75) |
| 71556564 | USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 165.365249 USDC | 0.018861 USDC | 0.000000 USDC | 0.004236 USDC | 0.014625 USDC (0.0135 €) | — | 0.88 | 0.374 (n=691) | REJECTED | below_safety_margin(14625<33073), p_lower_below_threshold(0.37<0.75) |

## Fiabilité et décision
- Observations ghost : 9331 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
