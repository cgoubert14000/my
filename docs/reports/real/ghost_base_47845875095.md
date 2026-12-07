# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-07T18:24:48+00:00 ; durée 205.81 min ; blocs 67325799 → 67387519 (19816 vus)

## Connexion
- Requêtes RPC : 169059 ; erreurs : 75 ; latence p50/p95 : 119.7/968.4 ms
- Rafraîchissements d'état : 19816 ; âge des données au dernier bloc : 6.09 s ; changements de frais LP observés (pools à frais dynamiques) : 12748
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 5357 ; cycles déclenchés par événement : 1079 ; avance médiane sur le rafraîchissement multicall : 175 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,470.63 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 230 jetons, 11526 routes
- Par DEX : uniswap_v3 111, aerodrome 155, aerodrome_slipstream 81, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3534 (énumérés 235, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1451.28893, 'cbBTC': 46527.731562, 'AERO': 0.319484}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,262,015 | 1,470.627875 | 67387520 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,323,116 | 0.030599 | 67387520 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,874,830 | 0.030660 | 67387520 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,548,330 | 58.156328 | 67387520 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,401,052 | 0.000021 | 67387520 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,254,744 | 1,473.517269 | 67387520 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,006,787 | 0.030601 | 67387520 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,532,185 | 0.997407 | 67387520 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,514,498 | 1,473.421109 | 67387520 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,377,569 | 3.096234 | 67387520 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,176,043 | 42,731.817136 | 67387520 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 278 | 1,870,720 | 1,473.636847 | 67387520 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,432,446 | 0.000021 | 67387520 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,371,043 | 1,165,126.146431 | 67387520 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,520 | 0.853181 | 67387520 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,358,698 | 0.030648 | 67387520 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,117,697 | 58.565632 | 67387520 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,111,001 | 0.039474 | 67387520 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,107,955 | 0.000000 | 67387520 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,105,266 | 14.562938 | 67387520 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,046,397 | 1,469.751831 | 67387520 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,040,879 | 0.000021 | 67387520 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome | USDC/SEND | 3000 | 1,035,121 | 90.689522 | 67387520 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 925,462 | 0.005561 | 67387520 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 888,038 | 435.470806 | 67387520 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 827,798 | 14,212.768072 | 67387520 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 788,568 | 4,538.950378 | 67387520 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 770,925 | 31,223,896.948065 | 67387520 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 732,175 | 0.014966 | 67387520 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 712,850 | 0.000021 | 67387520 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 701,772 | 495,279.212555 | 67387520 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 691,787 | 0.000000 | 67387520 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | ELSA/USDC | 100 | 671,334 | 0.117638 | 67387520 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 657,332 | 22,583,842.157203 | 67387520 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 656,800 | 80.798853 | 67387520 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 631,918 | 0.001664 | 67387520 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome_slipstream | USDC/SAPIEN | 6165 | 616,348 | 30.886017 | 67387520 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | QUID/USDC | 100 | 605,547 | 0.033867 | 67387520 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/MORPHO | 3000 | 502,857 | 1,150.856235 | 67387520 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 500,857 | 0.308697 | 67387520 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 497,665 | 0.802267 | 67387520 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 485,604 | 4,411,106.689712 | 67387520 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 475,651 | 1,470.132555 | 67387520 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 444,444 | 498,158.153067 | 67387520 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 434,761 | 1,473.520439 | 67387520 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | FLOCK/USDC | 3000 | 430,996 | 0.023598 | 67387520 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 429,925 | 4,517.834658 | 67387520 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 364,771 | 372.016277 | 67387520 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 347,545 | 1.938705 | 67387520 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 332,945 | 0.000007 | 67387520 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | USDC/MAI (stable) | 3000 | 332,671 | 1.349071 | 67387520 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 309,698 | 0.039882 | 67387520 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 306,162 | 5,643.763589 | 67387520 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 2793 | 292,459 | 58.150195 | 67387520 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/DEGEN | 3000 | 290,370 | 2,842,547.005984 | 67387520 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/USDT | 100 | 272,332 | 1.002910 | 67387520 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/TALNT | 3000 | 256,257 | 31.395054 | 67387520 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,916 | 0.002846 | 67387520 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67387520 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/ADS | 3000 | 238,611 | 5,228.998850 | 67387520 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |

## Recherche d'opportunités
- Cycles : 20894 ; routes examinées : 240824244 ; candidats optimisés : 591980 ; net attendu > 0 : 406 ; dernier cycle 721.1 ms
- Rejets (moteur) : {'spread_below_threshold': 232449636, 'liquidity_below_min': 4903947, 'negative_expected_net': 591574, 'unquotable': 459574, 'borrow_bound_too_small': 40785, 'cycle_budget_exhausted': 19076}
- Enregistrements de la session : 373081 ; net attendu > 0 : 406 ; simulés (eth_call de la vraie tx) : 39 (ok 27, échec 12) ; étiquettes ghost N+1 : 16/35 positives
- Décisions : {'REJECTED': 373081} ; motifs de rejet : {'below_safety_margin': 306, 'negative_expected_net': 372675, 'p_lower_below_threshold': 393, 'reliability_not_demonstrated': 13, 'sim_below_estimate': 4, 'simulation_failed': 12, 'stale_data': 6}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67385889 | USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC→[uniswap_v3]→USDC | 446.599178 USDC | 0.299485 USDC | 0.000000 USDC | 0.004251 USDC | 0.295234 USDC (0.2716 €) | — | 6.61 | 0.195 (n=351) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |
| 67385889 | cbBTC→[uniswap_v3]→USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC | 0.008970 cbBTC | 0.000006 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000006 cbBTC (0.2710 €) | — | 6.84 | 0.195 (n=351) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |
| 67336892 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 735.999676 USDC | 0.288996 USDC | 0.000000 USDC | 0.007888 USDC | 0.281108 USDC (0.2586 €) | — | 3.82 | 0.094 (n=125) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.500916 WETH | 0.000196 WETH | 0.000000 WETH | 0.000005 WETH | 0.000191 WETH (0.2581 €) | 0.000191 WETH | 3.81 | 0.094 (n=125) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 67385889 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC | 0.005014 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000003 cbBTC (0.1257 €) | — | 5.68 | 0.328 (n=257) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 67336892 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 325.219745 USDC | 0.129443 USDC | 0.000000 USDC | 0.008412 USDC | 0.121031 USDC (0.1113 €) | — | 3.72 | 0.080 (n=525) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.221830 WETH | 0.000088 WETH | 0.000000 WETH | 0.000006 WETH | 0.000082 WETH (0.1111 €) | 0.000082 WETH | 3.71 | 0.080 (n=525) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 67336892 | USDC→[aerodrome]→AERO→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 304.096481 USDC | 0.129389 USDC | 0.000000 USDC | 0.010065 USDC | 0.119324 USDC (0.1098 €) | — | 3.92 | 0.193 (n=350) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[aerodrome]→AERO→[uniswap_v3]→WETH | 0.206839 WETH | 0.000088 WETH | 0.000000 WETH | 0.000007 WETH | 0.000081 WETH (0.1095 €) | 0.000081 WETH | 3.92 | 0.193 (n=350) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 67336892 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 242.868327 USDC | 0.103683 USDC | 0.000000 USDC | 0.007888 USDC | 0.095795 USDC (0.0881 €) | — | 3.94 | 0.094 (n=125) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.165624 WETH | 0.000070 WETH | 0.000000 WETH | 0.000005 WETH | 0.000065 WETH (0.0879 €) | — | 3.93 | 0.094 (n=125) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 67336892 | USDC→[uniswap_v2]→WETH→[uniswap_v3]→USDC | 223.112072 USDC | 0.100172 USDC | 0.000000 USDC | 0.006817 USDC | 0.093355 USDC (0.0859 €) | — | 4.18 | 0.002 (n=5) | REJECTED | reliability_not_demonstrated |
| 67336892 | WETH→[uniswap_v3]→USDC→[uniswap_v2]→WETH | 0.151934 WETH | 0.000068 WETH | 0.000000 WETH | 0.000005 WETH | 0.000063 WETH (0.0857 €) | — | 4.18 | 0.002 (n=5) | REJECTED | reliability_not_demonstrated |
| 67327492 | USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC→[uniswap_v3]→USDC | 265.575758 USDC | 0.104928 USDC | 0.000000 USDC | 0.015615 USDC | 0.089313 USDC (0.0822 €) | — | 3.36 | 0.194 (n=348) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |
| 67327492 | cbBTC→[uniswap_v3]→USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC | 0.005310 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0816 €) | — | 3.54 | 0.194 (n=348) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |
| 67336892 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 152.958858 USDC | 0.094372 USDC | 0.000000 USDC | 0.011065 USDC | 0.083307 USDC (0.0766 €) | — | 5.45 | 0.355 (n=673) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.103999 WETH | 0.000064 WETH | 0.000000 WETH | 0.000008 WETH | 0.000057 WETH (0.0765 €) | — | 5.44 | 0.355 (n=673) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 67327063 | USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 220.564606 USDC | 0.096261 USDC | 0.000000 USDC | 0.013649 USDC | 0.082612 USDC (0.0760 €) | 0.012418 USDC | 3.75 | 0.331 (n=255) | REJECTED | sim_below_estimate(26067<96261), p_lower_below_threshold(0.33<0.75) |
| 67327063 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC | 0.004423 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0754 €) | 0.000000 cbBTC | 3.96 | 0.331 (n=255) | REJECTED | sim_below_estimate(64<204), p_lower_below_threshold(0.33<0.75) |
| 67336892 | USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 145.059392 USDC | 0.084886 USDC | 0.000000 USDC | 0.011065 USDC | 0.073821 USDC (0.0679 €) | — | 5.09 | 0.355 (n=673) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH | 0.098849 WETH | 0.000058 WETH | 0.000000 WETH | 0.000008 WETH | 0.000050 WETH (0.0677 €) | — | 5.07 | 0.355 (n=673) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 67336892 | USDC→[pancakeswap_v3]→USDT→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 142.063788 USDC | 0.083180 USDC | 0.000000 USDC | 0.011065 USDC | 0.072115 USDC (0.0663 €) | — | 5.08 | 0.243 (n=1381) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→USDT→[uniswap_v3]→WETH | 0.096954 WETH | 0.000057 WETH | 0.000000 WETH | 0.000008 WETH | 0.000049 WETH (0.0662 €) | — | 5.05 | 0.243 (n=1381) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67336892 | USDC→[aerodrome]→AERO→[aerodrome]→WETH→[uniswap_v3]→USDC | 118.387614 USDC | 0.078510 USDC | 0.000000 USDC | 0.009589 USDC | 0.068921 USDC (0.0634 €) | — | 5.82 | 0.193 (n=350) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[aerodrome]→AERO→[aerodrome]→WETH | 0.080665 WETH | 0.000053 WETH | 0.000000 WETH | 0.000007 WETH | 0.000047 WETH (0.0633 €) | — | 5.81 | 0.193 (n=350) | REJECTED | p_lower_below_threshold(0.19<0.75) |

## Fiabilité et décision
- Observations ghost : 9152 ; taux observé 0.249 ; borne inférieure crédible (0.9) 0.243 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.3% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ✅ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
