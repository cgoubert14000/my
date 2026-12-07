# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-07T03:46:34+00:00 ; durée 15.25 min ; blocs 67119495 → 67124078 (1351 vus)

## Connexion
- Requêtes RPC : 11572 ; erreurs : 0 ; latence p50/p95 : 200.5/1,389.1 ms
- Rafraîchissements d'état : 1351 ; âge des données au dernier bloc : 3.78 s ; changements de frais LP observés (pools à frais dynamiques) : 431
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 1939 ; cycles déclenchés par événement : 584 ; avance médiane sur le rafraîchissement multicall : 191 ms
- Gaz : base fee 0.005065 gwei ; prix ETH (pool le plus profond) : 1,464.19 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 382 pools, 231 jetons, 11320 routes
- Par DEX : uniswap_v3 109, aerodrome 155, aerodrome_slipstream 83, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 135 (rejetés 2) → 540 jetons ; pools candidats 3538 (énumérés 237, par paires 0), mesurés 384, sous le plancher de 10000.0 $ : 2 → gardés 382 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1464.469349, 'cbBTC': 46880.565146, 'AERO': 0.331317}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,047,787 | 1,464.194481 | 67124079 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 18,779,661 | 0.031143 | 67124079 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,906,128 | 0.031166 | 67124079 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,309,459 | 62.128839 | 67124079 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 4,249,768 | 1,465.720955 | 67124079 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,780,018 | 0.000021 | 67124079 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,951,364 | 0.031136 | 67124079 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,477,509 | 0.997316 | 67124079 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,432,712 | 1,466.385167 | 67124079 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,408,223 | 3.018254 | 67124079 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,199,178 | 41,472.220968 | 67124079 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 216 | 1,862,319 | 1,466.149306 | 67124079 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,404,697 | 0.000021 | 67124079 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,361,778 | 1,170,723.244428 | 67124079 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,339,726 | 0.031180 | 67124079 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,117,973 | 0.000000 | 67124079 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,100,637 | 14.718210 | 67124079 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,090,410 | 61.839352 | 67124079 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v2 | WETH/USDC | 3000 | 1,043,970 | 1,464.520037 | 67124079 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | USDC/VVV | 3000 | 1,042,837 | 0.042392 | 67124079 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,035,731 | 90.582773 | 67124079 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,019,780 | 0.000021 | 67124079 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 930,114 | 0.005608 | 67124079 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 883,625 | 436.464087 | 67124079 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 814,547 | 14,004.203980 | 67124079 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 801,332 | 4,415.992420 | 67124079 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 776,393 | 30,184,345.298197 | 67124079 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 716,829 | 83.391761 | 67124079 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 709,721 | 0.000000 | 67124079 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 699,668 | 0.000021 | 67124079 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 698,220 | 496,202.781645 | 67124079 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 672,893 | 0.012744 | 67124079 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 660,600 | 22,229,177.245094 | 67124079 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 627,019 | 0.001712 | 67124079 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 610,235 | 0.097801 | 67124079 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 597,617 | 0.033189 | 67124079 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4535 | 534,444 | 36.615248 | 67124079 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 504,300 | 4,050,868.724260 | 67124079 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 502,807 | 0.311303 | 67124079 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 495,488 | 0.802267 | 67124079 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| aerodrome | WETH/USDC | 3000 | 474,612 | 1,466.741957 | 67124079 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/MORPHO | 3000 | 473,061 | 1,228.873534 | 67124079 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 442,034 | 499,446.330814 | 67124079 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 435,336 | 1,465.719009 | 67124079 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 434,490 | 4,386.354441 | 67124079 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 421,413 | 0.022867 | 67124079 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/UNI | 10000 | 375,984 | 357.717783 | 67124079 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 356,718 | 1.823157 | 67124079 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 339,312 | 1.346904 | 67124079 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 333,116 | 0.000007 | 67124079 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 310,432 | 0.040072 | 67124079 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 305,340 | 5,624.659174 | 67124079 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/USDT | 100 | 292,514 | 1.002895 | 67124079 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/DEGEN | 3000 | 292,153 | 2,688,046.789333 | 67124079 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2778 | 284,284 | 62.141879 | 67124079 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,020 | 31.453282 | 67124079 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,874 | 0.002823 | 67124079 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,745 | 0.700474 | 67124079 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/ADS | 3000 | 236,931 | 5,257.892509 | 67124079 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 233,896 | 0.031144 | 67124079 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 1934 ; routes examinées : 21892880 ; candidats optimisés : 23691 ; net attendu > 0 : 72 ; dernier cycle 2105.9 ms
- Rejets (moteur) : {'spread_below_threshold': 21437700, 'liquidity_below_min': 231746, 'negative_expected_net': 23619, 'borrow_bound_too_small': 4706, 'cycle_budget_exhausted': 709}
- Enregistrements de la session : 4642 ; net attendu > 0 : 72 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 4642} ; motifs de rejet : {'below_safety_margin': 72, 'negative_expected_net': 4570, 'p_lower_below_threshold': 72}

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
| 67123331 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.000972 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0030 €) | — | 0.72 | 0.290 (n=1747) | REJECTED | below_safety_margin(7<19), p_lower_below_threshold(0.29<0.75) |
| 67123331 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.001184 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0030 €) | — | 0.59 | 0.119 (n=393) | REJECTED | below_safety_margin(7<23), p_lower_below_threshold(0.12<0.75) |
| 67123331 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.000972 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0030 €) | — | 0.72 | 0.290 (n=1747) | REJECTED | below_safety_margin(7<19), p_lower_below_threshold(0.29<0.75) |
| 67123331 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.001184 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0030 €) | — | 0.59 | 0.119 (n=393) | REJECTED | below_safety_margin(7<23), p_lower_below_threshold(0.12<0.75) |
| 67123331 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 55.648489 USDC | 0.006555 USDC | 0.000000 USDC | 0.003325 USDC | 0.003230 USDC (0.0030 €) | — | 0.58 | 0.119 (n=393) | REJECTED | below_safety_margin(3230<11129), p_lower_below_threshold(0.12<0.75) |
| 67123331 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 55.648489 USDC | 0.006555 USDC | 0.000000 USDC | 0.003325 USDC | 0.003230 USDC (0.0030 €) | — | 0.58 | 0.119 (n=393) | REJECTED | below_safety_margin(3230<11129), p_lower_below_threshold(0.12<0.75) |
| 67123331 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.021641 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0028 €) | — | 0.98 | 0.290 (n=1747) | REJECTED | below_safety_margin(2112702181066<4328175341458), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9095 ; taux observé 0.247 ; borne inférieure crédible (0.9) 0.241 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.1% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
