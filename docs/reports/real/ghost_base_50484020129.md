# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-19T17:08:19+00:00 ; durée 299.18 min ; blocs 72458844 → 72548598 (14258 vus)

## Connexion
- Requêtes RPC : 207551 ; erreurs : 325 ; latence p50/p95 : 238.9/1,012.1 ms
- Rafraîchissements d'état : 14259 ; âge des données au dernier bloc : 3.73 s ; changements de frais LP observés (pools à frais dynamiques) : 6919
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 14134 ; cycles déclenchés par événement : 3766 ; avance médiane sur le rafraîchissement multicall : 140 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,562.55 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 384 pools, 225 jetons, 11722 routes
- Par DEX : uniswap_v3 117, aerodrome 149, aerodrome_slipstream 81, pancakeswap_v3 27, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 128 (rejetés 2) → 533 jetons ; pools candidats 3497 (énumérés 228, par paires 0), mesurés 386, sous le plancher de 10000.0 $ : 2 → gardés 384 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1562.797973, 'cbBTC': 47142.994929, 'AERO': 0.397151}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,422,082 | 1,562.550196 | 72548598 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,535,138 | 0.033138 | 72548598 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,070,062 | 55.174979 | 72548598 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,730,808 | 0.033067 | 72548598 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,724,459 | 1,559.454719 | 72548598 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,342,563 | 0.000021 | 72548598 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,908,568 | 0.033147 | 72548598 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,715,258 | 1,559.363003 | 72548598 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,514,088 | 2.487725 | 72548598 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,385,583 | 1.000114 | 72548598 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,296,490 | 43,311.041242 | 72548598 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 231 | 1,889,344 | 1,559.213625 | 72548598 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,699,887 | 0.000021 | 72548598 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,391,789 | 1,276,404.534245 | 72548598 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,319,804 | 55.341419 | 72548598 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,317,174 | 0.033079 | 72548598 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,279,079 | 0.035510 | 72548598 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,113,813 | 0.000000 | 72548598 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,079,527 | 1,560.254766 | 72548598 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,054,207 | 87.435402 | 72548598 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,036,144 | 17.268527 | 72548598 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,003,200 | 0.000021 | 72548598 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 992,698 | 0.005660 | 72548598 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 926,608 | 476.592709 | 72548598 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 898,034 | 0.868038 | 72548598 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/AERO | 3000 | 858,935 | 3,881.693295 | 72548598 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 813,593 | 31,770,060.303493 | 72548598 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 811,834 | 14,387.193506 | 72548598 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | DRB/WETH | 10000 | 810,300 | 0.000000 | 72548598 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | USDC/SAPIEN | 4590 | 795,291 | 22.912755 | 72548598 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/BRETT | 10000 | 708,098 | 574,224.591064 | 72548598 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 687,632 | 0.000021 | 72548598 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/TOSHI | 10000 | 660,973 | 23,889,994.757342 | 72548598 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 650,880 | 898.428557 | 72548598 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | ELSA/USDC | 100 | 637,584 | 0.105544 | 72548598 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 623,129 | 0.001681 | 72548598 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 620,996 | 0.035214 | 72548598 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 616,644 | 0.010641 | 72548598 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | CRV/cbBTC | 3000 | 607,041 | 0.000003 | 72548598 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | USDC/NOCK | 3000 | 599,923 | 96.845959 | 72548598 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | USDC/USDT | 100 | 540,063 | 1.000719 | 72548598 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 529,092 | 0.797715 | 72548598 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 522,363 | 4,318,292.533737 | 72548598 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 513,980 | 0.323200 | 72548598 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 482,020 | 0.027707 | 72548598 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 470,921 | 3,909.264137 | 72548598 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 438,726 | 575,884.563110 | 72548598 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 436,106 | 1,559.521692 | 72548598 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 387,793 | 348.409889 | 72548598 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | WETH/USDC | 3000 | 376,872 | 1,563.799496 | 72548598 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/USDT | 8 | 372,565 | 1.000667 | 72548598 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 364,852 | 0.000009 | 72548598 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 344,432 | 2.331710 | 72548598 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 319,568 | 0.042465 | 72548598 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/MORPHO | 10000 | 315,745 | 0.578360 | 72548598 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | WETH/SPX | 10000 | 300,926 | 6,152.267043 | 72548598 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,493 | 1.357931 | 72548598 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 296,178 | 3,108,828.042991 | 72548598 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8409 | 284,578 | 55.253961 | 72548598 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/AERO | 10000 | 279,106 | 3,913.023369 | 72548598 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 18024 ; routes examinées : 211277328 ; candidats optimisés : 182995 ; net attendu > 0 : 71 ; dernier cycle 324.7 ms
- Rejets (moteur) : {'spread_below_threshold': 206330806, 'liquidity_below_min': 3033720, 'negative_expected_net': 182924, 'borrow_bound_too_small': 18634, 'unquotable': 11668, 'cycle_budget_exhausted': 10549}
- Enregistrements de la session : 63890 ; net attendu > 0 : 71 ; simulés (eth_call de la vraie tx) : 8 (ok 5, échec 3) ; étiquettes ghost N+1 : 5/8 positives
- Décisions : {'REJECTED': 63890} ; motifs de rejet : {'below_safety_margin': 17, 'negative_expected_net': 63819, 'p_lower_below_threshold': 67, 'reliability_not_demonstrated': 4, 'simulation_failed': 3}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 72515580 | cbBTC→[uniswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.001891 cbBTC | 0.000006 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000006 cbBTC (0.2714 €) | — | 33.00 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[uniswap_v3]→USDC | 88.468488 USDC | 0.299049 USDC | 0.000000 USDC | 0.004706 USDC | 0.294343 USDC (0.2708 €) | — | 33.27 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.001884 cbBTC | 0.000006 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000006 cbBTC (0.2701 €) | — | 32.96 | 0.139 (n=73) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 91.742718 USDC | 0.297439 USDC | 0.000000 USDC | 0.004706 USDC | 0.292733 USDC (0.2693 €) | — | 31.91 | 0.139 (n=73) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 72515580 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.001498 cbBTC | 0.000005 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000005 cbBTC (0.2288 €) | — | 35.12 | 0.139 (n=73) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 72515580 | cbBTC→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.001724 cbBTC | 0.000005 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000005 cbBTC (0.2288 €) | — | 30.52 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 74.593737 USDC | 0.252984 USDC | 0.000000 USDC | 0.004943 USDC | 0.248041 USDC (0.2282 €) | — | 33.25 | 0.139 (n=73) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→USDC | 84.618091 USDC | 0.252593 USDC | 0.000000 USDC | 0.004706 USDC | 0.247887 USDC (0.2281 €) | — | 29.29 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | cbBTC→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.000597 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0857 €) | — | 32.98 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→USDC | 28.488660 USDC | 0.096955 USDC | 0.000000 USDC | 0.004706 USDC | 0.092249 USDC (0.0849 €) | — | 32.38 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | cbBTC→[uniswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.001001 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0757 €) | — | 17.38 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[uniswap_v3]→USDC | 47.123900 USDC | 0.086336 USDC | 0.000000 USDC | 0.004706 USDC | 0.081630 USDC (0.0751 €) | — | 17.32 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 72515580 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.017559 WETH | 0.000052 WETH | 0.000000 WETH | 0.000003 WETH | 0.000049 WETH (0.0704 €) | 0.000049 WETH | 27.87 | 0.139 (n=73) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 27.397454 USDC | 0.081102 USDC | 0.000000 USDC | 0.004706 USDC | 0.076396 USDC (0.0703 €) | — | 27.88 | 0.139 (n=73) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 72515580 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.017413 WETH | 0.000051 WETH | 0.000000 WETH | 0.000003 WETH | 0.000048 WETH (0.0688 €) | 0.000048 WETH | 27.48 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 27.126778 USDC | 0.079388 USDC | 0.000000 USDC | 0.004706 USDC | 0.074682 USDC (0.0687 €) | — | 27.53 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | WETH→[sushiswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.017017 WETH | 0.000051 WETH | 0.000000 WETH | 0.000003 WETH | 0.000048 WETH (0.0685 €) | 0.000048 WETH | 27.99 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[sushiswap_v3]→USDC | 26.477817 USDC | 0.079047 USDC | 0.000000 USDC | 0.004706 USDC | 0.074341 USDC (0.0684 €) | — | 28.08 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.017280 WETH | 0.000051 WETH | 0.000000 WETH | 0.000003 WETH | 0.000048 WETH (0.0683 €) | — | 27.50 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 26.903562 USDC | 0.078890 USDC | 0.000000 USDC | 0.004706 USDC | 0.074184 USDC (0.0682 €) | — | 27.57 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.017232 WETH | 0.000050 WETH | 0.000000 WETH | 0.000003 WETH | 0.000047 WETH (0.0676 €) | — | 27.28 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 26.834533 USDC | 0.078077 USDC | 0.000000 USDC | 0.004706 USDC | 0.073371 USDC (0.0675 €) | — | 27.34 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.017176 WETH | 0.000050 WETH | 0.000000 WETH | 0.000003 WETH | 0.000047 WETH (0.0672 €) | — | 27.23 | 0.139 (n=73) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 26.647754 USDC | 0.077702 USDC | 0.000000 USDC | 0.004706 USDC | 0.072996 USDC (0.0672 €) | — | 27.39 | 0.139 (n=73) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 72515580 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.016739 WETH | 0.000049 WETH | 0.000000 WETH | 0.000003 WETH | 0.000046 WETH (0.0666 €) | — | 27.67 | 0.014 (n=150) | REJECTED | p_lower_below_threshold(0.01<0.75) |

## Fiabilité et décision
- Observations ghost : 9358 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
