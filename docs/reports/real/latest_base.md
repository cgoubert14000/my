# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-17T17:09:48+00:00 ; durée 215.69 min ; blocs 71620327 → 71685029 (17866 vus)

## Connexion
- Requêtes RPC : 150459 ; erreurs : 5 ; latence p50/p95 : 353.1/1,199.0 ms
- Rafraîchissements d'état : 17866 ; âge des données au dernier bloc : 7.19 s ; changements de frais LP observés (pools à frais dynamiques) : 10232
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 6485 ; cycles déclenchés par événement : 2245 ; avance médiane sur le rafraîchissement multicall : 234 ms
- Gaz : base fee 0.006643 gwei ; prix ETH (pool le plus profond) : 1,502.99 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 223 jetons, 11460 routes
- Par DEX : uniswap_v3 116, aerodrome 148, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3498 (énumérés 228, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1438.526518, 'cbBTC': 45471.041111, 'AERO': 0.3339}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,161,493 | 1,502.994147 | 71685049 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,744,048 | 0.032470 | 71685049 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,682,842 | 57.141517 | 71685049 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,979,426 | 0.032450 | 71685049 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,479,156 | 1,501.231129 | 71685049 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,401,672 | 0.000022 | 71685049 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,904,172 | 0.032458 | 71685049 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,557,377 | 1,500.973817 | 71685049 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,434,985 | 0.999448 | 71685049 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,349,601 | 2.896730 | 71685049 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,237,513 | 42,212.704589 | 71685049 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 456 | 1,823,405 | 1,501.240385 | 71685049 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,617,791 | 0.000022 | 71685049 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,390,054 | 1,183,910.343969 | 71685049 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2595 | 1,287,751 | 0.032462 | 71685049 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,284,762 | 57.080274 | 71685049 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,210,542 | 0.038348 | 71685049 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,073,021 | 84.396152 | 71685049 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,059,551 | 1,502.278088 | 71685049 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,059,235 | 0.000000 | 71685049 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,046,187 | 16.821504 | 71685049 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | CLANKER/WETH | 10000 | 1,002,651 | 0.006006 | 71685049 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 988,959 | 0.000022 | 71685049 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 902,695 | 450.491327 | 71685049 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 807,975 | 13,892.765364 | 71685049 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 779,618 | 32,176,501.879614 | 71685049 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4605 | 773,671 | 23.783680 | 71685049 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/AERO | 3000 | 764,962 | 4,349.114908 | 71685049 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 757,895 | 0.000000 | 71685049 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 686,978 | 0.000022 | 71685049 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 679,447 | 578,369.285081 | 71685049 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 656,146 | 0.111679 | 71685049 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 653,236 | 22,851,159.836128 | 71685049 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | CRV/cbBTC | 3000 | 634,873 | 0.000003 | 71685049 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 628,043 | 0.870053 | 71685049 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/MORPHO | 3000 | 622,956 | 1,017.719685 | 71685049 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 618,604 | 91.084813 | 71685049 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 608,691 | 0.034118 | 71685049 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 608,206 | 0.001662 | 71685049 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 605,991 | 0.010296 | 71685049 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 510,181 | 4,186,614.294861 | 71685049 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 508,480 | 0.799116 | 71685049 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | USDC/USDT | 100 | 497,674 | 1.000714 | 71685049 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | TIG/USDC | 10000 | 489,599 | 0.293844 | 71685049 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 479,754 | 0.027526 | 71685049 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 429,949 | 4,331.765804 | 71685049 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 421,547 | 1,501.195324 | 71685049 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4058 | 420,206 | 581,234.875198 | 71685049 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 8 | 371,308 | 1.000631 | 71685049 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| uniswap_v3 | WETH/UNI | 10000 | 370,524 | 361.666473 | 71685049 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | WETH/USDC | 3000 | 370,004 | 1,502.259713 | 71685049 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/cbZEC | 10000 | 345,573 | 2.225210 | 71685049 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 340,894 | 0.000007 | 71685049 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 315,185 | 0.041308 | 71685049 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71685049 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 291,202 | 6,078.691616 | 71685049 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 8526 | 290,297 | 57.192165 | 71685049 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/DEGEN | 3000 | 264,155 | 3,147,395.630230 | 71685049 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/USDC | 100 | 263,096 | 1,500.913904 | 71685049 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 261,316 | 0.032456 | 71685049 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 20110 ; routes examinées : 230460600 ; candidats optimisés : 141614 ; net attendu > 0 : 47 ; dernier cycle 1446.0 ms
- Rejets (moteur) : {'spread_below_threshold': 223792842, 'liquidity_below_min': 3415887, 'pool_quarantined': 326592, 'negative_expected_net': 141567, 'borrow_bound_too_small': 22288, 'unquotable': 13582, 'cycle_budget_exhausted': 7519}
- Enregistrements de la session : 19419 ; net attendu > 0 : 37 ; simulés (eth_call de la vraie tx) : 8 (ok 1, échec 7) ; étiquettes ghost N+1 : 0/6 positives
- Décisions : {'REJECTED': 19419} ; motifs de rejet : {'below_safety_margin': 12, 'negative_expected_net': 19382, 'p_lower_below_threshold': 37, 'price_impact': 5, 'sim_below_estimate': 1, 'simulated_net_nonpositive': 1, 'simulation_failed': 7}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 71644459 | USDC→[aerodrome_slipstream]→TIG→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 30.480693 USDC | 0.018882 USDC | 0.000000 USDC | 0.006347 USDC | 0.012535 USDC (0.0115 €) | — | 4.11 | 0.359 (n=682) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 71644459 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→TIG→[uniswap_v3]→WETH | 0.020860 WETH | 0.000013 WETH | 0.000000 WETH | 0.000004 WETH | 0.000009 WETH (0.0115 €) | — | 4.08 | 0.359 (n=682) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.36<0.75) |
| 71644459 | USDC→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 19.741163 USDC | 0.016754 USDC | 0.000000 USDC | 0.006347 USDC | 0.010407 USDC (0.0096 €) | — | 5.27 | 0.359 (n=682) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 71644459 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→WETH | 0.013404 WETH | 0.000011 WETH | 0.000000 WETH | 0.000004 WETH | 0.000007 WETH (0.0095 €) | — | 5.28 | 0.359 (n=682) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.36<0.75) |
| 71644459 | USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 15.627586 USDC | 0.015826 USDC | 0.000000 USDC | 0.006057 USDC | 0.009769 USDC (0.0090 €) | — | 6.25 | 0.333 (n=262) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 71644459 | WETH→[uniswap_v3]→USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH | 0.010754 WETH | 0.000011 WETH | 0.000000 WETH | 0.000004 WETH | 0.000007 WETH (0.0090 €) | -0.000003 WETH | 6.17 | 0.333 (n=262) | REJECTED | sim_below_estimate(1456186686698<10767793576599), simulated_net_nonpositive, p_lower_below_threshold(0.33<0.75) |
| 71644459 | USDC→[aerodrome]→LCAP→[aerodrome]→WETH→[uniswap_v3]→USDC | 19.575528 USDC | 0.013222 USDC | 0.000000 USDC | 0.005767 USDC | 0.007455 USDC (0.0069 €) | — | 3.81 | 0.191 (n=359) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 71644459 | WETH→[uniswap_v3]→USDC→[aerodrome]→LCAP→[aerodrome]→WETH | 0.013442 WETH | 0.000009 WETH | 0.000000 WETH | 0.000004 WETH | 0.000005 WETH (0.0068 €) | — | 3.77 | 0.191 (n=359) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 71644459 | USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH→[sushiswap_v3]→USDC | 13.486568 USDC | 0.012038 USDC | 0.000000 USDC | 0.006057 USDC | 0.005981 USDC (0.0055 €) | — | 4.43 | 0.333 (n=262) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 71644459 | WETH→[sushiswap_v3]→USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH | 0.009240 WETH | 0.000008 WETH | 0.000000 WETH | 0.000004 WETH | 0.000004 WETH (0.0055 €) | — | 4.40 | 0.333 (n=262) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 71644459 | USDC→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→WETH→[sushiswap_v3]→USDC | 16.240302 USDC | 0.011952 USDC | 0.000000 USDC | 0.006347 USDC | 0.005605 USDC (0.0052 €) | — | 3.45 | 0.359 (n=682) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 71644459 | WETH→[sushiswap_v3]→USDC→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→WETH | 0.011124 WETH | 0.000008 WETH | 0.000000 WETH | 0.000004 WETH | 0.000004 WETH (0.0051 €) | — | 3.42 | 0.359 (n=682) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 71644459 | USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 16.883491 USDC | 0.010969 USDC | 0.000000 USDC | 0.006347 USDC | 0.004622 USDC (0.0043 €) | — | 2.74 | 0.374 (n=691) | REJECTED | p_lower_below_threshold(0.37<0.75) |
| 71644459 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH | 0.011599 WETH | 0.000007 WETH | 0.000000 WETH | 0.000004 WETH | 0.000003 WETH (0.0042 €) | — | 2.70 | 0.374 (n=691) | REJECTED | p_lower_below_threshold(0.37<0.75) |
| 71644459 | USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 12.491914 USDC | 0.010279 USDC | 0.000000 USDC | 0.006057 USDC | 0.004222 USDC (0.0039 €) | — | 3.38 | 0.333 (n=262) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 71644459 | WETH→[uniswap_v3]→USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH | 0.008578 WETH | 0.000007 WETH | 0.000000 WETH | 0.000004 WETH | 0.000003 WETH (0.0039 €) | — | 3.34 | 0.333 (n=262) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 71644459 | USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 12.340653 USDC | 0.009728 USDC | 0.000000 USDC | 0.006057 USDC | 0.003671 USDC (0.0034 €) | — | 2.97 | 0.259 (n=105) | REJECTED | p_lower_below_threshold(0.26<0.75) |
| 71644459 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH | 0.008458 WETH | 0.000007 WETH | 0.000000 WETH | 0.000004 WETH | 0.000002 WETH (0.0034 €) | — | 2.95 | 0.259 (n=105) | REJECTED | p_lower_below_threshold(0.26<0.75) |
| 71644459 | USDC→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 14.883776 USDC | 0.009885 USDC | 0.000000 USDC | 0.006347 USDC | 0.003538 USDC (0.0033 €) | — | 2.38 | 0.374 (n=691) | REJECTED | p_lower_below_threshold(0.37<0.75) |
| 71644459 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→WETH | 0.010207 WETH | 0.000007 WETH | 0.000000 WETH | 0.000004 WETH | 0.000002 WETH (0.0032 €) | — | 2.35 | 0.374 (n=691) | REJECTED | p_lower_below_threshold(0.37<0.75) |
| 71644459 | USDC→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 14.588761 USDC | 0.009262 USDC | 0.000000 USDC | 0.006347 USDC | 0.002915 USDC (0.0027 €) | — | 2.00 | 0.294 (n=1777) | REJECTED | below_safety_margin(2915<2917), p_lower_below_threshold(0.29<0.75) |
| 71644459 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→WETH | 0.009976 WETH | 0.000006 WETH | 0.000000 WETH | 0.000004 WETH | 0.000002 WETH (0.0027 €) | — | 1.98 | 0.294 (n=1777) | REJECTED | below_safety_margin(1977729342847<1995219187590), p_lower_below_threshold(0.29<0.75) |
| 71644459 | USDC→[aerodrome_slipstream]→TIG→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 20.139585 USDC | 0.008641 USDC | 0.000000 USDC | 0.006347 USDC | 0.002294 USDC (0.0021 €) | — | 1.14 | 0.374 (n=691) | REJECTED | below_safety_margin(2294<4027), p_lower_below_threshold(0.37<0.75) |
| 71644459 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→TIG→[uniswap_v3]→WETH | 0.013763 WETH | 0.000006 WETH | 0.000000 WETH | 0.000004 WETH | 0.000002 WETH (0.0021 €) | — | 1.13 | 0.374 (n=691) | REJECTED | below_safety_margin(1555023328955<2752629232898), p_lower_below_threshold(0.37<0.75) |
| 71644459 | USDC→[aerodrome_slipstream]→TIG→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 19.741435 USDC | 0.007898 USDC | 0.000000 USDC | 0.006347 USDC | 0.001551 USDC (0.0014 €) | — | 0.79 | 0.294 (n=1777) | REJECTED | below_safety_margin(1551<3948), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9337 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
