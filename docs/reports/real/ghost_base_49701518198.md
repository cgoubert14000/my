# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-16T04:30:47+00:00 ; durée 112.86 min ; blocs 70991483 → 71025348 (12527 vus)

## Connexion
- Requêtes RPC : 108038 ; erreurs : 114 ; latence p50/p95 : 89.9/694.4 ms
- Rafraîchissements d'état : 12522 ; âge des données au dernier bloc : 2.27 s ; changements de frais LP observés (pools à frais dynamiques) : 3977
- Flux d'événements (WebSocket Swap/Sync) : non connecté ; événements appliqués : 7575 ; cycles déclenchés par événement : 1963 ; avance médiane sur le rafraîchissement multicall : 113 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,406.06 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 373 pools, 222 jetons, 10774 routes
- Par DEX : uniswap_v3 111, aerodrome 147, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 125 (rejetés 2) → 530 jetons ; pools candidats 3486 (énumérés 227, par paires 0), mesurés 375, sous le plancher de 10000.0 $ : 2 → gardés 373 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1387.171157, 'cbBTC': 44653.250526, 'AERO': 0.319421}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,427,094 | 1,406.064499 | 71025348 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,113,268 | 0.031231 | 71025348 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,212,299 | 57.872231 | 71025348 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,909,559 | 0.031213 | 71025348 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 3,983,492 | 1,405.710874 | 71025348 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,830,042 | 0.000022 | 71025348 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,810,107 | 0.031244 | 71025348 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,368,129 | 1,405.859265 | 71025348 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,356,500 | 1.000014 | 71025348 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,297,327 | 3.094193 | 71025348 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,136,459 | 40,521.096971 | 71025348 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 154 | 1,719,764 | 1,405.640605 | 71025348 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,562,198 | 0.000022 | 71025348 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,362,090 | 0.867029 | 71025348 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,306,643 | 1,172,638.383900 | 71025348 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,234,734 | 0.031228 | 71025348 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,161,905 | 0.041232 | 71025348 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,132,389 | 57.947361 | 71025348 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,061,706 | 16.171511 | 71025348 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,043,659 | 89.211850 | 71025348 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,024,427 | 1,405.740583 | 71025348 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 988,777 | 0.000000 | 71025348 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 959,622 | 0.006169 | 71025348 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 532 | 957,557 | 0.000022 | 71025348 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 844,582 | 449.089989 | 71025348 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 782,815 | 4,343.568979 | 71025348 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 774,241 | 14,373.065683 | 71025348 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 722,892 | 32,970,132.296115 | 71025348 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 712,966 | 26.515635 | 71025348 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | DRB/WETH | 10000 | 698,743 | 0.000000 | 71025348 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 667,164 | 0.000022 | 71025348 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 647,102 | 548,813.081855 | 71025348 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 637,449 | 0.105640 | 71025348 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | XDP/USDC | 100 | 617,628 | 0.010706 | 71025348 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 615,682 | 22,551,855.585363 | 71025348 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 602,372 | 96.060081 | 71025348 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 601,465 | 0.033495 | 71025348 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 586,363 | 0.001633 | 71025348 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 558,178 | 1,036.802523 | 71025348 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 489,723 | 0.294136 | 71025348 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 482,350 | 4,097,783.069993 | 71025348 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 479,703 | 0.000003 | 71025348 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 475,585 | 0.799459 | 71025348 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | FLOCK/USDC | 3000 | 458,552 | 0.025796 | 71025348 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 405,284 | 1,405.828661 | 71025348 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 403,654 | 549,582.802349 | 71025348 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/AERO | 10000 | 402,509 | 4,315.325998 | 71025348 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome | WETH/USDC | 3000 | 358,051 | 1,409.502200 | 71025348 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 349,408 | 361.397948 | 71025348 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 323,845 | 0.000007 | 71025348 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 319,643 | 2.233844 | 71025348 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 316,659 | 0.041695 | 71025348 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,543 | 1.365429 | 71025348 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 284,137 | 1.002019 | 71025348 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 279,575 | 5,771.642068 | 71025348 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 8445 | 267,635 | 57.962544 | 71025348 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/DEGEN | 3000 | 266,527 | 3,081,664.550464 | 71025348 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 258,286 | 30.903707 | 71025348 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| uniswap_v3 | WETH/USDC | 100 | 252,575 | 1,405.767170 | 71025348 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | DOLA/USDC (stable) | 3000 | 250,919 | 0.691869 | 71025348 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 14484 ; routes examinées : 156050616 ; candidats optimisés : 92837 ; net attendu > 0 : 66 ; dernier cycle 1254.1 ms
- Rejets (moteur) : {'spread_below_threshold': 152259639, 'liquidity_below_min': 1800582, 'unquotable': 303750, 'negative_expected_net': 92771, 'borrow_bound_too_small': 14714, 'cycle_budget_exhausted': 5014}
- Enregistrements de la session : 15043 ; net attendu > 0 : 66 ; simulés (eth_call de la vraie tx) : 5 (ok 2, échec 3) ; étiquettes ghost N+1 : 4/5 positives
- Décisions : {'REJECTED': 15043} ; motifs de rejet : {'below_safety_margin': 58, 'negative_expected_net': 14977, 'p_lower_below_threshold': 59, 'reliability_not_demonstrated': 7, 'sim_below_estimate': 2, 'simulated_net_nonpositive': 1, 'simulation_failed': 3}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 70993861 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 243.867285 USDC | 0.055714 USDC | 0.000000 USDC | 0.003216 USDC | 0.052498 USDC (0.0483 €) | — | 2.15 | 0.125 (n=410) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.13<0.75) |
| 70993861 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.174844 WETH | 0.000040 WETH | 0.000000 WETH | 0.000002 WETH | 0.000038 WETH (0.0482 €) | — | 2.15 | 0.125 (n=410) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.13<0.75) |
| 70993861 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.066898 WETH | 0.000014 WETH | 0.000000 WETH | 0.000003 WETH | 0.000011 WETH (0.0138 €) | — | 1.61 | 0.294 (n=1776) | REJECTED | below_safety_margin(10784151377235<13379618120257), p_lower_below_threshold(0.29<0.75) |
| 70993861 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001725 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0136 €) | — | 1.91 | 0.294 (n=1776) | REJECTED | below_safety_margin(33<34), p_lower_below_threshold(0.29<0.75) |
| 70993861 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 78.504257 USDC | 0.019011 USDC | 0.000000 USDC | 0.004304 USDC | 0.014707 USDC (0.0135 €) | — | 1.87 | 0.294 (n=1776) | REJECTED | below_safety_margin(14707<15700), p_lower_below_threshold(0.29<0.75) |
| 71016932 | USDC→[uniswap_v2]→WETH→[pancakeswap_v3]→USDC | 88.052170 USDC | 0.016724 USDC | 0.000000 USDC | 0.002735 USDC | 0.013989 USDC (0.0129 €) | — | 1.59 | 0.156 (n=2) | REJECTED | below_safety_margin(13989<17610), reliability_not_demonstrated |
| 71016932 | WETH→[pancakeswap_v3]→USDC→[uniswap_v2]→WETH | 0.062957 WETH | 0.000012 WETH | 0.000000 WETH | 0.000002 WETH | 0.000010 WETH (0.0128 €) | — | 1.58 | 0.156 (n=2) | REJECTED | below_safety_margin(9921178091203<12591497209592), reliability_not_demonstrated |
| 70993861 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002336 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0103 €) | — | 1.07 | 0.294 (n=1776) | REJECTED | below_safety_margin(25<46), p_lower_below_threshold(0.29<0.75) |
| 70993861 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.076592 WETH | 0.000011 WETH | 0.000000 WETH | 0.000003 WETH | 0.000008 WETH (0.0102 €) | — | 1.04 | 0.294 (n=1776) | REJECTED | below_safety_margin(7974444050813<15318353355075), p_lower_below_threshold(0.29<0.75) |
| 70993861 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 120.823937 USDC | 0.015113 USDC | 0.000000 USDC | 0.004304 USDC | 0.010809 USDC (0.0099 €) | — | 0.89 | 0.294 (n=1776) | REJECTED | below_safety_margin(10809<24164), p_lower_below_threshold(0.29<0.75) |
| 71016932 | USDC→[aerodrome]→AERO→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 37.010129 USDC | 0.012013 USDC | 0.000000 USDC | 0.004052 USDC | 0.007961 USDC (0.0073 €) | — | 2.15 | 0.363 (n=176) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 71016932 | WETH→[uniswap_v3]→USDC→[aerodrome]→AERO→[pancakeswap_v3]→WETH | 0.026338 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0073 €) | — | 2.14 | 0.363 (n=176) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.36<0.75) |
| 71016932 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 9.285332 USDC | 0.010432 USDC | 0.000000 USDC | 0.004247 USDC | 0.006185 USDC (0.0057 €) | — | 6.66 | 0.243 (n=1401) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 71016932 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.006621 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0057 €) | -0.000001 WETH | 6.62 | 0.243 (n=1401) | REJECTED | sim_below_estimate(2223954613213<7402169185734), simulated_net_nonpositive, p_lower_below_threshold(0.24<0.75) |
| 71016932 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 8.874290 USDC | 0.009538 USDC | 0.000000 USDC | 0.004247 USDC | 0.005291 USDC (0.0049 €) | — | 5.96 | 0.358 (n=681) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 71016932 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.006334 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0048 €) | 0.000000 WETH | 5.92 | 0.358 (n=681) | REJECTED | sim_below_estimate(3414351606234<6768841512554), p_lower_below_threshold(0.36<0.75) |
| 71016932 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 45.421013 USDC | 0.008946 USDC | 0.000000 USDC | 0.004247 USDC | 0.004699 USDC (0.0043 €) | — | 1.03 | 0.294 (n=1776) | REJECTED | below_safety_margin(4699<9084), p_lower_below_threshold(0.29<0.75) |
| 71016932 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.032540 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0043 €) | — | 1.02 | 0.294 (n=1776) | REJECTED | below_safety_margin(3326505968575<6507929648971), p_lower_below_threshold(0.29<0.75) |
| 71016932 | USDC→[uniswap_v2]→WETH→[uniswap_v3]→USDC | 51.034004 USDC | 0.007355 USDC | 0.000000 USDC | 0.002735 USDC | 0.004620 USDC (0.0043 €) | — | 0.91 | 0.001 (n=8) | REJECTED | below_safety_margin(4620<10206), reliability_not_demonstrated |
| 71016932 | WETH→[uniswap_v3]→USDC→[uniswap_v2]→WETH | 0.036596 WETH | 0.000005 WETH | 0.000000 WETH | 0.000002 WETH | 0.000003 WETH (0.0042 €) | — | 0.89 | 0.001 (n=8) | REJECTED | below_safety_margin(3273985426098<7319126000363), reliability_not_demonstrated |
| 71016932 | USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 44.698437 USDC | 0.008621 USDC | 0.000000 USDC | 0.004247 USDC | 0.004374 USDC (0.0040 €) | — | 0.98 | 0.294 (n=1776) | REJECTED | below_safety_margin(4374<8939), p_lower_below_threshold(0.29<0.75) |
| 71016932 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH | 0.031857 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0040 €) | — | 0.97 | 0.294 (n=1776) | REJECTED | below_safety_margin(3095388087251<6371348719959), p_lower_below_threshold(0.29<0.75) |
| 71016932 | USDC→[aerodrome_slipstream]→EURC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 76.132086 USDC | 0.007042 USDC | 0.000000 USDC | 0.004247 USDC | 0.002795 USDC (0.0026 €) | — | 0.37 | 0.294 (n=1776) | REJECTED | below_safety_margin(2795<15226), p_lower_below_threshold(0.29<0.75) |
| 71016932 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→EURC→[uniswap_v3]→cbBTC | 0.001787 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0025 €) | — | 0.34 | 0.294 (n=1776) | REJECTED | below_safety_margin(6<35), p_lower_below_threshold(0.29<0.75) |
| 70993861 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.022381 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0019 €) | — | 0.67 | 0.294 (n=1776) | REJECTED | below_safety_margin(1504917098275<4476237948527), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9311 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
