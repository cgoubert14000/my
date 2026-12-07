# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-07T01:43:30+00:00 ; durée 238.41 min ; blocs 67015635 → 67087138 (25681 vus)

## Connexion
- Requêtes RPC : 226554 ; erreurs : 75 ; latence p50/p95 : 75.1/789.7 ms
- Rafraîchissements d'état : 25681 ; âge des données au dernier bloc : 6.76 s ; changements de frais LP observés (pools à frais dynamiques) : 10446
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 32271 ; cycles déclenchés par événement : 7006 ; avance médiane sur le rafraîchissement multicall : 131 ms
- Gaz : base fee 0.005037 gwei ; prix ETH (pool le plus profond) : 1,433.81 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 230 jetons, 11496 routes
- Par DEX : uniswap_v3 111, aerodrome 155, aerodrome_slipstream 81, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3538 (énumérés 236, par paires 0), mesurés 386, sous le plancher de 10000.0 $ : 3 → gardés 383 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1445.143306, 'cbBTC': 46571.041568, 'AERO': 0.329364}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,061,092 | 1,433.814823 | 67087149 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 18,543,571 | 0.031009 | 67087149 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,645,442 | 0.030973 | 67087149 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,203,776 | 61.624470 | 67087149 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 4,177,920 | 1,431.070375 | 67087149 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,766,675 | 0.000022 | 67087149 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,897,915 | 0.031018 | 67087149 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,436,440 | 0.997349 | 67087149 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,395,118 | 3.052957 | 67087149 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,387,173 | 1,431.376814 | 67087149 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | WETH/KTA | 3000 | 2,150,536 | 41,588.514401 | 67087149 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 239 | 1,823,264 | 1,431.432117 | 67087149 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,354,044 | 0.000022 | 67087149 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,332,024 | 1,173,359.809818 | 67087149 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,315,703 | 0.030988 | 67087149 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,102,586 | 14.652027 | 67087149 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,097,304 | 0.000000 | 67087149 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,066,910 | 61.194336 | 67087149 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,035,693 | 90.589425 | 67087149 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/VVV | 3000 | 1,033,657 | 0.043073 | 67087149 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,033,039 | 1,432.673300 | 67087149 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 544 | 1,004,942 | 0.000022 | 67087149 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 921,252 | 0.005685 | 67087149 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 867,735 | 430.337310 | 67087149 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 804,139 | 13,871.610053 | 67087149 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 790,435 | 4,374.026900 | 67087149 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 761,511 | 30,186,108.918244 | 67087149 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 699,919 | 87.469904 | 67087149 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 689,229 | 0.000022 | 67087149 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 683,739 | 496,202.781645 | 67087149 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 680,886 | 0.000000 | 67087149 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | XDP/USDC | 100 | 663,437 | 0.012415 | 67087149 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 649,683 | 22,065,156.394552 | 67087149 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 619,069 | 0.001726 | 67087149 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 596,281 | 0.033076 | 67087149 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 587,233 | 0.091120 | 67087149 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4530 | 524,936 | 37.432059 | 67087149 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | TIG/USDC | 10000 | 500,539 | 0.308549 | 67087149 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 488,399 | 4,137,773.047026 | 67087149 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 485,207 | 0.802267 | 67087149 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| aerodrome | WETH/USDC | 3000 | 469,662 | 1,433.466438 | 67087149 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 432,856 | 493,646.769912 | 67087149 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/AERO | 10000 | 427,810 | 4,377.546917 | 67087149 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 427,271 | 1,431.069875 | 67087149 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | FLOCK/USDC | 3000 | 416,429 | 0.022487 | 67087149 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 392,799 | 1,189.061058 | 67087149 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | WETH/UNI | 10000 | 368,213 | 357.673329 | 67087149 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 352,681 | 1.764867 | 67087149 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 339,312 | 1.346904 | 67087149 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 328,559 | 0.000007 | 67087149 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 309,621 | 0.039862 | 67087149 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 299,005 | 5,624.659174 | 67087149 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/USDT | 100 | 292,636 | 1.002540 | 67087149 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/DEGEN | 3000 | 292,261 | 2,577,966.393679 | 67087149 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 286,269 | 142.345715 | 67087149 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome_slipstream | WETH/VVV | 2709 | 279,218 | 61.643481 | 67087149 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,020 | 31.453282 | 67087149 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,739 | 0.700445 | 67087149 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,673 | 0.002818 | 67087149 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| uniswap_v3 | WETH/ADS | 3000 | 231,687 | 5,273.610314 | 67087149 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |

## Recherche d'opportunités
- Cycles : 32686 ; routes examinées : 375758256 ; candidats optimisés : 412730 ; net attendu > 0 : 171 ; dernier cycle 1411.3 ms
- Rejets (moteur) : {'spread_below_threshold': 363401942, 'liquidity_below_min': 7366736, 'negative_expected_net': 412559, 'cycle_budget_exhausted': 69715, 'borrow_bound_too_small': 59124}
- Enregistrements de la session : 116840 ; net attendu > 0 : 171 ; simulés (eth_call de la vraie tx) : 2 (ok 0, échec 2) ; étiquettes ghost N+1 : 0/2 positives
- Décisions : {'REJECTED': 116840} ; motifs de rejet : {'below_safety_margin': 169, 'negative_expected_net': 116669, 'p_lower_below_threshold': 168, 'reliability_not_demonstrated': 3, 'simulation_failed': 2, 'stale_data': 12}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67030998 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.033938 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0075 €) | — | 1.67 | 0.290 (n=1746) | REJECTED | below_safety_margin(5670026976237<6787632483923), p_lower_below_threshold(0.29<0.75) |
| 67030994 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.033938 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0075 €) | — | 1.67 | 0.290 (n=1746) | REJECTED | below_safety_margin(5669089920587<6787632483923), p_lower_below_threshold(0.29<0.75) |
| 67030995 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.033938 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0075 €) | — | 1.67 | 0.290 (n=1746) | REJECTED | below_safety_margin(5669089920587<6787632483923), p_lower_below_threshold(0.29<0.75) |
| 67030996 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.033938 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0075 €) | — | 1.67 | 0.290 (n=1746) | REJECTED | below_safety_margin(5669089920587<6787632483923), p_lower_below_threshold(0.29<0.75) |
| 67030997 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.033938 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0075 €) | — | 1.67 | 0.290 (n=1746) | REJECTED | below_safety_margin(5669089920587<6787632483923), p_lower_below_threshold(0.29<0.75) |
| 67030993 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.033938 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0075 €) | — | 1.67 | 0.290 (n=1746) | REJECTED | below_safety_margin(5666278753637<6787632483923), p_lower_below_threshold(0.29<0.75) |
| 67030998 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 47.443560 USDC | 0.012586 USDC | 0.000000 USDC | 0.004609 USDC | 0.007977 USDC (0.0073 €) | — | 1.68 | 0.290 (n=1746) | REJECTED | below_safety_margin(7977<9488), p_lower_below_threshold(0.29<0.75) |
| 67030994 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 47.443560 USDC | 0.012586 USDC | 0.000000 USDC | 0.004611 USDC | 0.007975 USDC (0.0073 €) | — | 1.68 | 0.290 (n=1746) | REJECTED | below_safety_margin(7975<9488), p_lower_below_threshold(0.29<0.75) |
| 67030995 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 47.443560 USDC | 0.012586 USDC | 0.000000 USDC | 0.004611 USDC | 0.007975 USDC (0.0073 €) | — | 1.68 | 0.290 (n=1746) | REJECTED | below_safety_margin(7975<9488), p_lower_below_threshold(0.29<0.75) |
| 67030996 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 47.443560 USDC | 0.012586 USDC | 0.000000 USDC | 0.004611 USDC | 0.007975 USDC (0.0073 €) | — | 1.68 | 0.290 (n=1746) | REJECTED | below_safety_margin(7975<9488), p_lower_below_threshold(0.29<0.75) |
| 67030997 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 47.443560 USDC | 0.012586 USDC | 0.000000 USDC | 0.004611 USDC | 0.007975 USDC (0.0073 €) | — | 1.68 | 0.290 (n=1746) | REJECTED | below_safety_margin(7975<9488), p_lower_below_threshold(0.29<0.75) |
| 67030993 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 47.443560 USDC | 0.012586 USDC | 0.000000 USDC | 0.004615 USDC | 0.007971 USDC (0.0073 €) | — | 1.68 | 0.290 (n=1746) | REJECTED | below_safety_margin(7971<9488), p_lower_below_threshold(0.29<0.75) |
| 67030993 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.001058 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0072 €) | — | 1.61 | 0.290 (n=1746) | REJECTED | below_safety_margin(17<21), p_lower_below_threshold(0.29<0.75) |
| 67030994 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.001058 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0072 €) | — | 1.61 | 0.290 (n=1746) | REJECTED | below_safety_margin(17<21), p_lower_below_threshold(0.29<0.75) |
| 67030995 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.001058 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0072 €) | — | 1.61 | 0.290 (n=1746) | REJECTED | below_safety_margin(17<21), p_lower_below_threshold(0.29<0.75) |
| 67030996 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.001058 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0072 €) | — | 1.61 | 0.290 (n=1746) | REJECTED | below_safety_margin(17<21), p_lower_below_threshold(0.29<0.75) |
| 67030997 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.001058 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0072 €) | — | 1.61 | 0.290 (n=1746) | REJECTED | below_safety_margin(17<21), p_lower_below_threshold(0.29<0.75) |
| 67030998 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.001058 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0072 €) | — | 1.61 | 0.290 (n=1746) | REJECTED | below_safety_margin(17<21), p_lower_below_threshold(0.29<0.75) |
| 67040607 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 41.203059 USDC | 0.010916 USDC | 0.000000 USDC | 0.004347 USDC | 0.006569 USDC (0.0060 €) | — | 1.59 | 0.290 (n=1746) | REJECTED | below_safety_margin(6569<8240), p_lower_below_threshold(0.29<0.75) |
| 67040607 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.028529 WETH | 0.000008 WETH | 0.000000 WETH | 0.000003 WETH | 0.000005 WETH (0.0060 €) | — | 1.59 | 0.290 (n=1746) | REJECTED | below_safety_margin(4524043205562<5705873624692), p_lower_below_threshold(0.29<0.75) |
| 67040607 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→cbBTC | 0.001035 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0059 €) | — | 1.35 | 0.290 (n=1746) | REJECTED | below_safety_margin(14<20), p_lower_below_threshold(0.29<0.75) |
| 67030998 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 49.118519 USDC | 0.009352 USDC | 0.000000 USDC | 0.004609 USDC | 0.004743 USDC (0.0044 €) | — | 0.97 | 0.290 (n=1746) | REJECTED | below_safety_margin(4743<9823), p_lower_below_threshold(0.29<0.75) |
| 67030994 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 49.118519 USDC | 0.009352 USDC | 0.000000 USDC | 0.004611 USDC | 0.004741 USDC (0.0044 €) | — | 0.97 | 0.290 (n=1746) | REJECTED | below_safety_margin(4741<9823), p_lower_below_threshold(0.29<0.75) |
| 67030995 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 49.118519 USDC | 0.009352 USDC | 0.000000 USDC | 0.004611 USDC | 0.004741 USDC (0.0044 €) | — | 0.97 | 0.290 (n=1746) | REJECTED | below_safety_margin(4741<9823), p_lower_below_threshold(0.29<0.75) |
| 67030996 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 49.118519 USDC | 0.009352 USDC | 0.000000 USDC | 0.004611 USDC | 0.004741 USDC (0.0044 €) | — | 0.97 | 0.290 (n=1746) | REJECTED | below_safety_margin(4741<9823), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9092 ; taux observé 0.247 ; borne inférieure crédible (0.9) 0.241 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.1% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
