# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-10T23:30:23+00:00 ; durée 319.56 min ; blocs 68679345 → 68775200 (27867 vus)

## Connexion
- Requêtes RPC : 228309 ; erreurs : 10 ; latence p50/p95 : 128.0/1,062.7 ms
- Rafraîchissements d'état : 27867 ; âge des données au dernier bloc : 8.03 s ; changements de frais LP observés (pools à frais dynamiques) : 10518
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 26059 ; cycles déclenchés par événement : 11256 ; avance médiane sur le rafraîchissement multicall : 216 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,450.42 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 229 jetons, 11316 routes
- Par DEX : uniswap_v3 113, aerodrome 154, aerodrome_slipstream 81, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 132 (rejetés 2) → 537 jetons ; pools candidats 3543 (énumérés 234, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1467.845816, 'cbBTC': 47597.246135, 'AERO': 0.326372}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 70,833,611 | 1,450.424826 | 68775214 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,695,383 | 0.030802 | 68775214 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,279,233 | 61.383976 | 68775214 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,934,822 | 0.030847 | 68775214 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,469,833 | 0.000021 | 68775214 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,220,392 | 1,451.895437 | 68775214 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,943,509 | 0.030812 | 68775214 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,524,164 | 1,451.283439 | 68775214 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,478,881 | 0.997777 | 68775214 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,333,447 | 3.039315 | 68775214 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,174,347 | 41,628.810490 | 68775214 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 162 | 1,751,278 | 1,451.501216 | 68775214 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,611,052 | 0.000021 | 68775214 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,363,406 | 0.862544 | 68775214 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,349,055 | 1,170,577.892494 | 68775214 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,333,015 | 0.030839 | 68775214 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,135,861 | 60.975264 | 68775214 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,125,023 | 0.042283 | 68775214 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,093,383 | 14.975560 | 68775214 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,045,373 | 0.000000 | 68775214 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,041,916 | 89.510479 | 68775214 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,039,810 | 1,450.101513 | 68775214 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 508 | 973,573 | 0.000021 | 68775214 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 884,421 | 0.005356 | 68775214 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 868,646 | 454.433611 | 68775214 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 800,126 | 14,760.558864 | 68775214 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 798,444 | 4,408.919644 | 68775214 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 746,307 | 33,000,259.758369 | 68775214 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 695,451 | 0.000000 | 68775214 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 693,094 | 0.000021 | 68775214 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 679,187 | 0.012737 | 68775214 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 667,424 | 548,400.927540 | 68775214 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 650,261 | 22,478,941.751044 | 68775214 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 640,232 | 0.106770 | 68775214 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 636,281 | 30.149470 | 68775214 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | QUID/USDC | 100 | 622,221 | 0.035344 | 68775214 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | USDC/NOCK | 3000 | 620,001 | 90.674857 | 68775214 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 610,839 | 0.001621 | 68775214 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 507,716 | 1,142.773447 | 68775214 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 490,531 | 4,212,279.686538 | 68775214 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 490,065 | 0.801173 | 68775214 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 488,995 | 0.293493 | 68775214 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 471,098 | 0.000003 | 68775214 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/USDC | 3000 | 457,301 | 1,455.848101 | 68775214 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 451,356 | 0.025265 | 68775214 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 435,756 | 1.001652 | 68775214 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 432,083 | 1,451.146602 | 68775214 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 418,262 | 4,437.706070 | 68775214 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4061 | 416,041 | 545,414.151809 | 68775214 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 368,336 | 1.938069 | 68775214 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 343,457 | 385.345129 | 68775214 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 334,672 | 0.000007 | 68775214 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 312,032 | 0.040486 | 68775214 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 306,292 | 1.358419 | 68775214 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 302,173 | 1.001653 | 68775214 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 296,406 | 5,857.105977 | 68775214 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 288,289 | 2,812,544.728682 | 68775214 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2712 | 279,386 | 61.417676 | 68775214 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,247 | 31.397519 | 68775214 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,892 | 0.701169 | 68775214 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 39122 ; routes examinées : 442704552 ; candidats optimisés : 258419 ; net attendu > 0 : 35 ; dernier cycle 1833.7 ms
- Rejets (moteur) : {'spread_below_threshold': 431488614, 'liquidity_below_min': 6484967, 'negative_expected_net': 258384, 'borrow_bound_too_small': 40451, 'unquotable': 11250, 'cycle_budget_exhausted': 2538}
- Enregistrements de la session : 29315 ; net attendu > 0 : 35 ; simulés (eth_call de la vraie tx) : 1 (ok 1, échec 0) ; étiquettes ghost N+1 : 0/1 positives
- Décisions : {'REJECTED': 29315} ; motifs de rejet : {'below_safety_margin': 34, 'negative_expected_net': 29280, 'p_lower_below_threshold': 35}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 68739623 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.078955 WETH | 0.000005 WETH | 0.000000 WETH | 0.000002 WETH | 0.000003 WETH (0.0037 €) | — | 0.35 | 0.126 (n=407) | REJECTED | below_safety_margin(2764993163405<15790921141334), p_lower_below_threshold(0.13<0.75) |
| 68739623 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 115.061114 USDC | 0.007328 USDC | 0.000000 USDC | 0.003289 USDC | 0.004039 USDC (0.0037 €) | — | 0.35 | 0.126 (n=407) | REJECTED | below_safety_margin(4039<23012), p_lower_below_threshold(0.13<0.75) |
| 68739623 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH→[aerodrome]→cbBTC | 0.000301 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0026 €) | 0.000000 cbBTC | 1.99 | 0.369 (n=173) | REJECTED | p_lower_below_threshold(0.37<0.75) |
| 68739623 | WETH→[aerodrome]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.011112 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0024 €) | — | 1.63 | 0.369 (n=173) | REJECTED | below_safety_margin(1809278112826<2222482673675), p_lower_below_threshold(0.37<0.75) |
| 68739623 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→cbBTC→[pancakeswap_v3]→USDC | 15.037798 USDC | 0.006771 USDC | 0.000000 USDC | 0.004200 USDC | 0.002571 USDC (0.0024 €) | — | 1.71 | 0.369 (n=173) | REJECTED | below_safety_margin(2571<3007), p_lower_below_threshold(0.37<0.75) |
| 68739623 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 37.032743 USDC | 0.006336 USDC | 0.000000 USDC | 0.004402 USDC | 0.001934 USDC (0.0018 €) | — | 0.52 | 0.293 (n=1767) | REJECTED | below_safety_margin(1934<7406), p_lower_below_threshold(0.29<0.75) |
| 68739623 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.000776 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0017 €) | — | 0.52 | 0.293 (n=1767) | REJECTED | below_safety_margin(4<15), p_lower_below_threshold(0.29<0.75) |
| 68739623 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.021606 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0017 €) | — | 0.59 | 0.293 (n=1767) | REJECTED | below_safety_margin(1268687361941<4321260012982), p_lower_below_threshold(0.29<0.75) |
| 68739623 | WETH→[aerodrome]→cbBTC→[pancakeswap_v3]→WETH | 0.009524 WETH | 0.000003 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0016 €) | — | 1.21 | 0.110 (n=33) | REJECTED | below_safety_margin(1155504866657<1904754870354), p_lower_below_threshold(0.11<0.75) |
| 68739623 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→cbBTC | 0.000301 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0013 €) | — | 1.00 | 0.110 (n=33) | REJECTED | below_safety_margin(3<6), p_lower_below_threshold(0.11<0.75) |
| 68739623 | WETH→[aerodrome]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.003055 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0005 €) | — | 1.19 | 0.369 (n=173) | REJECTED | below_safety_margin(363984855452<611074930226), p_lower_below_threshold(0.37<0.75) |
| 68739623 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH→[aerodrome]→cbBTC | 0.000102 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 0.98 | 0.369 (n=173) | REJECTED | below_safety_margin(1<2), p_lower_below_threshold(0.37<0.75) |
| 68739623 | cbBTC→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH→[aerodrome]→cbBTC | 0.000177 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 0.57 | 0.369 (n=173) | REJECTED | below_safety_margin(1<3), p_lower_below_threshold(0.37<0.75) |
| 68739623 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[aerodrome]→cbBTC | 0.000188 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 0.53 | 0.369 (n=173) | REJECTED | below_safety_margin(1<3), p_lower_below_threshold(0.37<0.75) |
| 68739623 | USDC→[sushiswap_v3]→WETH→[aerodrome]→cbBTC→[pancakeswap_v3]→USDC | 9.320001 USDC | 0.004655 USDC | 0.000000 USDC | 0.004200 USDC | 0.000455 USDC (0.0004 €) | — | 0.49 | 0.369 (n=173) | REJECTED | below_safety_margin(455<1864), p_lower_below_threshold(0.37<0.75) |
| 68739623 | WETH→[aerodrome]→cbBTC→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH | 0.006395 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0004 €) | — | 0.48 | 0.369 (n=173) | REJECTED | below_safety_margin(307448232371<1279087589326), p_lower_below_threshold(0.37<0.75) |
| 68769520 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 6.346333 USDC | 0.004659 USDC | 0.000000 USDC | 0.004352 USDC | 0.000307 USDC (0.0003 €) | — | 0.48 | 0.293 (n=1767) | REJECTED | below_safety_margin(307<1269), p_lower_below_threshold(0.29<0.75) |
| 68769540 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 6.346333 USDC | 0.004659 USDC | 0.000000 USDC | 0.004352 USDC | 0.000307 USDC (0.0003 €) | — | 0.48 | 0.293 (n=1767) | REJECTED | below_safety_margin(307<1269), p_lower_below_threshold(0.29<0.75) |
| 68769520 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.004389 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0003 €) | — | 0.46 | 0.293 (n=1767) | REJECTED | below_safety_margin(203333921963<877886441784), p_lower_below_threshold(0.29<0.75) |
| 68769540 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.004389 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0003 €) | — | 0.46 | 0.293 (n=1767) | REJECTED | below_safety_margin(203042615057<877886441234), p_lower_below_threshold(0.29<0.75) |
| 68769541 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 6.313656 USDC | 0.004638 USDC | 0.000000 USDC | 0.004352 USDC | 0.000286 USDC (0.0003 €) | — | 0.45 | 0.293 (n=1767) | REJECTED | below_safety_margin(286<1262), p_lower_below_threshold(0.29<0.75) |
| 68769542 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 6.313656 USDC | 0.004638 USDC | 0.000000 USDC | 0.004352 USDC | 0.000286 USDC (0.0003 €) | — | 0.45 | 0.293 (n=1767) | REJECTED | below_safety_margin(286<1262), p_lower_below_threshold(0.29<0.75) |
| 68769543 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 6.313656 USDC | 0.004638 USDC | 0.000000 USDC | 0.004352 USDC | 0.000286 USDC (0.0003 €) | — | 0.45 | 0.293 (n=1767) | REJECTED | below_safety_margin(286<1262), p_lower_below_threshold(0.29<0.75) |
| 68769544 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 6.313656 USDC | 0.004638 USDC | 0.000000 USDC | 0.004352 USDC | 0.000286 USDC (0.0003 €) | — | 0.45 | 0.293 (n=1767) | REJECTED | below_safety_margin(286<1262), p_lower_below_threshold(0.29<0.75) |
| 68769545 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 6.313656 USDC | 0.004638 USDC | 0.000000 USDC | 0.004352 USDC | 0.000286 USDC (0.0003 €) | — | 0.45 | 0.293 (n=1767) | REJECTED | below_safety_margin(286<1262), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9228 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
