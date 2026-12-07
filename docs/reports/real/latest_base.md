# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-07T15:08:10+00:00 ; durée 9.19 min ; blocs 67325799 → 67328542 (892 vus)

## Connexion
- Requêtes RPC : 7700 ; erreurs : 0 ; latence p50/p95 : 133.3/1,051.0 ms
- Rafraîchissements d'état : 892 ; âge des données au dernier bloc : 6.64 s ; changements de frais LP observés (pools à frais dynamiques) : 707
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 794 ; cycles déclenchés par événement : 195 ; avance médiane sur le rafraîchissement multicall : 125 ms
- Gaz : base fee 0.021471 gwei ; prix ETH (pool le plus profond) : 1,459.43 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 230 jetons, 11526 routes
- Par DEX : uniswap_v3 111, aerodrome 155, aerodrome_slipstream 81, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3534 (énumérés 235, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1451.28893, 'cbBTC': 46527.731562, 'AERO': 0.319484}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,700,679 | 1,459.426948 | 67328562 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 18,989,335 | 0.031091 | 67328562 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,747,736 | 0.031065 | 67328562 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,311,969 | 61.643523 | 67328562 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 4,251,670 | 1,455.736450 | 67328562 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,053,597 | 0.000021 | 67328562 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,944,378 | 0.031087 | 67328562 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,510,153 | 1,456.026914 | 67328562 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,473,409 | 0.997348 | 67328562 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,373,524 | 3.106987 | 67328562 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,145,651 | 43,283.997427 | 67328562 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 231 | 1,854,373 | 1,456.199534 | 67328562 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,446,081 | 0.000021 | 67328562 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,361,709 | 1,163,230.026468 | 67328562 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,612 | 0.853190 | 67328562 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2605 | 1,337,628 | 0.031057 | 67328562 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,104,190 | 0.000000 | 67328562 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,099,322 | 14.763770 | 67328562 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,090,680 | 62.020353 | 67328562 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,064,844 | 0.042194 | 67328562 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,042,349 | 1,459.845729 | 67328562 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,035,122 | 90.689298 | 67328562 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 556 | 1,018,691 | 0.000021 | 67328562 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 916,398 | 0.005547 | 67328562 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 880,831 | 436.494681 | 67328562 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 812,834 | 14,047.278452 | 67328562 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 782,794 | 4,539.718650 | 67328562 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 760,855 | 31,622,157.415571 | 67328562 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 716,531 | 0.014345 | 67328562 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 698,428 | 0.000021 | 67328562 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 697,749 | 492,732.219697 | 67328562 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 688,390 | 0.000000 | 67328562 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome | USDC/NOCK | 3000 | 652,253 | 81.929348 | 67328562 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/TOSHI | 10000 | 651,692 | 22,620,915.729388 | 67328562 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 633,211 | 0.104764 | 67328562 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 627,007 | 0.001718 | 67328562 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 602,971 | 0.033645 | 67328562 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4825 | 574,789 | 33.761071 | 67328562 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | TIG/USDC | 10000 | 498,296 | 0.305567 | 67328562 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 493,874 | 0.802267 | 67328562 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | WETH/MORPHO | 3000 | 483,120 | 1,197.328677 | 67328562 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 478,725 | 4,469,184.705708 | 67328562 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 473,837 | 1,460.002061 | 67328562 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | WETH/BRETT | 4112 | 442,237 | 492,339.360012 | 67328562 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 431,125 | 1,456.019520 | 67328562 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | FLOCK/USDC | 3000 | 429,632 | 0.023494 | 67328562 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 427,542 | 4,506.215377 | 67328562 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 362,483 | 372.016350 | 67328562 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 346,738 | 1.881998 | 67328562 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 328,927 | 0.000007 | 67328562 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | USDC/MAI (stable) | 3000 | 327,513 | 1.386185 | 67328562 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 310,402 | 0.040064 | 67328562 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 305,159 | 5,594.719145 | 67328562 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 291,877 | 2,793,514.130177 | 67328562 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2805 | 284,761 | 61.624627 | 67328562 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | USDC/USDT | 100 | 272,253 | 1.002396 | 67328562 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/TALNT | 3000 | 256,208 | 31.407038 | 67328562 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,663 | 0.002841 | 67328562 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,752 | 0.700507 | 67328562 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/ADS | 3000 | 236,991 | 5,218.985652 | 67328562 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |

## Recherche d'opportunités
- Cycles : 1086 ; routes examinées : 12517236 ; candidats optimisés : 33373 ; net attendu > 0 : 95 ; dernier cycle 304.0 ms
- Rejets (moteur) : {'spread_below_threshold': 12030297, 'liquidity_below_min': 262423, 'negative_expected_net': 33278, 'unquotable': 23892, 'cycle_budget_exhausted': 1833, 'borrow_bound_too_small': 1348}
- Enregistrements de la session : 23502 ; net attendu > 0 : 95 ; simulés (eth_call de la vraie tx) : 12 (ok 6, échec 6) ; étiquettes ghost N+1 : 2/9 positives
- Décisions : {'REJECTED': 23502} ; motifs de rejet : {'below_safety_margin': 79, 'negative_expected_net': 23407, 'p_lower_below_threshold': 87, 'reliability_not_demonstrated': 8, 'sim_below_estimate': 4, 'simulation_failed': 6}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67327492 | USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC→[uniswap_v3]→USDC | 265.575758 USDC | 0.104928 USDC | 0.000000 USDC | 0.015615 USDC | 0.089313 USDC (0.0822 €) | — | 3.36 | 0.194 (n=348) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |
| 67327492 | cbBTC→[uniswap_v3]→USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC | 0.005310 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0816 €) | — | 3.54 | 0.194 (n=348) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |
| 67327063 | USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 220.564606 USDC | 0.096261 USDC | 0.000000 USDC | 0.013649 USDC | 0.082612 USDC (0.0760 €) | 0.012418 USDC | 3.75 | 0.331 (n=255) | REJECTED | sim_below_estimate(26067<96261), p_lower_below_threshold(0.33<0.75) |
| 67327063 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC | 0.004423 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0754 €) | 0.000000 cbBTC | 3.96 | 0.331 (n=255) | REJECTED | sim_below_estimate(64<204), p_lower_below_threshold(0.33<0.75) |
| 67327062 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 267.054264 USDC | 0.069245 USDC | 0.000000 USDC | 0.014220 USDC | 0.055025 USDC (0.0506 €) | — | 2.06 | 0.158 (n=59) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.16<0.75) |
| 67327062 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.183161 WETH | 0.000047 WETH | 0.000000 WETH | 0.000010 WETH | 0.000038 WETH (0.0505 €) | — | 2.06 | 0.158 (n=59) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.16<0.75) |
| 67327062 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.005558 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0504 €) | — | 2.11 | 0.158 (n=59) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 67327062 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.186488 WETH | 0.000047 WETH | 0.000000 WETH | 0.000010 WETH | 0.000038 WETH (0.0502 €) | 0.000012 WETH | 2.01 | 0.158 (n=59) | REJECTED | sim_below_estimate(22152247012146<47200151040333), p_lower_below_threshold(0.16<0.75) |
| 67327062 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 261.106784 USDC | 0.068602 USDC | 0.000000 USDC | 0.014089 USDC | 0.054513 USDC (0.0502 €) | 0.019297 USDC | 2.09 | 0.158 (n=59) | REJECTED | sim_below_estimate(33386<68602), p_lower_below_threshold(0.16<0.75) |
| 67327062 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.005549 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0499 €) | — | 2.09 | 0.158 (n=59) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 67327062 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 263.800406 USDC | 0.049470 USDC | 0.000000 USDC | 0.010632 USDC | 0.038838 USDC (0.0357 €) | — | 1.47 | 0.123 (n=395) | REJECTED | below_safety_margin(38838<52760), p_lower_below_threshold(0.12<0.75) |
| 67327062 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.181368 WETH | 0.000034 WETH | 0.000000 WETH | 0.000007 WETH | 0.000027 WETH (0.0356 €) | — | 1.47 | 0.123 (n=395) | REJECTED | below_safety_margin(26584683220562<36273505465776), p_lower_below_threshold(0.12<0.75) |
| 67327062 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 263.185620 USDC | 0.049047 USDC | 0.000000 USDC | 0.010534 USDC | 0.038513 USDC (0.0354 €) | — | 1.46 | 0.123 (n=395) | REJECTED | below_safety_margin(38513<52637), p_lower_below_threshold(0.12<0.75) |
| 67327062 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.180242 WETH | 0.000034 WETH | 0.000000 WETH | 0.000007 WETH | 0.000026 WETH (0.0353 €) | — | 1.46 | 0.123 (n=395) | REJECTED | below_safety_margin(26357717734152<36048331366138), p_lower_below_threshold(0.12<0.75) |
| 67327062 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 141.353515 USDC | 0.038876 USDC | 0.000000 USDC | 0.011346 USDC | 0.027530 USDC (0.0253 €) | — | 1.95 | 0.123 (n=395) | REJECTED | below_safety_margin(27530<28270), p_lower_below_threshold(0.12<0.75) |
| 67327062 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.097344 WETH | 0.000027 WETH | 0.000000 WETH | 0.000008 WETH | 0.000019 WETH (0.0252 €) | — | 1.93 | 0.123 (n=395) | REJECTED | below_safety_margin(18835919838808<19468886567833), p_lower_below_threshold(0.12<0.75) |
| 67327062 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 141.294266 USDC | 0.038649 USDC | 0.000000 USDC | 0.011241 USDC | 0.027408 USDC (0.0252 €) | — | 1.94 | 0.123 (n=395) | REJECTED | below_safety_margin(27408<28258), p_lower_below_threshold(0.12<0.75) |
| 67327062 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.096694 WETH | 0.000026 WETH | 0.000000 WETH | 0.000008 WETH | 0.000019 WETH (0.0251 €) | — | 1.94 | 0.123 (n=395) | REJECTED | below_safety_margin(18747603250297<19338738865122), p_lower_below_threshold(0.12<0.75) |
| 67327061 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.138172 WETH | 0.000026 WETH | 0.000000 WETH | 0.000010 WETH | 0.000016 WETH (0.0212 €) | — | 1.15 | 0.158 (n=59) | REJECTED | below_safety_margin(15847139363773<27634387049170), p_lower_below_threshold(0.16<0.75) |
| 67327061 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.138172 WETH | 0.000026 WETH | 0.000000 WETH | 0.000010 WETH | 0.000016 WETH (0.0212 €) | — | 1.15 | 0.158 (n=59) | REJECTED | below_safety_margin(15847139363773<27634387049170), p_lower_below_threshold(0.16<0.75) |
| 67327061 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 198.886550 USDC | 0.036952 USDC | 0.000000 USDC | 0.014095 USDC | 0.022857 USDC (0.0210 €) | — | 1.15 | 0.158 (n=59) | REJECTED | below_safety_margin(22857<39777), p_lower_below_threshold(0.16<0.75) |
| 67327061 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 198.886550 USDC | 0.036952 USDC | 0.000000 USDC | 0.014095 USDC | 0.022857 USDC (0.0210 €) | — | 1.15 | 0.158 (n=59) | REJECTED | below_safety_margin(22857<39777), p_lower_below_threshold(0.16<0.75) |
| 67327061 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.003771 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0207 €) | — | 1.27 | 0.158 (n=59) | REJECTED | below_safety_margin(48<75), p_lower_below_threshold(0.16<0.75) |
| 67327061 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.003771 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0207 €) | — | 1.27 | 0.158 (n=59) | REJECTED | below_safety_margin(48<75), p_lower_below_threshold(0.16<0.75) |
| 67327062 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 88.950303 USDC | 0.033086 USDC | 0.000000 USDC | 0.014220 USDC | 0.018866 USDC (0.0174 €) | — | 2.12 | 0.292 (n=1753) | REJECTED | p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9126 ; taux observé 0.248 ; borne inférieure crédible (0.9) 0.243 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.3% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
