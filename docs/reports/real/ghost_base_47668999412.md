# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-06T19:20:48+00:00 ; durée 198.04 min ; blocs 66912930 → 66972343 (18975 vus)

## Connexion
- Requêtes RPC : 138854 ; erreurs : 8 ; latence p50/p95 : 160.4/1,356.5 ms
- Rafraîchissements d'état : 18975 ; âge des données au dernier bloc : 3.47 s ; changements de frais LP observés (pools à frais dynamiques) : 8308
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 0 ; cycles déclenchés par événement : 0 ; avance médiane sur le rafraîchissement multicall : — ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,441.32 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 381 pools, 230 jetons, 11430 routes
- Par DEX : uniswap_v3 110, aerodrome 155, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3544 (énumérés 236, par paires 0), mesurés 383, sous le plancher de 10000.0 $ : 2 → gardés 381 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1436.805802, 'cbBTC': 46427.353484, 'AERO': 0.328047}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,632,867 | 1,441.317034 | 66972347 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 18,384,682 | 0.031277 | 66972347 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,627,180 | 0.031285 | 66972347 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,258,656 | 61.226736 | 66972347 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 4,223,452 | 1,437.686172 | 66972347 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,799,077 | 0.000022 | 66972347 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,891,597 | 0.031265 | 66972347 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,427,748 | 0.997461 | 66972347 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,398,931 | 1,437.675135 | 66972347 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,384,820 | 3.081559 | 66972347 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,175,635 | 41,060.813905 | 66972347 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 324 | 1,831,702 | 1,437.896275 | 66972347 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome | WETH/FAI | 10000 | 1,342,909 | 1,166,527.710284 | 66972347 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,338,783 | 0.000022 | 66972347 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,315,602 | 0.031299 | 66972347 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,113,803 | 0.000000 | 66972347 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,111,372 | 14.360430 | 66972347 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,068,984 | 61.659294 | 66972347 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,040,691 | 0.042561 | 66972347 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,040,044 | 1,441.508317 | 66972347 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,035,697 | 90.588729 | 66972347 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 580 | 1,002,794 | 0.000022 | 66972347 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 927,429 | 0.005695 | 66972347 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 871,232 | 432.784221 | 66972347 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 802,255 | 13,837.899021 | 66972347 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 785,915 | 4,442.685935 | 66972347 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 762,934 | 30,001,667.303792 | 66972347 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 713,597 | 84.149011 | 66972347 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 700,660 | 0.000000 | 66972347 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 693,716 | 0.000022 | 66972347 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 689,060 | 492,793.946787 | 66972347 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 670,683 | 0.012668 | 66972347 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 652,680 | 22,086,952.317246 | 66972347 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 622,212 | 0.001755 | 66972347 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 595,546 | 0.033015 | 66972347 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 582,122 | 0.089697 | 66972347 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4550 | 517,851 | 38.057634 | 66972347 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | TIG/USDC | 10000 | 490,677 | 0.297052 | 66972347 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 487,038 | 0.804600 | 66972347 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 473,611 | 4,442,076.278677 | 66972347 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 471,888 | 1,441.639416 | 66972347 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 436,678 | 496,718.827827 | 66972347 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 430,034 | 1,437.872614 | 66972347 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 426,928 | 4,411.265411 | 66972347 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 415,655 | 0.022430 | 66972347 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 396,196 | 1,185.317602 | 66972347 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | WETH/UNI | 10000 | 369,837 | 357.673329 | 66972347 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 355,752 | 1.723174 | 66972347 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 339,312 | 1.346904 | 66972347 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 326,297 | 0.000007 | 66972347 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 313,132 | 1.002065 | 66972347 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/DEGEN | 3000 | 306,782 | 2,349,426.630069 | 66972347 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | AWE/USDC | 3000 | 306,653 | 0.039102 | 66972347 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 299,071 | 5,681.132924 | 66972347 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 2703 | 281,245 | 61.226020 | 66972347 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | USDC/REPPO | 3000 | 280,677 | 146.716779 | 66972347 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome | USDC/TALNT | 3000 | 255,757 | 31.518052 | 66972347 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,728 | 0.700390 | 66972347 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,040 | 0.002804 | 66972347 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| uniswap_v3 | WETH/ADS | 3000 | 232,424 | 5,295.996989 | 66972347 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |

## Recherche d'opportunités
- Cycles : 18970 ; routes examinées : 216827100 ; candidats optimisés : 108296 ; net attendu > 0 : 68 ; dernier cycle 2177.5 ms
- Rejets (moteur) : {'spread_below_threshold': 210878036, 'liquidity_below_min': 3179612, 'negative_expected_net': 108228, 'borrow_bound_too_small': 83585, 'cycle_budget_exhausted': 3036}
- Enregistrements de la session : 25575 ; net attendu > 0 : 68 ; simulés (eth_call de la vraie tx) : 6 (ok 6, échec 0) ; étiquettes ghost N+1 : 0/6 positives
- Décisions : {'REJECTED': 25575} ; motifs de rejet : {'below_safety_margin': 46, 'negative_expected_net': 25507, 'p_lower_below_threshold': 68, 'stale_data': 4}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66971076 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH | 0.025417 WETH | 0.000035 WETH | 0.000000 WETH | 0.000003 WETH | 0.000032 WETH (0.0427 €) | 0.000032 WETH | 12.65 | 0.181 (n=259) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66971076 | USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 36.673193 USDC | 0.050733 USDC | 0.000000 USDC | 0.004346 USDC | 0.046387 USDC (0.0427 €) | — | 12.65 | 0.181 (n=259) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66971076 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH | 0.023519 WETH | 0.000031 WETH | 0.000000 WETH | 0.000003 WETH | 0.000028 WETH (0.0378 €) | 0.000028 WETH | 12.09 | 0.135 (n=172) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 66971076 | USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 33.801962 USDC | 0.045382 USDC | 0.000000 USDC | 0.004346 USDC | 0.041036 USDC (0.0378 €) | — | 12.14 | 0.135 (n=172) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 66971076 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH | 0.023890 WETH | 0.000031 WETH | 0.000000 WETH | 0.000003 WETH | 0.000028 WETH (0.0375 €) | 0.000028 WETH | 11.83 | 0.135 (n=172) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 66971076 | USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 34.385875 USDC | 0.045130 USDC | 0.000000 USDC | 0.004346 USDC | 0.040784 USDC (0.0375 €) | — | 11.86 | 0.135 (n=172) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 66971076 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH | 0.022306 WETH | 0.000027 WETH | 0.000000 WETH | 0.000003 WETH | 0.000024 WETH (0.0319 €) | — | 10.77 | 0.135 (n=172) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 66971076 | USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 32.140088 USDC | 0.038990 USDC | 0.000000 USDC | 0.004346 USDC | 0.034644 USDC (0.0319 €) | — | 10.78 | 0.135 (n=172) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 66971076 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH | 0.021295 WETH | 0.000025 WETH | 0.000000 WETH | 0.000003 WETH | 0.000022 WETH (0.0296 €) | — | 10.48 | 0.181 (n=259) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66971076 | USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 30.519276 USDC | 0.036549 USDC | 0.000000 USDC | 0.004346 USDC | 0.032203 USDC (0.0296 €) | — | 10.55 | 0.181 (n=259) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66971076 | WETH→[sushiswap_v3]→USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH | 0.016863 WETH | 0.000020 WETH | 0.000000 WETH | 0.000003 WETH | 0.000017 WETH (0.0225 €) | — | 10.05 | 0.135 (n=172) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 66971076 | USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH→[sushiswap_v3]→USDC | 24.152494 USDC | 0.028786 USDC | 0.000000 USDC | 0.004346 USDC | 0.024440 USDC (0.0225 €) | — | 10.12 | 0.135 (n=172) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 66959786 | cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000394 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0106 €) | — | 6.35 | 0.241 (n=1371) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66959786 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 20.636701 USDC | 0.015817 USDC | 0.000000 USDC | 0.004340 USDC | 0.011477 USDC (0.0106 €) | 0.011477 USDC | 5.56 | 0.241 (n=1371) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66959786 | USDC→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 15.091588 USDC | 0.011877 USDC | 0.000000 USDC | 0.004340 USDC | 0.007537 USDC (0.0069 €) | 0.007537 USDC | 4.99 | 0.351 (n=664) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 66927438 | USDC→[aerodrome]→AERO→[aerodrome]→WETH→[pancakeswap_v3]→USDC | 44.523734 USDC | 0.011541 USDC | 0.000000 USDC | 0.004008 USDC | 0.007533 USDC (0.0069 €) | — | 1.69 | 0.226 (n=100) | REJECTED | below_safety_margin(7533<8904), p_lower_below_threshold(0.23<0.75) |
| 66927438 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AERO→[aerodrome]→WETH | 0.030525 WETH | 0.000008 WETH | 0.000000 WETH | 0.000003 WETH | 0.000005 WETH (0.0069 €) | — | 1.69 | 0.226 (n=100) | REJECTED | below_safety_margin(5164122156987<6105077030143), p_lower_below_threshold(0.23<0.75) |
| 66959786 | cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→cbBTC | 0.000394 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0068 €) | — | 4.06 | 0.351 (n=664) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 66971076 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH | 0.005400 WETH | 0.000008 WETH | 0.000000 WETH | 0.000003 WETH | 0.000005 WETH (0.0065 €) | — | 9.09 | 0.135 (n=172) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 66971076 | USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 7.749158 USDC | 0.011402 USDC | 0.000000 USDC | 0.004346 USDC | 0.007056 USDC (0.0065 €) | — | 9.11 | 0.135 (n=172) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 66959786 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 15.478503 USDC | 0.011280 USDC | 0.000000 USDC | 0.004340 USDC | 0.006940 USDC (0.0064 €) | 0.006940 USDC | 4.48 | 0.241 (n=1371) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66959786 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 15.091752 USDC | 0.010789 USDC | 0.000000 USDC | 0.004340 USDC | 0.006449 USDC (0.0059 €) | — | 4.27 | 0.351 (n=664) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 66959786 | cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000394 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0059 €) | — | 3.56 | 0.241 (n=1371) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66959786 | cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.000394 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0055 €) | — | 3.30 | 0.351 (n=664) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 66927438 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.001058 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0026 €) | — | 0.57 | 0.158 (n=59) | REJECTED | below_safety_margin(6<21), p_lower_below_threshold(0.16<0.75) |

## Fiabilité et décision
- Observations ghost : 9090 ; taux observé 0.247 ; borne inférieure crédible (0.9) 0.241 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.1% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
