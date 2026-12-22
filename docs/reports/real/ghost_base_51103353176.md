# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-22T19:38:02+00:00 ; durée 197.9 min ; blocs 73830123 → 73889467 (9571 vus)

## Connexion
- Requêtes RPC : 101554 ; erreurs : 5 ; latence p50/p95 : 279.5/1,269.1 ms
- Rafraîchissements d'état : 9571 ; âge des données au dernier bloc : 7.22 s ; changements de frais LP observés (pools à frais dynamiques) : 4577
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 6291 ; cycles déclenchés par événement : 2245 ; avance médiane sur le rafraîchissement multicall : 498 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,473.76 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 374 pools, 219 jetons, 11480 routes
- Par DEX : uniswap_v3 114, aerodrome 146, aerodrome_slipstream 80, pancakeswap_v3 25, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3477 (énumérés 224, par paires 0), mesurés 376, sous le plancher de 10000.0 $ : 2 → gardés 374 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1469.113101, 'cbBTC': 45307.586215, 'AERO': 0.378091}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,306,299 | 1,473.758872 | 73889493 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,441,806 | 0.032602 | 73889493 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,918,729 | 51.252684 | 73889493 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,244,650 | 0.032522 | 73889493 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,647,690 | 0.000022 | 73889493 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,582,394 | 1,476.313409 | 73889493 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,537,111 | 1,476.348948 | 73889493 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,516,870 | 0.032604 | 73889493 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,376,190 | 2.659250 | 73889493 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,375,134 | 1.000003 | 73889493 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,180,497 | 42,735.135820 | 73889493 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 162 | 1,760,869 | 1,476.225796 | 73889493 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,669,437 | 0.000022 | 73889493 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,356,354 | 0.866555 | 73889493 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,305,347 | 1,290,827.984935 | 73889493 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,261,696 | 51.237170 | 73889493 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2510 | 1,236,959 | 0.032538 | 73889493 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,230,909 | 0.035001 | 73889493 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,062,784 | 86.029857 | 73889493 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,048,863 | 1,473.581167 | 73889493 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,013,074 | 18.379068 | 73889493 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 976,518 | 0.000000 | 73889493 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 930,369 | 0.005591 | 73889493 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 448 | 928,293 | 0.000022 | 73889493 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 869,827 | 477.042867 | 73889493 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 807,878 | 3,921.515811 | 73889493 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 780,440 | 0.000000 | 73889493 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 773,230 | 14,614.248345 | 73889493 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 769,340 | 31,631,107.639662 | 73889493 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 747,516 | 25.116660 | 73889493 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/BRETT | 10000 | 661,806 | 589,902.459220 | 73889493 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 661,434 | 0.012215 | 73889493 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 659,579 | 0.000022 | 73889493 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | QUID/USDC | 100 | 652,068 | 0.038148 | 73889493 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 624,617 | 23,822,588.503406 | 73889493 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 616,499 | 977.786348 | 73889493 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 595,832 | 0.001672 | 73889493 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 592,336 | 99.342626 | 73889493 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 581,563 | 0.088788 | 73889493 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 558,276 | 0.000003 | 73889493 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 541,881 | 0.360083 | 73889493 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 522,742 | 1.001505 | 73889493 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 498,972 | 0.797874 | 73889493 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 490,538 | 4,357,397.350091 | 73889493 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 444,202 | 0.024575 | 73889493 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 441,915 | 3,894.909665 | 73889493 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 410,828 | 1,476.440116 | 73889493 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4043 | 408,077 | 593,279.254213 | 73889493 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 385,519 | 347.657133 | 73889493 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 8 | 384,315 | 1.001430 | 73889493 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 365,417 | 1,474.665211 | 73889493 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 341,422 | 0.000008 | 73889493 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 316,698 | 0.041706 | 73889493 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,959 | 1.362143 | 73889493 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/cbZEC | 10000 | 298,980 | 2.462972 | 73889493 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/DEGEN | 3000 | 280,174 | 3,107,797.552552 | 73889493 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | EURC/USDC | 500 | 274,172 | 1.070903 | 73889493 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | WETH/SPX | 10000 | 273,267 | 6,011.098410 | 73889493 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 264,948 | 0.032613 | 73889493 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/TALNT | 3000 | 261,635 | 30.117737 | 73889493 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 11815 ; routes examinées : 135636200 ; candidats optimisés : 721342 ; net attendu > 0 : 267 ; dernier cycle 168.6 ms
- Rejets (moteur) : {'spread_below_threshold': 132476804, 'liquidity_below_min': 1944577, 'negative_expected_net': 721075, 'unquotable': 203324, 'borrow_bound_too_small': 31137, 'cycle_budget_exhausted': 4188}
- Enregistrements de la session : 701308 ; net attendu > 0 : 267 ; simulés (eth_call de la vraie tx) : 32 (ok 20, échec 12) ; étiquettes ghost N+1 : 7/31 positives
- Décisions : {'REJECTED': 701308} ; motifs de rejet : {'below_safety_margin': 98, 'negative_expected_net': 701041, 'p_lower_below_threshold': 259, 'reliability_not_demonstrated': 8, 'simulation_failed': 12, 'stale_data': 34}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 73853498 | USDC→[uniswap_v3]→ICNT→[pancakeswap_v3]→USDC | 188.512758 USDC | 0.338719 USDC | 0.000000 USDC | 0.004189 USDC | 0.334530 USDC (0.3078 €) | 0.334530 USDC | 17.75 | 0.011 (n=126) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 73853498 | USDC→[uniswap_v3]→ICNT→[pancakeswap_v3]→USDC | 188.512758 USDC | 0.338719 USDC | 0.000000 USDC | 0.004189 USDC | 0.334530 USDC (0.3078 €) | — | 17.75 | 0.011 (n=126) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.01<0.75) |
| 73875604 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.376829 WETH | 0.000120 WETH | 0.000000 WETH | 0.000002 WETH | 0.000118 WETH (0.1598 €) | 0.000118 WETH | 3.13 | 0.086 (n=540) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 73884906 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→VIRTUAL→[uniswap_v3]→USDC | 123.769217 USDC | 0.117904 USDC | 0.000000 USDC | 0.004434 USDC | 0.113470 USDC (0.1044 €) | — | 9.17 | 0.193 (n=272) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 73884906 | WETH→[aerodrome_slipstream]→VIRTUAL→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.084350 WETH | 0.000080 WETH | 0.000000 WETH | 0.000003 WETH | 0.000077 WETH (0.1044 €) | — | 9.13 | 0.193 (n=272) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |
| 73884906 | WETH→[aerodrome_slipstream]→VIRTUAL→[uniswap_v3]→WETH | 0.085005 WETH | 0.000079 WETH | 0.000000 WETH | 0.000002 WETH | 0.000077 WETH (0.1042 €) | — | 9.05 | 0.054 (n=39) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.05<0.75) |
| 73885363 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.021687 WETH | 0.000075 WETH | 0.000000 WETH | 0.000003 WETH | 0.000072 WETH (0.0975 €) | 0.000072 WETH | 33.18 | 0.084 (n=80) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 73885363 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 31.958643 USDC | 0.110539 USDC | 0.000000 USDC | 0.004658 USDC | 0.105881 USDC (0.0974 €) | — | 33.13 | 0.084 (n=80) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 73885363 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.021726 WETH | 0.000075 WETH | 0.000000 WETH | 0.000003 WETH | 0.000071 WETH (0.0968 €) | 0.000071 WETH | 32.88 | 0.135 (n=75) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 73885363 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 31.833242 USDC | 0.109767 USDC | 0.000000 USDC | 0.004658 USDC | 0.105109 USDC (0.0967 €) | — | 33.02 | 0.135 (n=75) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 73885363 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.021594 WETH | 0.000074 WETH | 0.000000 WETH | 0.000003 WETH | 0.000071 WETH (0.0960 €) | 0.000071 WETH | 32.81 | 0.084 (n=80) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 73885363 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 31.754292 USDC | 0.108913 USDC | 0.000000 USDC | 0.004658 USDC | 0.104255 USDC (0.0959 €) | — | 32.83 | 0.084 (n=80) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 73884906 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→VIRTUAL→[uniswap_v3]→USDC | 117.160037 USDC | 0.108556 USDC | 0.000000 USDC | 0.004434 USDC | 0.104122 USDC (0.0958 €) | — | 8.89 | 0.145 (n=185) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 73884906 | WETH→[aerodrome_slipstream]→VIRTUAL→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.079702 WETH | 0.000074 WETH | 0.000000 WETH | 0.000003 WETH | 0.000071 WETH (0.0957 €) | — | 8.87 | 0.145 (n=185) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.14<0.75) |
| 73884906 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→VIRTUAL→[uniswap_v3]→USDC | 115.337026 USDC | 0.106383 USDC | 0.000000 USDC | 0.004434 USDC | 0.101949 USDC (0.0938 €) | — | 8.84 | 0.145 (n=185) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 73884906 | WETH→[aerodrome_slipstream]→VIRTUAL→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.078391 WETH | 0.000072 WETH | 0.000000 WETH | 0.000003 WETH | 0.000069 WETH (0.0937 €) | — | 8.83 | 0.145 (n=185) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 73885363 | WETH→[sushiswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.020935 WETH | 0.000072 WETH | 0.000000 WETH | 0.000003 WETH | 0.000069 WETH (0.0935 €) | — | 32.97 | 0.084 (n=80) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 73885363 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[sushiswap_v3]→USDC | 30.730940 USDC | 0.106191 USDC | 0.000000 USDC | 0.004658 USDC | 0.101533 USDC (0.0934 €) | — | 33.04 | 0.084 (n=80) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 73885363 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.021059 WETH | 0.000071 WETH | 0.000000 WETH | 0.000003 WETH | 0.000068 WETH (0.0920 €) | — | 32.25 | 0.135 (n=75) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 73885363 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 30.941583 USDC | 0.104573 USDC | 0.000000 USDC | 0.004658 USDC | 0.099915 USDC (0.0919 €) | — | 32.29 | 0.135 (n=75) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 73885363 | WETH→[aerodrome]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.020312 WETH | 0.000068 WETH | 0.000000 WETH | 0.000003 WETH | 0.000065 WETH (0.0885 €) | — | 32.15 | 0.014 (n=152) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 73885363 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.020795 WETH | 0.000068 WETH | 0.000000 WETH | 0.000003 WETH | 0.000065 WETH (0.0884 €) | — | 31.39 | 0.084 (n=80) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 73885363 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[aerodrome]→USDC | 29.811318 USDC | 0.100504 USDC | 0.000000 USDC | 0.004454 USDC | 0.096050 USDC (0.0884 €) | — | 32.22 | 0.014 (n=152) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 73885363 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 30.517614 USDC | 0.100696 USDC | 0.000000 USDC | 0.004658 USDC | 0.096038 USDC (0.0884 €) | — | 31.47 | 0.084 (n=80) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 73884906 | WETH→[aerodrome_slipstream]→VIRTUAL→[uniswap_v2]→WETH | 0.057948 WETH | 0.000064 WETH | 0.000000 WETH | 0.000002 WETH | 0.000062 WETH (0.0839 €) | — | 10.68 | 0.001 (n=8) | REJECTED | reliability_not_demonstrated |

## Fiabilité et décision
- Observations ghost : 9412 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ✅ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
