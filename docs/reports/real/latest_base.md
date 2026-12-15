# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-15T08:11:16+00:00 ; durée 271.63 min ; blocs 70577979 → 70659473 (25917 vus)

## Connexion
- Requêtes RPC : 192635 ; erreurs : 18 ; latence p50/p95 : 302.4/1,281.7 ms
- Rafraîchissements d'état : 25917 ; âge des données au dernier bloc : 5.85 s ; changements de frais LP observés (pools à frais dynamiques) : 12251
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 8809 ; cycles déclenchés par événement : 3388 ; avance médiane sur le rafraîchissement multicall : 237 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,366.05 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 371 pools, 223 jetons, 10542 routes
- Par DEX : uniswap_v3 109, aerodrome 149, aerodrome_slipstream 78, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3500 (énumérés 226, par paires 0), mesurés 373, sous le plancher de 10000.0 $ : 2 → gardés 371 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1381.498118, 'cbBTC': 45185.50884, 'AERO': 0.317239}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 67,146,215 | 1,366.052611 | 70659490 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,368,812 | 0.030943 | 70659490 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 5,778,296 | 64.260326 | 70659490 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,729,010 | 0.030967 | 70659490 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,028,089 | 0.000023 | 70659490 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,888,034 | 1,362.612855 | 70659490 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,743,085 | 0.030949 | 70659490 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,322,600 | 0.999180 | 70659490 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,321,540 | 1,362.469225 | 70659490 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,274,162 | 3.176552 | 70659490 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,068,691 | 40,794.827316 | 70659490 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 146 | 1,633,989 | 1,362.475870 | 70659490 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,532,157 | 0.000023 | 70659490 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,267,616 | 1,176,053.017419 | 70659490 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,206,230 | 0.030954 | 70659490 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,090,917 | 0.866019 | 70659490 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,090,674 | 64.330707 | 70659490 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,064,802 | 16.036180 | 70659490 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,044,010 | 89.151880 | 70659490 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/VVV | 3000 | 1,041,816 | 0.047136 | 70659490 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,009,601 | 1,365.953157 | 70659490 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 964,582 | 0.000000 | 70659490 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 496 | 900,420 | 0.000023 | 70659490 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 898,198 | 0.005904 | 70659490 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 815,542 | 460.873415 | 70659490 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 763,097 | 4,333.307897 | 70659490 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | USDC/SAPIEN | 4760 | 758,917 | 24.266466 | 70659490 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 747,755 | 14,911.709751 | 70659490 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 705,203 | 32,626,103.314908 | 70659490 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 671,837 | 0.000000 | 70659490 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 655,136 | 0.000023 | 70659490 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 644,850 | 83.821392 | 70659490 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 633,676 | 0.104479 | 70659490 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/BRETT | 10000 | 622,445 | 564,906.115725 | 70659490 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 600,123 | 22,424,570.076166 | 70659490 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 599,995 | 0.033372 | 70659490 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 578,882 | 0.009450 | 70659490 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 576,951 | 0.001644 | 70659490 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 527,120 | 1,086.361044 | 70659490 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 483,142 | 0.286403 | 70659490 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 462,039 | 0.799504 | 70659490 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 458,818 | 4,274,068.657951 | 70659490 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 442,439 | 0.000003 | 70659490 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 437,684 | 0.024130 | 70659490 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 400,229 | 1,362.839234 | 70659490 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 396,589 | 4,327.740564 | 70659490 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 386,162 | 566,246.190750 | 70659490 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/USDC | 3000 | 354,056 | 1,366.232794 | 70659490 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 340,551 | 365.195616 | 70659490 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 326,438 | 2.182774 | 70659490 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 313,792 | 0.000007 | 70659490 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 307,395 | 1.001933 | 70659490 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 307,279 | 0.039262 | 70659490 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 296,273 | 1.391627 | 70659490 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 277,184 | 0.030940 | 70659490 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | WETH/SPX | 10000 | 272,972 | 6,125.825014 | 70659490 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 263,338 | 2,984,995.507424 | 70659490 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 257,446 | 31.105864 | 70659490 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,984 | 0.701605 | 70659490 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | WETH/VVV | 8409 | 249,917 | 64.319780 | 70659490 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 29304 ; routes examinées : 308922768 ; candidats optimisés : 152330 ; net attendu > 0 : 36 ; dernier cycle 532.3 ms
- Rejets (moteur) : {'spread_below_threshold': 299060470, 'liquidity_below_min': 5321002, 'unquotable': 541888, 'negative_expected_net': 152294, 'borrow_bound_too_small': 30394, 'cycle_budget_exhausted': 1456}
- Enregistrements de la session : 17562 ; net attendu > 0 : 33 ; simulés (eth_call de la vraie tx) : 2 (ok 0, échec 2) ; étiquettes ghost N+1 : 2/2 positives
- Décisions : {'REJECTED': 17562} ; motifs de rejet : {'below_safety_margin': 31, 'negative_expected_net': 17529, 'p_lower_below_threshold': 32, 'reliability_not_demonstrated': 1, 'simulation_failed': 2}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 70642295 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 58.559916 USDC | 0.015926 USDC | 0.000000 USDC | 0.004131 USDC | 0.011795 USDC (0.0109 €) | — | 2.01 | 0.294 (n=1773) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.29<0.75) |
| 70642295 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.042976 WETH | 0.000012 WETH | 0.000000 WETH | 0.000003 WETH | 0.000009 WETH (0.0108 €) | — | 2.00 | 0.294 (n=1773) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.29<0.75) |
| 70587664 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001564 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0095 €) | — | 1.47 | 0.148 (n=63) | REJECTED | below_safety_margin(23<31), p_lower_below_threshold(0.15<0.75) |
| 70587662 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001564 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0095 €) | — | 1.47 | 0.148 (n=63) | REJECTED | below_safety_margin(23<31), p_lower_below_threshold(0.15<0.75) |
| 70587664 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 71.834754 USDC | 0.014568 USDC | 0.000000 USDC | 0.004358 USDC | 0.010210 USDC (0.0094 €) | — | 1.42 | 0.148 (n=63) | REJECTED | below_safety_margin(10210<14366), p_lower_below_threshold(0.15<0.75) |
| 70587662 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 71.834754 USDC | 0.014568 USDC | 0.000000 USDC | 0.004358 USDC | 0.010210 USDC (0.0094 €) | — | 1.42 | 0.148 (n=63) | REJECTED | below_safety_margin(10210<14366), p_lower_below_threshold(0.15<0.75) |
| 70587664 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.052389 WETH | 0.000011 WETH | 0.000000 WETH | 0.000003 WETH | 0.000007 WETH (0.0094 €) | — | 1.42 | 0.148 (n=63) | REJECTED | below_safety_margin(7425918490617<10477728494174), p_lower_below_threshold(0.15<0.75) |
| 70587662 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.052389 WETH | 0.000011 WETH | 0.000000 WETH | 0.000003 WETH | 0.000007 WETH (0.0094 €) | — | 1.42 | 0.148 (n=63) | REJECTED | below_safety_margin(7425918490617<10477728494174), p_lower_below_threshold(0.15<0.75) |
| 70642295 | USDC→[pancakeswap_v3]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 53.295033 USDC | 0.013486 USDC | 0.000000 USDC | 0.004131 USDC | 0.009355 USDC (0.0086 €) | — | 1.76 | 0.294 (n=1773) | REJECTED | below_safety_margin(9355<10659), p_lower_below_threshold(0.29<0.75) |
| 70642295 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→USDT→[uniswap_v3]→WETH | 0.039240 WETH | 0.000010 WETH | 0.000000 WETH | 0.000003 WETH | 0.000007 WETH (0.0086 €) | — | 1.74 | 0.294 (n=1773) | REJECTED | below_safety_margin(6827801648007<7847997470319), p_lower_below_threshold(0.29<0.75) |
| 70642295 | USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 51.895805 USDC | 0.012401 USDC | 0.000000 USDC | 0.004131 USDC | 0.008270 USDC (0.0076 €) | — | 1.59 | 0.294 (n=1773) | REJECTED | below_safety_margin(8270<10379), p_lower_below_threshold(0.29<0.75) |
| 70642295 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH | 0.037902 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0076 €) | — | 1.59 | 0.294 (n=1773) | REJECTED | below_safety_margin(6033697873728<7580441744482), p_lower_below_threshold(0.29<0.75) |
| 70587664 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.035429 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0041 €) | — | 0.92 | 0.294 (n=1773) | REJECTED | below_safety_margin(3275696765025<7085776070539), p_lower_below_threshold(0.29<0.75) |
| 70587662 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.035429 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0041 €) | — | 0.92 | 0.294 (n=1773) | REJECTED | below_safety_margin(3275696765025<7085776070539), p_lower_below_threshold(0.29<0.75) |
| 70587664 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 39.970239 USDC | 0.008529 USDC | 0.000000 USDC | 0.004149 USDC | 0.004380 USDC (0.0040 €) | — | 1.10 | 0.294 (n=1773) | REJECTED | below_safety_margin(4380<7994), p_lower_below_threshold(0.29<0.75) |
| 70587662 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 39.970239 USDC | 0.008529 USDC | 0.000000 USDC | 0.004149 USDC | 0.004380 USDC (0.0040 €) | — | 1.10 | 0.294 (n=1773) | REJECTED | below_safety_margin(4380<7994), p_lower_below_threshold(0.29<0.75) |
| 70587664 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.032400 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0040 €) | — | 0.97 | 0.294 (n=1773) | REJECTED | below_safety_margin(3152403532795<6480012837445), p_lower_below_threshold(0.29<0.75) |
| 70587662 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.032400 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0040 €) | — | 0.97 | 0.294 (n=1773) | REJECTED | below_safety_margin(3152403532795<6480012837445), p_lower_below_threshold(0.29<0.75) |
| 70587664 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 46.838958 USDC | 0.008197 USDC | 0.000000 USDC | 0.004149 USDC | 0.004048 USDC (0.0037 €) | — | 0.86 | 0.294 (n=1773) | REJECTED | below_safety_margin(4048<9367), p_lower_below_threshold(0.29<0.75) |
| 70587662 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 46.838958 USDC | 0.008197 USDC | 0.000000 USDC | 0.004149 USDC | 0.004048 USDC (0.0037 €) | — | 0.86 | 0.294 (n=1773) | REJECTED | below_safety_margin(4048<9367), p_lower_below_threshold(0.29<0.75) |
| 70587664 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000983 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0037 €) | — | 0.92 | 0.294 (n=1773) | REJECTED | below_safety_margin(9<19), p_lower_below_threshold(0.29<0.75) |
| 70587664 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.000920 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0037 €) | — | 0.98 | 0.294 (n=1773) | REJECTED | below_safety_margin(9<18), p_lower_below_threshold(0.29<0.75) |
| 70587662 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000983 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0037 €) | — | 0.92 | 0.294 (n=1773) | REJECTED | below_safety_margin(9<19), p_lower_below_threshold(0.29<0.75) |
| 70587662 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.000920 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0037 €) | — | 0.98 | 0.294 (n=1773) | REJECTED | below_safety_margin(9<18), p_lower_below_threshold(0.29<0.75) |
| 70642295 | USDC→[aerodrome]→LCAP→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 21.656298 USDC | 0.007407 USDC | 0.000000 USDC | 0.003942 USDC | 0.003465 USDC (0.0032 €) | — | 1.60 | 0.363 (n=176) | REJECTED | below_safety_margin(3465<4331), p_lower_below_threshold(0.36<0.75) |

## Fiabilité et décision
- Observations ghost : 9302 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
