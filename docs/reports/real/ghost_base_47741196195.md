# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-07T04:32:19+00:00 ; durée 60.99 min ; blocs 67119495 → 67137797 (5211 vus)

## Connexion
- Requêtes RPC : 43826 ; erreurs : 0 ; latence p50/p95 : 187.5/1,415.9 ms
- Rafraîchissements d'état : 5211 ; âge des données au dernier bloc : 3.79 s ; changements de frais LP observés (pools à frais dynamiques) : 1931
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 7680 ; cycles déclenchés par événement : 2457 ; avance médiane sur le rafraîchissement multicall : 200 ms
- Gaz : base fee 0.005354 gwei ; prix ETH (pool le plus profond) : 1,470.27 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 382 pools, 231 jetons, 11320 routes
- Par DEX : uniswap_v3 109, aerodrome 155, aerodrome_slipstream 83, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 135 (rejetés 2) → 540 jetons ; pools candidats 3538 (énumérés 237, par paires 0), mesurés 384, sous le plancher de 10000.0 $ : 2 → gardés 382 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1464.469349, 'cbBTC': 46880.565146, 'AERO': 0.331317}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,212,697 | 1,470.271058 | 67137797 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 18,872,686 | 0.031107 | 67137797 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,944,076 | 0.031159 | 67137797 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,307,708 | 62.680377 | 67137797 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,306,438 | 0.000021 | 67137797 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,265,894 | 1,473.460474 | 67137797 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,965,877 | 0.031096 | 67137797 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,490,626 | 0.997316 | 67137797 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,441,680 | 1,473.465251 | 67137797 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,412,830 | 3.006741 | 67137797 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,203,211 | 41,664.223352 | 67137797 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 169 | 1,867,540 | 1,473.432880 | 67137797 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,410,283 | 0.000021 | 67137797 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,367,429 | 1,170,723.244428 | 67137797 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,346,171 | 0.031145 | 67137797 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,121,758 | 0.000000 | 67137797 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,102,887 | 14.641989 | 67137797 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,091,406 | 62.247896 | 67137797 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v2 | WETH/USDC | 3000 | 1,046,137 | 1,469.602466 | 67137797 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | USDC/VVV | 3000 | 1,039,791 | 0.042595 | 67137797 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,035,735 | 90.581972 | 67137797 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,024,500 | 0.000021 | 67137797 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 931,759 | 0.005593 | 67137797 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 886,789 | 437.683638 | 67137797 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 817,603 | 14,053.473498 | 67137797 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 804,470 | 4,414.115293 | 67137797 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 777,516 | 30,409,462.255519 | 67137797 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 713,098 | 84.266701 | 67137797 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 712,375 | 0.000000 | 67137797 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 703,122 | 0.000021 | 67137797 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 700,180 | 498,018.161824 | 67137797 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 672,460 | 0.012728 | 67137797 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 662,582 | 22,273,181.255300 | 67137797 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 629,449 | 0.001708 | 67137797 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 617,690 | 0.100058 | 67137797 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 598,627 | 0.033275 | 67137797 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 536,281 | 36.460518 | 67137797 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | TIG/USDC | 10000 | 503,203 | 0.311784 | 67137797 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 497,544 | 0.802267 | 67137797 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| aerodrome | WETH/USDC | 3000 | 475,596 | 1,473.886687 | 67137797 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 472,831 | 4,649,045.281126 | 67137797 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 466,448 | 1,253.402174 | 67137797 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome_slipstream | WETH/BRETT | 4049 | 443,027 | 501,220.473407 | 67137797 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 436,924 | 1,473.089922 | 67137797 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 436,224 | 4,386.354441 | 67137797 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 421,901 | 0.022904 | 67137797 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/UNI | 10000 | 376,835 | 358.814270 | 67137797 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 355,934 | 1.838607 | 67137797 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 339,312 | 1.346904 | 67137797 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 334,608 | 0.000007 | 67137797 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 310,274 | 0.040031 | 67137797 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 306,607 | 5,624.659174 | 67137797 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 294,724 | 2,664,143.515704 | 67137797 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/USDT | 100 | 292,840 | 1.002900 | 67137797 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome_slipstream | WETH/VVV | 2700 | 284,457 | 62.696352 | 67137797 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,022 | 31.452843 | 67137797 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,874 | 0.002823 | 67137797 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,745 | 0.700474 | 67137797 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/ADS | 3000 | 238,246 | 5,242.383850 | 67137797 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 235,026 | 0.031108 | 67137797 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 7667 ; routes examinées : 86790440 ; candidats optimisés : 104660 ; net attendu > 0 : 78 ; dernier cycle 676.4 ms
- Rejets (moteur) : {'spread_below_threshold': 84427251, 'liquidity_below_min': 1300349, 'negative_expected_net': 104582, 'borrow_bound_too_small': 51481, 'cycle_budget_exhausted': 1782}
- Enregistrements de la session : 30621 ; net attendu > 0 : 78 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 30621} ; motifs de rejet : {'below_safety_margin': 78, 'negative_expected_net': 30543, 'p_lower_below_threshold': 78}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67123331 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.044786 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0075 €) | — | 1.24 | 0.158 (n=59) | REJECTED | below_safety_margin(5567510054936<8957188846957), p_lower_below_threshold(0.16<0.75) |
| 67123331 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.044786 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0075 €) | — | 1.24 | 0.158 (n=59) | REJECTED | below_safety_margin(5567510054936<8957188846957), p_lower_below_threshold(0.16<0.75) |
| 67123331 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001328 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0073 €) | — | 1.28 | 0.158 (n=59) | REJECTED | below_safety_margin(17<26), p_lower_below_threshold(0.16<0.75) |
| 67123331 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001328 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0073 €) | — | 1.28 | 0.158 (n=59) | REJECTED | below_safety_margin(17<26), p_lower_below_threshold(0.16<0.75) |
| 67123331 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 68.050401 USDC | 0.012412 USDC | 0.000000 USDC | 0.004449 USDC | 0.007963 USDC (0.0073 €) | — | 1.17 | 0.158 (n=59) | REJECTED | below_safety_margin(7963<13610), p_lower_below_threshold(0.16<0.75) |
| 67123331 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 68.050401 USDC | 0.012412 USDC | 0.000000 USDC | 0.004449 USDC | 0.007963 USDC (0.0073 €) | — | 1.17 | 0.158 (n=59) | REJECTED | below_safety_margin(7963<13610), p_lower_below_threshold(0.16<0.75) |
| 67123331 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 56.438474 USDC | 0.011100 USDC | 0.000000 USDC | 0.004449 USDC | 0.006651 USDC (0.0061 €) | — | 1.18 | 0.158 (n=59) | REJECTED | below_safety_margin(6651<11287), p_lower_below_threshold(0.16<0.75) |
| 67123331 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 56.438474 USDC | 0.011100 USDC | 0.000000 USDC | 0.004449 USDC | 0.006651 USDC (0.0061 €) | — | 1.18 | 0.158 (n=59) | REJECTED | below_safety_margin(6651<11287), p_lower_below_threshold(0.16<0.75) |
| 67123331 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001156 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0061 €) | — | 1.21 | 0.158 (n=59) | REJECTED | below_safety_margin(14<23), p_lower_below_threshold(0.16<0.75) |
| 67123331 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001156 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0061 €) | — | 1.21 | 0.158 (n=59) | REJECTED | below_safety_margin(14<23), p_lower_below_threshold(0.16<0.75) |
| 67123331 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.037671 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0060 €) | — | 1.18 | 0.158 (n=59) | REJECTED | below_safety_margin(4433702743858<7534110792863), p_lower_below_threshold(0.16<0.75) |
| 67123331 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.037671 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0060 €) | — | 1.18 | 0.158 (n=59) | REJECTED | below_safety_margin(4433702743858<7534110792863), p_lower_below_threshold(0.16<0.75) |
| 67123331 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 37.249265 USDC | 0.010225 USDC | 0.000000 USDC | 0.004449 USDC | 0.005776 USDC (0.0053 €) | — | 1.55 | 0.290 (n=1747) | REJECTED | below_safety_margin(5776<7449), p_lower_below_threshold(0.29<0.75) |
| 67123331 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 37.249265 USDC | 0.010225 USDC | 0.000000 USDC | 0.004449 USDC | 0.005776 USDC (0.0053 €) | — | 1.55 | 0.290 (n=1747) | REJECTED | below_safety_margin(5776<7449), p_lower_below_threshold(0.29<0.75) |
| 67123331 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000740 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0052 €) | — | 1.62 | 0.290 (n=1747) | REJECTED | below_safety_margin(12<14), p_lower_below_threshold(0.29<0.75) |
| 67123331 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000740 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0052 €) | — | 1.62 | 0.290 (n=1747) | REJECTED | below_safety_margin(12<14), p_lower_below_threshold(0.29<0.75) |
| 67123331 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.026961 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0051 €) | — | 1.40 | 0.290 (n=1747) | REJECTED | below_safety_margin(3761566770627<5392267707759), p_lower_below_threshold(0.29<0.75) |
| 67123331 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.026961 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0051 €) | — | 1.40 | 0.290 (n=1747) | REJECTED | below_safety_margin(3761566770627<5392267707759), p_lower_below_threshold(0.29<0.75) |
| 67136312 | USDC→[uniswap_v3]→ICNT→[pancakeswap_v3]→USDC | 24.511077 USDC | 0.007409 USDC | 0.000000 USDC | 0.003700 USDC | 0.003709 USDC (0.0034 €) | — | 1.51 | 0.119 (n=393) | REJECTED | below_safety_margin(3709<4902), p_lower_below_threshold(0.12<0.75) |
| 67136312 | USDC→[uniswap_v3]→ICNT→[pancakeswap_v3]→USDC | 24.511077 USDC | 0.007409 USDC | 0.000000 USDC | 0.003700 USDC | 0.003709 USDC (0.0034 €) | — | 1.51 | 0.119 (n=393) | REJECTED | below_safety_margin(3709<4902), p_lower_below_threshold(0.12<0.75) |
| 67123331 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.000972 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0030 €) | — | 0.72 | 0.290 (n=1747) | REJECTED | below_safety_margin(7<19), p_lower_below_threshold(0.29<0.75) |
| 67123331 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.001184 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0030 €) | — | 0.59 | 0.119 (n=393) | REJECTED | below_safety_margin(7<23), p_lower_below_threshold(0.12<0.75) |
| 67123331 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.000972 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0030 €) | — | 0.72 | 0.290 (n=1747) | REJECTED | below_safety_margin(7<19), p_lower_below_threshold(0.29<0.75) |
| 67123331 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.001184 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0030 €) | — | 0.59 | 0.119 (n=393) | REJECTED | below_safety_margin(7<23), p_lower_below_threshold(0.12<0.75) |
| 67123331 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 55.648489 USDC | 0.006555 USDC | 0.000000 USDC | 0.003325 USDC | 0.003230 USDC (0.0030 €) | — | 0.58 | 0.119 (n=393) | REJECTED | below_safety_margin(3230<11129), p_lower_below_threshold(0.12<0.75) |

## Fiabilité et décision
- Observations ghost : 9095 ; taux observé 0.247 ; borne inférieure crédible (0.9) 0.241 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.1% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
