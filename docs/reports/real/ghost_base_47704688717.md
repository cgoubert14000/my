# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-07T02:50:45+00:00 ; durée 305.65 min ; blocs 67015635 → 67107307 (32765 vus)

## Connexion
- Requêtes RPC : 290242 ; erreurs : 85 ; latence p50/p95 : 98.9/826.9 ms
- Rafraîchissements d'état : 32766 ; âge des données au dernier bloc : 5.35 s ; changements de frais LP observés (pools à frais dynamiques) : 13880
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 45648 ; cycles déclenchés par événement : 9664 ; avance médiane sur le rafraîchissement multicall : 134 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,462.66 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 230 jetons, 11496 routes
- Par DEX : uniswap_v3 111, aerodrome 155, aerodrome_slipstream 81, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3538 (énumérés 236, par paires 0), mesurés 386, sous le plancher de 10000.0 $ : 3 → gardés 383 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1445.143306, 'cbBTC': 46571.041568, 'AERO': 0.329364}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,989,641 | 1,462.661334 | 67107318 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 18,798,648 | 0.031047 | 67107318 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,910,028 | 0.031004 | 67107318 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,296,873 | 62.246886 | 67107318 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 4,249,495 | 1,463.989184 | 67107318 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,814,914 | 0.000021 | 67107318 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,954,822 | 0.031054 | 67107318 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,482,378 | 0.997349 | 67107318 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,430,408 | 1,463.381710 | 67107318 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,405,771 | 3.024412 | 67107318 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,193,544 | 41,598.293854 | 67107318 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 371 | 1,861,209 | 1,463.740265 | 67107318 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,375,578 | 0.000021 | 67107318 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,358,825 | 1,173,356.183679 | 67107318 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2510 | 1,341,272 | 0.031013 | 67107318 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,118,203 | 0.000000 | 67107318 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,103,864 | 14.609036 | 67107318 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,084,607 | 61.809230 | 67107318 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v2 | WETH/USDC | 3000 | 1,043,408 | 1,461.783445 | 67107318 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | USDC/VVV | 3000 | 1,040,319 | 0.042663 | 67107318 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,035,713 | 90.585977 | 67107318 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,021,570 | 0.000021 | 67107318 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 922,478 | 0.005638 | 67107318 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 883,552 | 434.383199 | 67107318 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 816,739 | 13,980.147615 | 67107318 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 799,881 | 4,407.481608 | 67107318 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 776,149 | 30,123,501.287672 | 67107318 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 717,340 | 83.273064 | 67107318 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 708,501 | 0.000000 | 67107318 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 701,034 | 0.000021 | 67107318 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 697,489 | 496,202.781645 | 67107318 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 667,508 | 0.012553 | 67107318 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 661,177 | 22,156,151.650661 | 67107318 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 629,475 | 0.001719 | 67107318 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 600,799 | 0.033460 | 67107318 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 597,605 | 0.094075 | 67107318 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 530,566 | 36.945139 | 67107318 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | TIG/USDC | 10000 | 501,505 | 0.309716 | 67107318 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 494,969 | 0.802267 | 67107318 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 492,747 | 4,232,573.448277 | 67107318 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 474,363 | 1,462.655000 | 67107318 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | WETH/BRETT | 4121 | 441,566 | 496,910.195944 | 67107318 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 434,923 | 1,463.534550 | 67107318 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 434,125 | 4,377.546917 | 67107318 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 420,944 | 0.022832 | 67107318 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 392,465 | 1,216.955694 | 67107318 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | WETH/UNI | 10000 | 375,618 | 357.673329 | 67107318 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 354,887 | 1.796874 | 67107318 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 339,312 | 1.346904 | 67107318 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 333,002 | 0.000007 | 67107318 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 310,596 | 0.040114 | 67107318 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 305,020 | 5,624.659174 | 67107318 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 296,320 | 2,609,928.000713 | 67107318 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/USDT | 100 | 292,792 | 1.002962 | 67107318 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome_slipstream | WETH/VVV | 2724 | 283,763 | 62.264004 | 67107318 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,020 | 31.453282 | 67107318 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,874 | 0.002823 | 67107318 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,742 | 0.700459 | 67107318 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/ADS | 3000 | 236,567 | 5,263.325398 | 67107318 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 234,192 | 0.031058 | 67107318 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 42428 ; routes examinées : 487752288 ; candidats optimisés : 536875 ; net attendu > 0 : 247 ; dernier cycle 1379.6 ms
- Rejets (moteur) : {'spread_below_threshold': 471940860, 'liquidity_below_min': 9385738, 'negative_expected_net': 536628, 'cycle_budget_exhausted': 88992, 'borrow_bound_too_small': 78030}
- Enregistrements de la session : 145955 ; net attendu > 0 : 247 ; simulés (eth_call de la vraie tx) : 5 (ok 3, échec 2) ; étiquettes ghost N+1 : 3/5 positives
- Décisions : {'REJECTED': 145955} ; motifs de rejet : {'below_safety_margin': 237, 'negative_expected_net': 145708, 'p_lower_below_threshold': 244, 'reliability_not_demonstrated': 3, 'simulation_failed': 2, 'stale_data': 19}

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
| 67096040 | USDC→[uniswap_v3]→AERO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 32.717371 USDC | 0.010046 USDC | 0.000000 USDC | 0.004395 USDC | 0.005651 USDC (0.0052 €) | — | 1.73 | 0.290 (n=1747) | REJECTED | below_safety_margin(5651<6543), p_lower_below_threshold(0.29<0.75) |
| 67096041 | USDC→[uniswap_v3]→AERO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 32.717371 USDC | 0.010046 USDC | 0.000000 USDC | 0.004395 USDC | 0.005651 USDC (0.0052 €) | — | 1.73 | 0.290 (n=1747) | REJECTED | below_safety_margin(5651<6543), p_lower_below_threshold(0.29<0.75) |
| 67096040 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→AERO→[aerodrome_slipstream]→cbBTC | 0.000657 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0052 €) | — | 1.83 | 0.290 (n=1747) | REJECTED | below_safety_margin(12<13), p_lower_below_threshold(0.29<0.75) |
| 67096041 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→AERO→[aerodrome_slipstream]→cbBTC | 0.000657 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0052 €) | — | 1.83 | 0.290 (n=1747) | REJECTED | below_safety_margin(12<13), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9095 ; taux observé 0.247 ; borne inférieure crédible (0.9) 0.241 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.1% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
