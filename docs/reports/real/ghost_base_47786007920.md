# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-07T11:48:01+00:00 ; durée 152.63 min ; blocs 67222721 → 67268497 (16133 vus)

## Connexion
- Requêtes RPC : 139135 ; erreurs : 81 ; latence p50/p95 : 87.2/801.3 ms
- Rafraîchissements d'état : 16133 ; âge des données au dernier bloc : 5.94 s ; changements de frais LP observés (pools à frais dynamiques) : 7406
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 29416 ; cycles déclenchés par événement : 7241 ; avance médiane sur le rafraîchissement multicall : 128 ms
- Gaz : base fee 0.014458 gwei ; prix ETH (pool le plus profond) : 1,472.77 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 231 jetons, 11618 routes
- Par DEX : uniswap_v3 110, aerodrome 156, aerodrome_slipstream 83, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 135 (rejetés 2) → 540 jetons ; pools candidats 3538 (énumérés 238, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1509.220582, 'cbBTC': 48639.99559, 'AERO': 0.336762}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,048,037 | 1,472.768235 | 67268502 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,221,938 | 0.031082 | 67268502 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,880,948 | 0.031111 | 67268502 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,399,236 | 61.107249 | 67268502 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 4,269,202 | 1,471.352519 | 67268502 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,020,732 | 0.000021 | 67268502 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,974,129 | 0.031071 | 67268502 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,533,858 | 1,472.108810 | 67268502 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,496,817 | 0.997341 | 67268502 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,393,229 | 3.056188 | 67268502 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,180,630 | 42,676.167336 | 67268502 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 634 | 1,865,646 | 1,471.153465 | 67268502 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,454,019 | 0.000021 | 67268502 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,373,829 | 1,163,785.115785 | 67268502 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,096 | 0.853248 | 67268502 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2530 | 1,349,795 | 0.031096 | 67268502 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,119,863 | 0.000000 | 67268502 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,105,500 | 60.766468 | 67268502 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,096,356 | 14.865755 | 67268502 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | USDC/VVV | 3000 | 1,076,194 | 0.041492 | 67268502 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,047,094 | 1,472.062826 | 67268502 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,035,370 | 90.645954 | 67268502 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,027,194 | 0.000021 | 67268502 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 916,412 | 0.005548 | 67268502 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 888,265 | 437.907249 | 67268502 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 819,330 | 14,071.681961 | 67268502 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 794,612 | 4,513.888624 | 67268502 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 769,929 | 31,384,850.660535 | 67268502 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 708,429 | 0.000000 | 67268502 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 704,459 | 0.000021 | 67268502 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 704,128 | 492,730.705807 | 67268502 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 695,830 | 0.013401 | 67268502 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | ELSA/USDC | 100 | 663,963 | 0.115145 | 67268502 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 659,687 | 22,505,521.325116 | 67268502 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 647,240 | 80.458198 | 67268502 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 632,994 | 0.001718 | 67268502 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome_slipstream | USDC/SAPIEN | 4550 | 611,890 | 31.113793 | 67268502 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | QUID/USDC | 100 | 601,215 | 0.033494 | 67268502 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | TIG/USDC | 10000 | 504,158 | 0.312801 | 67268502 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 498,389 | 0.802267 | 67268502 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 480,474 | 4,517,988.122682 | 67268502 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 475,997 | 1,473.587423 | 67268502 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/MORPHO | 3000 | 472,269 | 1,241.115460 | 67268502 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 446,268 | 494,212.617199 | 67268502 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 434,583 | 1,471.175519 | 67268502 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 433,045 | 4,481.206950 | 67268502 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 426,364 | 0.023242 | 67268502 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/UNI | 10000 | 366,471 | 372.774228 | 67268502 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 354,811 | 1.833530 | 67268502 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 339,312 | 1.346904 | 67268502 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 333,443 | 0.000007 | 67268502 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 311,605 | 0.040375 | 67268502 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 308,355 | 5,579.962430 | 67268502 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 297,422 | 2,740,504.043821 | 67268502 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2706 | 288,188 | 61.137398 | 67268502 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | USDC/USDT | 100 | 272,266 | 1.002345 | 67268502 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/TALNT | 3000 | 256,208 | 31.407038 | 67268502 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,998 | 0.002848 | 67268502 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,752 | 0.700507 | 67268502 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/ADS | 3000 | 239,079 | 5,222.534379 | 67268502 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |

## Recherche d'opportunités
- Cycles : 23369 ; routes examinées : 271501042 ; candidats optimisés : 186071 ; net attendu > 0 : 100 ; dernier cycle 1899.9 ms
- Rejets (moteur) : {'spread_below_threshold': 263532895, 'liquidity_below_min': 4043083, 'unquotable': 500830, 'negative_expected_net': 185971, 'borrow_bound_too_small': 26512, 'cycle_budget_exhausted': 19893}
- Enregistrements de la session : 80786 ; net attendu > 0 : 100 ; simulés (eth_call de la vraie tx) : 15 (ok 12, échec 3) ; étiquettes ghost N+1 : 6/6 positives
- Décisions : {'REJECTED': 80786} ; motifs de rejet : {'below_safety_margin': 48, 'negative_expected_net': 80686, 'p_lower_below_threshold': 100, 'simulation_failed': 3}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67246266 | WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.016845 WETH | 0.000015 WETH | 0.000000 WETH | 0.000004 WETH | 0.000011 WETH (0.0152 €) | — | 6.56 | 0.351 (n=667) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.35<0.75) |
| 67246266 | WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.016845 WETH | 0.000015 WETH | 0.000000 WETH | 0.000004 WETH | 0.000011 WETH (0.0151 €) | 0.000012 WETH | 6.55 | 0.351 (n=667) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67246266 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC | 24.887728 USDC | 0.022823 USDC | 0.000000 USDC | 0.006405 USDC | 0.016418 USDC (0.0151 €) | — | 6.60 | 0.351 (n=667) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67246266 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC | 24.887728 USDC | 0.022823 USDC | 0.000000 USDC | 0.006414 USDC | 0.016409 USDC (0.0151 €) | — | 6.59 | 0.351 (n=667) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67246266 | WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.016481 WETH | 0.000015 WETH | 0.000000 WETH | 0.000004 WETH | 0.000011 WETH (0.0146 €) | — | 6.47 | 0.351 (n=667) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.35<0.75) |
| 67246266 | WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.016481 WETH | 0.000015 WETH | 0.000000 WETH | 0.000004 WETH | 0.000011 WETH (0.0146 €) | 0.000016 WETH | 6.47 | 0.351 (n=667) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67246266 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC | 24.534101 USDC | 0.022270 USDC | 0.000000 USDC | 0.006405 USDC | 0.015865 USDC (0.0146 €) | — | 6.47 | 0.351 (n=667) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67246266 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC | 24.534101 USDC | 0.022270 USDC | 0.000000 USDC | 0.006414 USDC | 0.015856 USDC (0.0146 €) | — | 6.46 | 0.351 (n=667) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67246266 | WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.014849 WETH | 0.000012 WETH | 0.000000 WETH | 0.000004 WETH | 0.000008 WETH (0.0106 €) | — | 5.21 | 0.240 (n=1376) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.24<0.75) |
| 67246266 | WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.014849 WETH | 0.000012 WETH | 0.000000 WETH | 0.000004 WETH | 0.000008 WETH (0.0106 €) | 0.000016 WETH | 5.20 | 0.240 (n=1376) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67246266 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC | 21.958314 USDC | 0.017896 USDC | 0.000000 USDC | 0.006405 USDC | 0.011491 USDC (0.0106 €) | — | 5.23 | 0.240 (n=1376) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67246266 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC | 21.958314 USDC | 0.017896 USDC | 0.000000 USDC | 0.006414 USDC | 0.011482 USDC (0.0106 €) | — | 5.23 | 0.240 (n=1376) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67246266 | WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.014075 WETH | 0.000011 WETH | 0.000000 WETH | 0.000004 WETH | 0.000007 WETH (0.0096 €) | — | 4.99 | 0.351 (n=667) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67246266 | WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.014075 WETH | 0.000011 WETH | 0.000000 WETH | 0.000004 WETH | 0.000007 WETH (0.0096 €) | — | 4.98 | 0.351 (n=667) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67246266 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC | 20.789921 USDC | 0.016840 USDC | 0.000000 USDC | 0.006405 USDC | 0.010435 USDC (0.0096 €) | — | 5.02 | 0.351 (n=667) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67246266 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC | 20.789921 USDC | 0.016840 USDC | 0.000000 USDC | 0.006414 USDC | 0.010426 USDC (0.0096 €) | — | 5.01 | 0.351 (n=667) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67246680 | WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.007851 WETH | 0.000011 WETH | 0.000000 WETH | 0.000005 WETH | 0.000006 WETH (0.0081 €) | 0.000006 WETH | 7.56 | 0.241 (n=1378) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67246679 | WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.007851 WETH | 0.000011 WETH | 0.000000 WETH | 0.000005 WETH | 0.000006 WETH (0.0081 €) | 0.000006 WETH | 7.56 | 0.241 (n=1378) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67246678 | WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.007851 WETH | 0.000011 WETH | 0.000000 WETH | 0.000005 WETH | 0.000006 WETH (0.0081 €) | 0.000006 WETH | 7.56 | 0.241 (n=1377) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67246680 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC | 11.585905 USDC | 0.015814 USDC | 0.000000 USDC | 0.007012 USDC | 0.008802 USDC (0.0081 €) | — | 7.60 | 0.241 (n=1378) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67246679 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC | 11.585905 USDC | 0.015814 USDC | 0.000000 USDC | 0.007017 USDC | 0.008797 USDC (0.0081 €) | — | 7.59 | 0.241 (n=1378) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67246678 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC | 11.585905 USDC | 0.015814 USDC | 0.000000 USDC | 0.007023 USDC | 0.008791 USDC (0.0081 €) | — | 7.59 | 0.241 (n=1377) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67246680 | WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.007732 WETH | 0.000011 WETH | 0.000000 WETH | 0.000005 WETH | 0.000006 WETH (0.0081 €) | 0.000006 WETH | 7.62 | 0.354 (n=670) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67246679 | WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.007732 WETH | 0.000011 WETH | 0.000000 WETH | 0.000005 WETH | 0.000006 WETH (0.0081 €) | 0.000006 WETH | 7.61 | 0.354 (n=670) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67246678 | WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.007732 WETH | 0.000011 WETH | 0.000000 WETH | 0.000005 WETH | 0.000006 WETH (0.0081 €) | 0.000006 WETH | 7.61 | 0.353 (n=669) | REJECTED | p_lower_below_threshold(0.35<0.75) |

## Fiabilité et décision
- Observations ghost : 9105 ; taux observé 0.248 ; borne inférieure crédible (0.9) 0.242 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.2% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
