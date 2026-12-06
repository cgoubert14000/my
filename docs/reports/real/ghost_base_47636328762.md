# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-06T15:40:59+00:00 ; durée 324.99 min ; blocs 66808891 → 66906383 (25025 vus)

## Connexion
- Requêtes RPC : 208170 ; erreurs : 28 ; latence p50/p95 : 553.9/1,327.6 ms
- Rafraîchissements d'état : 25025 ; âge des données au dernier bloc : 7.33 s ; changements de frais LP observés (pools à frais dynamiques) : 17571
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 0 ; cycles déclenchés par événement : 0 ; avance médiane sur le rafraîchissement multicall : — ms
- Gaz : base fee 0.005015 gwei ; prix ETH (pool le plus profond) : 1,441.07 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 376 pools, 225 jetons, 11284 routes
- Par DEX : uniswap_v3 110, aerodrome 154, aerodrome_slipstream 77, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3523 (énumérés 231, par paires 0), mesurés 378, sous le plancher de 10000.0 $ : 2 → gardés 376 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1409.083986, 'cbBTC': 44771.45731, 'AERO': 0.319741}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,617,640 | 1,441.069454 | 66906407 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 18,528,503 | 0.030815 | 66906407 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,684,577 | 0.030887 | 66906407 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,254,785 | 61.281772 | 66906407 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 4,223,163 | 1,438.587882 | 66906407 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,816,379 | 0.000021 | 66906407 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,919,279 | 0.030825 | 66906407 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 208 | 2,461,586 | 0.997890 | 66906407 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,407,546 | 3.038331 | 66906407 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,400,947 | 1,438.327538 | 66906407 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | WETH/KTA | 3000 | 2,117,517 | 43,330.796060 | 66906407 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 231 | 1,828,966 | 1,438.431044 | 66906407 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,462,319 | 0.856718 | 66906407 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,380,345 | 0.000021 | 66906407 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,332,466 | 1,184,477.328046 | 66906407 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,325,932 | 0.030852 | 66906407 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,109,787 | 0.000000 | 66906407 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,108,390 | 14.457988 | 66906407 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,070,743 | 60.855362 | 66906407 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v2 | WETH/USDC | 3000 | 1,039,914 | 1,441.303664 | 66906407 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | USDC/VVV | 3000 | 1,039,230 | 0.042570 | 66906407 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,035,686 | 90.590639 | 66906407 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,013,098 | 0.000021 | 66906407 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 937,077 | 0.005769 | 66906407 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 872,107 | 430.143997 | 66906407 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 811,353 | 13,954.156660 | 66906407 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 795,212 | 4,376.614564 | 66906407 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 765,140 | 30,045,386.440918 | 66906407 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 706,059 | 0.000000 | 66906407 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 701,776 | 0.000021 | 66906407 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 691,780 | 487,318.536042 | 66906407 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| aerodrome | USDC/NOCK | 3000 | 673,728 | 94.402890 | 66906407 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | XDP/USDC | 100 | 667,490 | 0.012548 | 66906407 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 652,006 | 22,119,833.707622 | 66906407 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 628,580 | 0.001739 | 66906407 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 593,182 | 0.032817 | 66906407 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 581,696 | 0.089586 | 66906407 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 519,215 | 37.933359 | 66906407 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 486,850 | 0.804946 | 66906407 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 473,689 | 4,438,968.786432 | 66906407 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 471,847 | 1,441.219479 | 66906407 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | TIG/USDC | 10000 | 456,323 | 0.262318 | 66906407 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome_slipstream | WETH/BRETT | 4127 | 439,136 | 484,666.622997 | 66906407 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 430,016 | 1,438.442202 | 66906407 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 429,917 | 4,353.915356 | 66906407 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 419,205 | 0.022701 | 66906407 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 410,760 | 1,138.503483 | 66906407 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | WETH/UNI | 10000 | 370,292 | 356.883324 | 66906407 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 354,096 | 1.733111 | 66906407 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 338,033 | 1.355803 | 66906407 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 331,013 | 0.000007 | 66906407 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 308,067 | 1.002209 | 66906407 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 307,120 | 0.039221 | 66906407 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 297,647 | 5,733.657770 | 66906407 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 281,999 | 2,799,571.284268 | 66906407 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2712 | 281,016 | 61.300941 | 66906407 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | USDC/REPPO | 3000 | 279,166 | 147.885792 | 66906407 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome | USDC/TALNT | 3000 | 255,994 | 31.459695 | 66906407 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,804 | 0.700357 | 66906407 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,248 | 0.002809 | 66906407 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 25024 ; routes examinées : 282370816 ; candidats optimisés : 155154 ; net attendu > 0 : 251 ; dernier cycle 400.5 ms
- Rejets (moteur) : {'spread_below_threshold': 273101241, 'liquidity_below_min': 5181546, 'negative_expected_net': 154903, 'borrow_bound_too_small': 108863, 'cycle_budget_exhausted': 8975}
- Enregistrements de la session : 34847 ; net attendu > 0 : 248 ; simulés (eth_call de la vraie tx) : 14 (ok 14, échec 0) ; étiquettes ghost N+1 : 11/14 positives
- Décisions : {'REJECTED': 34847} ; motifs de rejet : {'below_safety_margin': 80, 'negative_expected_net': 34599, 'p_lower_below_threshold': 232, 'price_impact': 6, 'reliability_not_demonstrated': 16}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66849578 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.035311 cbBTC | 0.000014 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000014 cbBTC (0.6014 €) | — | 4.02 | 0.264 (n=6) | REJECTED | reliability_not_demonstrated |
| 66849578 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 1.140467 WETH | 0.000461 WETH | 0.000000 WETH | 0.000003 WETH | 0.000458 WETH (0.6014 €) | 0.000465 WETH | 4.02 | 0.264 (n=6) | REJECTED | reliability_not_demonstrated |
| 66850201 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.314747 WETH | 0.000109 WETH | 0.000000 WETH | 0.000006 WETH | 0.000103 WETH (0.1367 €) | 0.000103 WETH | 3.28 | 0.240 (n=1364) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66850201 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 449.500489 USDC | 0.156328 USDC | 0.000000 USDC | 0.007986 USDC | 0.148342 USDC (0.1365 €) | — | 3.30 | 0.240 (n=1364) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66850201 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.009272 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000003 cbBTC (0.1365 €) | — | 3.44 | 0.240 (n=1364) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66850201 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.097440 WETH | 0.000071 WETH | 0.000000 WETH | 0.000006 WETH | 0.000066 WETH (0.0869 €) | 0.000066 WETH | 6.73 | 0.350 (n=663) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 66850201 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 139.159200 USDC | 0.102147 USDC | 0.000000 USDC | 0.007986 USDC | 0.094161 USDC (0.0866 €) | — | 6.77 | 0.350 (n=663) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 66850201 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.003039 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0864 €) | — | 6.65 | 0.350 (n=663) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 66903908 | USDC→[uniswap_v3]→VVV→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 192.554451 USDC | 0.081209 USDC | 0.000000 USDC | 0.004459 USDC | 0.076750 USDC (0.0706 €) | — | 3.99 | 0.242 (n=1368) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66903908 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→VVV→[uniswap_v3]→WETH | 0.133455 WETH | 0.000056 WETH | 0.000000 WETH | 0.000003 WETH | 0.000053 WETH (0.0704 €) | 0.000053 WETH | 3.98 | 0.242 (n=1368) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66849578 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 150.272064 USDC | 0.080030 USDC | 0.000000 USDC | 0.005347 USDC | 0.074683 USDC (0.0687 €) | — | 4.97 | 0.286 (n=19) | REJECTED | reliability_not_demonstrated |
| 66849578 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.003078 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0686 €) | — | 5.26 | 0.286 (n=19) | REJECTED | reliability_not_demonstrated |
| 66849578 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.101828 WETH | 0.000056 WETH | 0.000000 WETH | 0.000004 WETH | 0.000052 WETH (0.0685 €) | 0.000052 WETH | 5.12 | 0.286 (n=19) | REJECTED | reliability_not_demonstrated |
| 66850201 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.093645 WETH | 0.000055 WETH | 0.000000 WETH | 0.000006 WETH | 0.000049 WETH (0.0656 €) | 0.000049 WETH | 5.28 | 0.240 (n=1364) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66850201 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 128.696409 USDC | 0.079168 USDC | 0.000000 USDC | 0.007986 USDC | 0.071182 USDC (0.0655 €) | — | 5.53 | 0.240 (n=1364) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66850201 | cbBTC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.002712 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0654 €) | — | 5.64 | 0.240 (n=1364) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66903908 | cbBTC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.003699 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0641 €) | — | 4.03 | 0.242 (n=1368) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66903908 | USDC→[pancakeswap_v3]→cbBTC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 173.162157 USDC | 0.074275 USDC | 0.000000 USDC | 0.004682 USDC | 0.069593 USDC (0.0640 €) | — | 4.02 | 0.242 (n=1368) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66903908 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[uniswap_v3]→WETH | 0.124739 WETH | 0.000051 WETH | 0.000000 WETH | 0.000003 WETH | 0.000048 WETH (0.0638 €) | 0.000048 WETH | 3.86 | 0.242 (n=1368) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66849683 | USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→USDC | 92.887323 USDC | 0.072168 USDC | 0.000000 USDC | 0.004192 USDC | 0.067976 USDC (0.0625 €) | — | 7.32 | 0.094 (n=125) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 66849683 | cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.001995 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0622 €) | — | 7.32 | 0.094 (n=125) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 66849683 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 76.097886 USDC | 0.071748 USDC | 0.000000 USDC | 0.005609 USDC | 0.066139 USDC (0.0608 €) | — | 8.69 | 0.179 (n=258) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66849683 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[sushiswap_v3]→WETH | 0.052966 WETH | 0.000050 WETH | 0.000000 WETH | 0.000004 WETH | 0.000046 WETH (0.0606 €) | 0.000184 WETH | 8.67 | 0.179 (n=258) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66849683 | cbBTC→[uniswap_v3]→USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001633 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0605 €) | — | 8.70 | 0.179 (n=258) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66903908 | USDC→[aerodrome_slipstream]→DIEM→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 104.469200 USDC | 0.066417 USDC | 0.000000 USDC | 0.004459 USDC | 0.061958 USDC (0.0570 €) | — | 5.93 | 0.242 (n=1368) | REJECTED | p_lower_below_threshold(0.24<0.75) |

## Fiabilité et décision
- Observations ghost : 9084 ; taux observé 0.247 ; borne inférieure crédible (0.9) 0.241 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.1% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
