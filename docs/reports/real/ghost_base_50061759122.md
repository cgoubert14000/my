# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-17T15:05:06+00:00 ; durée 91.0 min ; blocs 71620327 → 71647631 (7346 vus)

## Connexion
- Requêtes RPC : 62880 ; erreurs : 0 ; latence p50/p95 : 261.3/1,248.7 ms
- Rafraîchissements d'état : 7346 ; âge des données au dernier bloc : 5.72 s ; changements de frais LP observés (pools à frais dynamiques) : 4514
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 6485 ; cycles déclenchés par événement : 2245 ; avance médiane sur le rafraîchissement multicall : 234 ms
- Gaz : base fee 0.013873 gwei ; prix ETH (pool le plus profond) : 1,485.56 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 223 jetons, 11460 routes
- Par DEX : uniswap_v3 116, aerodrome 148, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3498 (énumérés 228, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1438.526518, 'cbBTC': 45471.041111, 'AERO': 0.3339}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 70,263,433 | 1,485.563952 | 71647647 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,144,505 | 0.032267 | 71647647 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,657,760 | 56.245945 | 71647647 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,076,956 | 0.032219 | 71647647 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,398,605 | 1,482.308591 | 71647647 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,386,393 | 0.000022 | 71647647 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,884,402 | 0.032274 | 71647647 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,532,197 | 1,481.852048 | 71647647 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,421,863 | 0.999556 | 71647647 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,332,118 | 2.940323 | 71647647 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,212,299 | 42,184.679119 | 71647647 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 185 | 1,801,782 | 1,481.795736 | 71647647 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,603,681 | 0.000022 | 71647647 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,374,300 | 1,183,278.508493 | 71647647 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,704 | 0.870053 | 71647647 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,278,504 | 0.032223 | 71647647 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,272,864 | 56.172701 | 71647647 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,224,734 | 0.037952 | 71647647 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,073,386 | 84.338769 | 71647647 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,053,316 | 1,485.568561 | 71647647 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,050,975 | 16.616314 | 71647647 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,046,301 | 0.000000 | 71647647 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 1,000,530 | 0.006073 | 71647647 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 592 | 984,375 | 0.000022 | 71647647 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 891,258 | 452.620725 | 71647647 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 800,180 | 14,014.319505 | 71647647 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 769,815 | 32,268,258.546096 | 71647647 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4510 | 767,595 | 24.057930 | 71647647 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/AERO | 3000 | 754,258 | 4,358.685390 | 71647647 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 740,084 | 0.000000 | 71647647 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 683,495 | 0.000022 | 71647647 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 673,919 | 572,411.384990 | 71647647 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 660,831 | 0.113340 | 71647647 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 648,792 | 22,663,127.983573 | 71647647 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 622,759 | 89.873413 | 71647647 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/MORPHO | 3000 | 618,063 | 1,004.015521 | 71647647 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 604,764 | 0.033777 | 71647647 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 602,890 | 0.010196 | 71647647 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 602,798 | 0.001650 | 71647647 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 578,780 | 0.000003 | 71647647 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 504,491 | 4,182,840.520488 | 71647647 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 502,583 | 0.799116 | 71647647 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | USDC/USDT | 100 | 497,665 | 1.000583 | 71647647 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | TIG/USDC | 10000 | 484,612 | 0.287964 | 71647647 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 476,387 | 0.027244 | 71647647 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 424,271 | 4,331.765804 | 71647647 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4100 | 417,518 | 575,839.434898 | 71647647 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 417,255 | 1,481.863110 | 71647647 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | USDC/USDT | 8 | 371,330 | 1.000592 | 71647647 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| uniswap_v3 | WETH/UNI | 10000 | 369,871 | 362.256282 | 71647647 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | WETH/USDC | 3000 | 367,852 | 1,485.601691 | 71647647 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/cbZEC | 10000 | 345,964 | 2.190741 | 71647647 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 337,517 | 0.000007 | 71647647 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 322,252 | 0.043181 | 71647647 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71647647 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | WETH/VVV | 8448 | 288,015 | 56.258841 | 71647647 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | WETH/SPX | 10000 | 286,625 | 6,129.726802 | 71647647 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 262,767 | 3,107,662.155956 | 71647647 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 259,655 | 0.032267 | 71647647 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/TALNT | 3000 | 258,561 | 30.838094 | 71647647 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 9590 ; routes examinées : 109901400 ; candidats optimisés : 65398 ; net attendu > 0 : 47 ; dernier cycle 222.1 ms
- Rejets (moteur) : {'spread_below_threshold': 106619740, 'liquidity_below_min': 1522819, 'pool_quarantined': 326592, 'negative_expected_net': 65351, 'borrow_bound_too_small': 10334, 'unquotable': 3054, 'cycle_budget_exhausted': 2804}
- Enregistrements de la session : 10812 ; net attendu > 0 : 37 ; simulés (eth_call de la vraie tx) : 8 (ok 1, échec 7) ; étiquettes ghost N+1 : 0/6 positives
- Décisions : {'REJECTED': 10812} ; motifs de rejet : {'below_safety_margin': 12, 'negative_expected_net': 10775, 'p_lower_below_threshold': 37, 'price_impact': 5, 'sim_below_estimate': 1, 'simulated_net_nonpositive': 1, 'simulation_failed': 7}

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
