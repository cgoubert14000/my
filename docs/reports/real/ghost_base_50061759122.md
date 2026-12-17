# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-17T18:29:01+00:00 ; durée 294.91 min ; blocs 71620327 → 71708795 (24139 vus)

## Connexion
- Requêtes RPC : 203411 ; erreurs : 5 ; latence p50/p95 : 230.1/1,302.6 ms
- Rafraîchissements d'état : 24139 ; âge des données au dernier bloc : 7.46 s ; changements de frais LP observés (pools à frais dynamiques) : 13036
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 6485 ; cycles déclenchés par événement : 2245 ; avance médiane sur le rafraîchissement multicall : 234 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,486.54 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 223 jetons, 11460 routes
- Par DEX : uniswap_v3 116, aerodrome 148, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3498 (énumérés 228, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1438.526518, 'cbBTC': 45471.041111, 'AERO': 0.3339}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,169,878 | 1,486.535377 | 71708815 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,692,356 | 0.032162 | 71708815 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,598,789 | 57.330647 | 71708815 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,952,028 | 0.032181 | 71708815 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,444,030 | 1,486.206980 | 71708815 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,259,109 | 0.000022 | 71708815 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,885,032 | 0.032160 | 71708815 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,577,038 | 1,486.226083 | 71708815 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,431,208 | 0.999722 | 71708815 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,340,828 | 2.918453 | 71708815 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,214,436 | 42,225.817822 | 71708815 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,807,775 | 1,486.414044 | 71708815 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,622,246 | 0.000022 | 71708815 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,374,527 | 1,184,435.107863 | 71708815 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,282,276 | 0.032166 | 71708815 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,269,977 | 57.417987 | 71708815 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,200,359 | 0.038343 | 71708815 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,121,339 | 0.869235 | 71708815 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | USDC/SEND | 3000 | 1,073,021 | 84.396152 | 71708815 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,053,713 | 1,486.992601 | 71708815 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,047,593 | 0.000000 | 71708815 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,041,359 | 17.040585 | 71708815 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | CLANKER/WETH | 10000 | 991,194 | 0.006002 | 71708815 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 987,748 | 0.000022 | 71708815 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 893,649 | 448.670300 | 71708815 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 805,130 | 13,945.486074 | 71708815 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 777,310 | 31,553,668.786836 | 71708815 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 773,440 | 23.794086 | 71708815 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/AERO | 3000 | 758,547 | 4,350.258718 | 71708815 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 746,898 | 0.000000 | 71708815 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 686,153 | 0.000022 | 71708815 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 672,010 | 578,361.324323 | 71708815 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 662,418 | 0.113816 | 71708815 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 646,615 | 22,820,561.285229 | 71708815 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | CRV/cbBTC | 3000 | 631,713 | 0.000003 | 71708815 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | USDC/NOCK | 3000 | 629,027 | 88.098649 | 71708815 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/MORPHO | 3000 | 616,540 | 1,016.285749 | 71708815 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 609,385 | 0.034179 | 71708815 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 606,244 | 0.010304 | 71708815 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 606,024 | 0.001655 | 71708815 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 504,513 | 4,187,968.241610 | 71708815 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 502,915 | 0.799104 | 71708815 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | USDC/USDT | 100 | 497,532 | 1.000731 | 71708815 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | TIG/USDC | 10000 | 493,121 | 0.298028 | 71708815 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 477,713 | 0.027353 | 71708815 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 425,981 | 4,331.765804 | 71708815 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 417,495 | 1,486.335725 | 71708815 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4067 | 415,552 | 575,510.087068 | 71708815 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 11 | 371,297 | 1.000728 | 71708815 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 367,972 | 1,488.704698 | 71708815 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 367,364 | 360.136534 | 71708815 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 344,325 | 2.209886 | 71708815 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 339,454 | 0.000007 | 71708815 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 315,678 | 0.041437 | 71708815 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71708815 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 288,014 | 6,078.691616 | 71708815 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 8424 | 286,996 | 57.323933 | 71708815 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/DEGEN | 3000 | 261,367 | 3,145,170.446158 | 71708815 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 260,736 | 0.032172 | 71708815 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/TALNT | 3000 | 258,677 | 30.810373 | 71708815 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 26383 ; routes examinées : 302349180 ; candidats optimisés : 173442 ; net attendu > 0 : 47 ; dernier cycle 1248.0 ms
- Rejets (moteur) : {'spread_below_threshold': 293251527, 'liquidity_below_min': 4918878, 'pool_quarantined': 326592, 'negative_expected_net': 173395, 'borrow_bound_too_small': 28566, 'unquotable': 13692, 'cycle_budget_exhausted': 13081}
- Enregistrements de la session : 20393 ; net attendu > 0 : 37 ; simulés (eth_call de la vraie tx) : 8 (ok 1, échec 7) ; étiquettes ghost N+1 : 0/6 positives
- Décisions : {'REJECTED': 20393} ; motifs de rejet : {'below_safety_margin': 12, 'negative_expected_net': 20356, 'p_lower_below_threshold': 37, 'price_impact': 5, 'sim_below_estimate': 1, 'simulated_net_nonpositive': 1, 'simulation_failed': 7}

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
