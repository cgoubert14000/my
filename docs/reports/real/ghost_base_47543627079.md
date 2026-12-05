# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T21:31:16+00:00 ; durée 271.3 min ; blocs 66498083 → 66579466 (16942 vus)

## Connexion
- Requêtes RPC : 155238 ; erreurs : 0 ; latence p50/p95 : 394.9/1,495.5 ms
- Rafraîchissements d'état : 16942 ; âge des données au dernier bloc : 8.21 s ; changements de frais LP observés (pools à frais dynamiques) : 17438
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 34551 ; cycles déclenchés par événement : 8066 ; avance médiane sur le rafraîchissement multicall : 257 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,335.08 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 364 pools, 218 jetons, 11282 routes
- Par DEX : uniswap_v3 108, aerodrome 147, aerodrome_slipstream 76, pancakeswap_v3 25, uniswap_v2 7, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 125 (rejetés 2) → 530 jetons ; pools candidats 3479 (énumérés 223, par paires 0), mesurés 366, sous le plancher de 10000.0 $ : 2 → gardés 364 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1309.965849, 'cbBTC': 43337.446352, 'AERO': 0.294726}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 66,907,693 | 1,335.084819 | 66579489 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,630,260 | 0.030664 | 66579489 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,048,314 | 56.212084 | 66579489 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,611,288 | 0.030619 | 66579489 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 3,934,063 | 1,335.815719 | 66579489 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,932,269 | 0.000023 | 66579489 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,725,188 | 0.030665 | 66579489 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,345,126 | 3.230357 | 66579489 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,311,054 | 1,336.357036 | 66579489 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,292,638 | 0.997691 | 66579489 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 1,970,382 | 42,954.786361 | 66579489 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 154 | 1,691,523 | 1,336.003610 | 66579489 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,465,748 | 0.853742 | 66579489 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,315,572 | 0.000023 | 66579489 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,247,210 | 1,160,400.082037 | 66579489 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,243,748 | 0.030637 | 66579489 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,083,440 | 15.323756 | 66579489 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,040,818 | 89.699393 | 66579489 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/VVV | 3000 | 1,035,087 | 0.042053 | 66579489 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,030,645 | 0.000000 | 66579489 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,009,298 | 56.397440 | 66579489 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v2 | WETH/USDC | 3000 | 1,000,776 | 1,335.179484 | 66579489 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 400 | 937,952 | 0.000023 | 66579489 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 844,953 | 0.005661 | 66579489 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 811,628 | 419.210694 | 66579489 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 761,006 | 13,670.042183 | 66579489 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 746,259 | 4,306.946713 | 66579489 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 689,261 | 32,439,611.820677 | 66579489 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 677,321 | 0.000023 | 66579489 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 654,144 | 100.140037 | 66579489 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 629,975 | 510,799.417293 | 66579489 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 624,437 | 0.000000 | 66579489 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | XDP/USDC | 100 | 619,338 | 0.010927 | 66579489 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 603,326 | 22,174,300.262499 | 66579489 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 580,841 | 0.001714 | 66579489 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 577,081 | 0.031503 | 66579489 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 548,096 | 1,336.235023 | 66579489 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| pancakeswap_v3 | ELSA/USDC | 100 | 534,131 | 0.078266 | 66579489 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4540 | 498,407 | 39.849347 | 66579489 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 451,035 | 0.805933 | 66579489 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 437,841 | 4,454,641.171318 | 66579489 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 413,369 | 1,028.891531 | 66579489 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/AERO | 10000 | 401,867 | 4,317.603736 | 66579489 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 400,167 | 1,335.500488 | 66579489 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 396,942 | 513,644.918161 | 66579489 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | TIG/USDC | 10000 | 386,389 | 0.188195 | 66579489 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 385,776 | 0.020210 | 66579489 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | USDC/MAI (stable) | 3000 | 344,970 | 1.352240 | 66579489 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/UNI | 10000 | 341,105 | 355.797253 | 66579489 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 310,963 | 1.589467 | 66579489 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 310,359 | 0.000007 | 66579489 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 298,788 | 0.037122 | 66579489 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 298,033 | 1.002636 | 66579489 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | USDC/REPPO | 3000 | 271,887 | 153.451827 | 66579489 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome | WETH/SPX | 10000 | 269,754 | 5,991.645602 | 66579489 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 263,495 | 2,857,278.878410 | 66579489 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2850 | 261,900 | 56.198874 | 66579489 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 257,325 | 31.135106 | 66579489 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,749 | 0.700098 | 66579489 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 247,630 | 0.002707 | 66579489 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 25007 ; routes examinées : 282128974 ; candidats optimisés : 196668 ; net attendu > 0 : 353 ; dernier cycle 832.8 ms
- Rejets (moteur) : {'spread_below_threshold': 269427388, 'liquidity_below_min': 8929725, 'negative_expected_net': 196315, 'borrow_bound_too_small': 28098, 'cycle_budget_exhausted': 2131}
- Enregistrements de la session : 33652 ; net attendu > 0 : 342 ; simulés (eth_call de la vraie tx) : 18 (ok 13, échec 5) ; étiquettes ghost N+1 : 11/18 positives
- Décisions : {'REJECTED': 33652} ; motifs de rejet : {'below_safety_margin': 194, 'negative_expected_net': 33310, 'p_lower_below_threshold': 312, 'reliability_not_demonstrated': 30, 'sim_below_estimate': 1, 'simulation_failed': 5, 'stale_data': 23}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66505007 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 96.063868 USDC | 0.142576 USDC | 0.000000 USDC | 0.003873 USDC | 0.138703 USDC (0.1276 €) | — | 14.44 | 0.011 (n=124) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 66505007 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.002121 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000003 cbBTC (0.1271 €) | — | 14.76 | 0.011 (n=124) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 66505007 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 81.767370 USDC | 0.095020 USDC | 0.000000 USDC | 0.003873 USDC | 0.091147 USDC (0.0839 €) | — | 11.15 | 0.054 (n=39) | REJECTED | p_lower_below_threshold(0.05<0.75) |
| 66505007 | cbBTC→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.001772 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0837 €) | — | 11.62 | 0.054 (n=39) | REJECTED | p_lower_below_threshold(0.05<0.75) |
| 66505007 | USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→USDC | 79.209170 USDC | 0.086534 USDC | 0.000000 USDC | 0.003873 USDC | 0.082661 USDC (0.0760 €) | — | 10.44 | 0.054 (n=39) | REJECTED | p_lower_below_threshold(0.05<0.75) |
| 66505007 | cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.001746 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0760 €) | — | 10.71 | 0.054 (n=39) | REJECTED | p_lower_below_threshold(0.05<0.75) |
| 66509939 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 162.336122 USDC | 0.061212 USDC | 0.000000 USDC | 0.004561 USDC | 0.056651 USDC (0.0521 €) | — | 3.49 | 0.221 (n=17) | REJECTED | reliability_not_demonstrated |
| 66509939 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.123791 WETH | 0.000045 WETH | 0.000000 WETH | 0.000003 WETH | 0.000042 WETH (0.0521 €) | 0.000042 WETH | 3.36 | 0.221 (n=17) | REJECTED | reliability_not_demonstrated |
| 66509939 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.003434 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0519 €) | — | 3.70 | 0.221 (n=17) | REJECTED | reliability_not_demonstrated |
| 66509939 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 146.659490 USDC | 0.056025 USDC | 0.000000 USDC | 0.004561 USDC | 0.051464 USDC (0.0473 €) | — | 3.51 | 0.221 (n=17) | REJECTED | reliability_not_demonstrated |
| 66509939 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.107425 WETH | 0.000041 WETH | 0.000000 WETH | 0.000003 WETH | 0.000038 WETH (0.0472 €) | 0.000038 WETH | 3.51 | 0.221 (n=17) | REJECTED | reliability_not_demonstrated |
| 66509939 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.003238 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0470 €) | — | 3.55 | 0.221 (n=17) | REJECTED | reliability_not_demonstrated |
| 66507284 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.067624 WETH | 0.000033 WETH | 0.000000 WETH | 0.000005 WETH | 0.000028 WETH (0.0350 €) | 0.000028 WETH | 4.17 | 0.205 (n=145) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 66507284 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC | 0.001955 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0350 €) | — | 4.40 | 0.205 (n=145) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 66507284 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 94.983445 USDC | 0.044754 USDC | 0.000000 USDC | 0.006869 USDC | 0.037885 USDC (0.0349 €) | — | 3.99 | 0.205 (n=145) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 66507284 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.110592 WETH | 0.000033 WETH | 0.000000 WETH | 0.000005 WETH | 0.000028 WETH (0.0347 €) | 0.000028 WETH | 2.52 | 0.137 (n=56) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66507284 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 149.132608 USDC | 0.044807 USDC | 0.000000 USDC | 0.007190 USDC | 0.037617 USDC (0.0346 €) | — | 2.52 | 0.137 (n=56) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66507284 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.003239 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0346 €) | — | 2.62 | 0.137 (n=56) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66498282 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.124217 WETH | 0.000029 WETH | 0.000000 WETH | 0.000003 WETH | 0.000026 WETH (0.0312 €) | 0.000026 WETH | 2.08 | 0.145 (n=53) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66498282 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 161.907071 USDC | 0.038198 USDC | 0.000000 USDC | 0.004392 USDC | 0.033806 USDC (0.0311 €) | 0.033806 USDC | 2.09 | 0.145 (n=53) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66498282 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.003628 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0310 €) | 0.000001 cbBTC | 2.15 | 0.145 (n=53) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66507284 | cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.002373 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0309 €) | — | 3.20 | 0.238 (n=1360) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66507284 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.081706 WETH | 0.000030 WETH | 0.000000 WETH | 0.000005 WETH | 0.000025 WETH (0.0308 €) | 0.000025 WETH | 3.03 | 0.238 (n=1360) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66507284 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 104.548158 USDC | 0.040545 USDC | 0.000000 USDC | 0.007190 USDC | 0.033355 USDC (0.0307 €) | — | 3.19 | 0.238 (n=1360) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66509939 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome]→WETH→[pancakeswap_v3]→cbBTC | 0.001864 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0278 €) | — | 3.65 | 0.203 (n=146) | REJECTED | p_lower_below_threshold(0.20<0.75) |

## Fiabilité et décision
- Observations ghost : 9056 ; taux observé 0.245 ; borne inférieure crédible (0.9) 0.239 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.9% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
