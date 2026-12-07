# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-07T08:52:36+00:00 ; durée 321.28 min ; blocs 67119495 → 67215862 (27087 vus)

## Connexion
- Requêtes RPC : 204563 ; erreurs : 35 ; latence p50/p95 : 328.7/1,439.5 ms
- Rafraîchissements d'état : 27087 ; âge des données au dernier bloc : 7.73 s ; changements de frais LP observés (pools à frais dynamiques) : 15107
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 42800 ; cycles déclenchés par événement : 14980 ; avance médiane sur le rafraîchissement multicall : 177 ms
- Gaz : base fee 0.005857 gwei ; prix ETH (pool le plus profond) : 1,503.14 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 382 pools, 231 jetons, 11320 routes
- Par DEX : uniswap_v3 109, aerodrome 155, aerodrome_slipstream 83, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 135 (rejetés 2) → 540 jetons ; pools candidats 3538 (énumérés 237, par paires 0), mesurés 384, sous le plancher de 10000.0 $ : 2 → gardés 382 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1464.469349, 'cbBTC': 46880.565146, 'AERO': 0.331317}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,607,438 | 1,503.138484 | 67215862 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,445,918 | 0.031052 | 67215862 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 8,044,879 | 0.031063 | 67215862 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,530,203 | 61.125827 | 67215862 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 4,362,795 | 1,503.620199 | 67215862 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,344,753 | 0.000021 | 67215862 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,037,224 | 0.031048 | 67215862 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,550,850 | 0.997316 | 67215862 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,490,019 | 1,503.443244 | 67215862 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,427,317 | 2.970953 | 67215862 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,231,810 | 42,438.906762 | 67215862 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 193 | 1,898,685 | 1,503.279132 | 67215862 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,477,244 | 0.000021 | 67215862 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,396,942 | 1,172,494.032780 | 67215862 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,378,120 | 0.031062 | 67215862 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,357,499 | 0.854023 | 67215862 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,143,787 | 0.000000 | 67215862 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,127,884 | 60.796536 | 67215862 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,099,723 | 14.749685 | 67215862 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | USDC/VVV | 3000 | 1,088,998 | 0.040704 | 67215862 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,057,804 | 1,503.192865 | 67215862 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 460 | 1,046,023 | 0.000021 | 67215862 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome | USDC/SEND | 3000 | 1,035,560 | 90.612688 | 67215862 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 945,412 | 0.005558 | 67215862 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 906,703 | 437.557458 | 67215862 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 836,932 | 14,092.842154 | 67215862 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 816,061 | 4,461.510790 | 67215862 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 789,425 | 30,865,052.107113 | 67215862 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 728,524 | 80.735962 | 67215862 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 727,382 | 0.000000 | 67215862 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 718,652 | 492,724.231803 | 67215862 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 718,317 | 0.000021 | 67215862 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 683,647 | 0.013116 | 67215862 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 673,431 | 22,499,067.589059 | 67215862 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome_slipstream | USDC/SAPIEN | 4740 | 652,792 | 28.540021 | 67215862 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | ELSA/USDC | 100 | 644,353 | 0.108514 | 67215862 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 643,931 | 0.001704 | 67215862 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 602,389 | 0.033595 | 67215862 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/wstETH | 3000 | 508,667 | 0.802267 | 67215862 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 503,689 | 0.312234 | 67215862 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 488,256 | 4,557,198.555045 | 67215862 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 480,880 | 1,503.729986 | 67215862 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/MORPHO | 3000 | 480,811 | 1,243.935738 | 67215862 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 455,471 | 489,738.914952 | 67215862 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/AERO | 10000 | 443,721 | 4,432.635081 | 67215862 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 442,881 | 1,503.612210 | 67215862 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | FLOCK/USDC | 3000 | 430,890 | 0.023595 | 67215862 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/UNI | 10000 | 380,130 | 365.480297 | 67215862 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 354,837 | 1.853644 | 67215862 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 342,048 | 0.000007 | 67215862 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | USDC/MAI (stable) | 3000 | 339,312 | 1.346904 | 67215862 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 313,409 | 5,626.543863 | 67215862 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | AWE/USDC | 3000 | 311,598 | 0.040373 | 67215862 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | WETH/DEGEN | 3000 | 300,636 | 2,792,370.805805 | 67215862 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2718 | 293,977 | 61.118523 | 67215862 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | USDC/USDT | 100 | 270,549 | 1.002398 | 67215862 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/TALNT | 3000 | 256,175 | 31.415219 | 67215862 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,594 | 0.002839 | 67215862 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,748 | 0.700488 | 67215862 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/ADS | 3000 | 243,570 | 5,242.526493 | 67215862 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |

## Recherche d'opportunités
- Cycles : 42066 ; routes examinées : 476187120 ; candidats optimisés : 240022 ; net attendu > 0 : 226 ; dernier cycle 1481.6 ms
- Rejets (moteur) : {'spread_below_threshold': 462600868, 'liquidity_below_min': 7397181, 'negative_expected_net': 239796, 'borrow_bound_too_small': 159997, 'pool_quarantined': 11322, 'cycle_budget_exhausted': 4039}
- Enregistrements de la session : 115470 ; net attendu > 0 : 226 ; simulés (eth_call de la vraie tx) : 8 (ok 1, échec 7) ; étiquettes ghost N+1 : 0/4 positives
- Décisions : {'REJECTED': 115470} ; motifs de rejet : {'below_safety_margin': 132, 'negative_expected_net': 115244, 'p_lower_below_threshold': 222, 'reliability_not_demonstrated': 4, 'simulation_failed': 7, 'stale_data': 72}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67141885 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 161.794302 USDC | 0.100099 USDC | 0.000000 USDC | 0.004762 USDC | 0.095337 USDC (0.0877 €) | — | 5.89 | 0.241 (n=1374) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67141886 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 161.794302 USDC | 0.100099 USDC | 0.000000 USDC | 0.004762 USDC | 0.095337 USDC (0.0877 €) | — | 5.89 | 0.240 (n=1376) | REJECTED | stale_data(6259ms>4000.0), p_lower_below_threshold(0.24<0.75) |
| 67141885 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.109687 WETH | 0.000068 WETH | 0.000000 WETH | 0.000003 WETH | 0.000065 WETH (0.0874 €) | — | 5.88 | 0.241 (n=1374) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.24<0.75) |
| 67141886 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.109687 WETH | 0.000068 WETH | 0.000000 WETH | 0.000003 WETH | 0.000065 WETH (0.0874 €) | — | 5.88 | 0.240 (n=1376) | REJECTED | stale_data(6251ms>4000.0), simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.24<0.75) |
| 67141885 | USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 152.877178 USDC | 0.088382 USDC | 0.000000 USDC | 0.004762 USDC | 0.083620 USDC (0.0769 €) | — | 5.47 | 0.241 (n=1374) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67141886 | USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 152.877178 USDC | 0.088382 USDC | 0.000000 USDC | 0.004762 USDC | 0.083620 USDC (0.0769 €) | — | 5.47 | 0.240 (n=1376) | REJECTED | stale_data(6325ms>4000.0), p_lower_below_threshold(0.24<0.75) |
| 67141885 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH | 0.103150 WETH | 0.000060 WETH | 0.000000 WETH | 0.000003 WETH | 0.000057 WETH (0.0767 €) | — | 5.49 | 0.241 (n=1374) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.24<0.75) |
| 67141886 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH | 0.103150 WETH | 0.000060 WETH | 0.000000 WETH | 0.000003 WETH | 0.000057 WETH (0.0767 €) | — | 5.49 | 0.240 (n=1376) | REJECTED | stale_data(6318ms>4000.0), simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.24<0.75) |
| 67141885 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 113.698720 USDC | 0.075874 USDC | 0.000000 USDC | 0.004762 USDC | 0.071112 USDC (0.0654 €) | — | 6.25 | 0.352 (n=666) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67141886 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 113.698720 USDC | 0.075874 USDC | 0.000000 USDC | 0.004762 USDC | 0.071112 USDC (0.0654 €) | — | 6.25 | 0.351 (n=667) | REJECTED | stale_data(6204ms>4000.0), p_lower_below_threshold(0.35<0.75) |
| 67141885 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.077193 WETH | 0.000051 WETH | 0.000000 WETH | 0.000003 WETH | 0.000048 WETH (0.0652 €) | — | 6.24 | 0.352 (n=666) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.35<0.75) |
| 67141886 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.077193 WETH | 0.000051 WETH | 0.000000 WETH | 0.000003 WETH | 0.000048 WETH (0.0652 €) | — | 6.24 | 0.351 (n=667) | REJECTED | stale_data(6197ms>4000.0), simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.35<0.75) |
| 67141885 | USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 107.449785 USDC | 0.067395 USDC | 0.000000 USDC | 0.004762 USDC | 0.062633 USDC (0.0576 €) | — | 5.83 | 0.352 (n=666) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67141886 | USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 107.449785 USDC | 0.067395 USDC | 0.000000 USDC | 0.004762 USDC | 0.062633 USDC (0.0576 €) | — | 5.83 | 0.351 (n=667) | REJECTED | stale_data(6235ms>4000.0), p_lower_below_threshold(0.35<0.75) |
| 67141885 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH | 0.072903 WETH | 0.000046 WETH | 0.000000 WETH | 0.000003 WETH | 0.000042 WETH (0.0574 €) | — | 5.82 | 0.352 (n=666) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67141886 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH | 0.072903 WETH | 0.000046 WETH | 0.000000 WETH | 0.000003 WETH | 0.000042 WETH (0.0574 €) | — | 5.82 | 0.351 (n=667) | REJECTED | stale_data(6228ms>4000.0), p_lower_below_threshold(0.35<0.75) |
| 67141885 | USDC→[aerodrome]→LCAP→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 49.978260 USDC | 0.038265 USDC | 0.000000 USDC | 0.004544 USDC | 0.033721 USDC (0.0310 €) | — | 6.75 | 0.331 (n=255) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 67141886 | USDC→[aerodrome]→LCAP→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 49.978260 USDC | 0.038265 USDC | 0.000000 USDC | 0.004544 USDC | 0.033721 USDC (0.0310 €) | — | 6.75 | 0.331 (n=255) | REJECTED | stale_data(6088ms>4000.0), p_lower_below_threshold(0.33<0.75) |
| 67141885 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→LCAP→[aerodrome_slipstream]→WETH | 0.033868 WETH | 0.000026 WETH | 0.000000 WETH | 0.000003 WETH | 0.000023 WETH (0.0309 €) | — | 6.74 | 0.331 (n=255) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 67141886 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→LCAP→[aerodrome_slipstream]→WETH | 0.033868 WETH | 0.000026 WETH | 0.000000 WETH | 0.000003 WETH | 0.000023 WETH (0.0309 €) | — | 6.74 | 0.331 (n=255) | REJECTED | stale_data(6082ms>4000.0), p_lower_below_threshold(0.33<0.75) |
| 67141885 | USDC→[aerodrome]→LCAP→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 46.927965 USDC | 0.038096 USDC | 0.000000 USDC | 0.004544 USDC | 0.033552 USDC (0.0309 €) | — | 7.15 | 0.194 (n=348) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 67141886 | USDC→[aerodrome]→LCAP→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 46.927965 USDC | 0.038096 USDC | 0.000000 USDC | 0.004544 USDC | 0.033552 USDC (0.0309 €) | — | 7.15 | 0.194 (n=348) | REJECTED | stale_data(6069ms>4000.0), p_lower_below_threshold(0.19<0.75) |
| 67141885 | WETH→[uniswap_v3]→USDC→[aerodrome]→LCAP→[aerodrome_slipstream]→WETH | 0.031901 WETH | 0.000026 WETH | 0.000000 WETH | 0.000003 WETH | 0.000023 WETH (0.0307 €) | — | 7.12 | 0.194 (n=348) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 67141886 | WETH→[uniswap_v3]→USDC→[aerodrome]→LCAP→[aerodrome_slipstream]→WETH | 0.031901 WETH | 0.000026 WETH | 0.000000 WETH | 0.000003 WETH | 0.000023 WETH (0.0307 €) | — | 7.12 | 0.194 (n=348) | REJECTED | stale_data(6064ms>4000.0), p_lower_below_threshold(0.19<0.75) |
| 67141885 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 77.430560 USDC | 0.030260 USDC | 0.000000 USDC | 0.005002 USDC | 0.025258 USDC (0.0232 €) | — | 3.26 | 0.241 (n=1374) | REJECTED | p_lower_below_threshold(0.24<0.75) |

## Fiabilité et décision
- Observations ghost : 9099 ; taux observé 0.247 ; borne inférieure crédible (0.9) 0.241 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.1% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
