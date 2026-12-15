# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-15T13:34:00+00:00 ; durée 249.57 min ; blocs 70681433 → 70756298 (25812 vus)

## Connexion
- Requêtes RPC : 226994 ; erreurs : 35 ; latence p50/p95 : 182.5/856.3 ms
- Rafraîchissements d'état : 25812 ; âge des données au dernier bloc : 5.59 s ; changements de frais LP observés (pools à frais dynamiques) : 10989
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 3983 ; cycles déclenchés par événement : 1037 ; avance médiane sur le rafraîchissement multicall : 131 ms
- Gaz : base fee 0.005352 gwei ; prix ETH (pool le plus profond) : 1,398.21 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 372 pools, 223 jetons, 10630 routes
- Par DEX : uniswap_v3 108, aerodrome 149, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3500 (énumérés 228, par paires 0), mesurés 374, sous le plancher de 10000.0 $ : 2 → gardés 372 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1371.686997, 'cbBTC': 44602.914816, 'AERO': 0.317281}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,479,552 | 1,398.213871 | 70756319 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,244,902 | 0.030558 | 70756319 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 5,936,891 | 63.772981 | 70756319 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,923,057 | 0.030586 | 70756319 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,225,700 | 0.000022 | 70756319 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,963,822 | 1,397.688790 | 70756319 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,828,812 | 0.030553 | 70756319 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,407,263 | 0.999098 | 70756319 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,348,470 | 1,398.301847 | 70756319 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,296,092 | 3.115324 | 70756319 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,127,581 | 40,405.116939 | 70756319 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 193 | 1,707,099 | 1,398.071649 | 70756319 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,574,882 | 0.000022 | 70756319 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,300,939 | 1,169,770.280118 | 70756319 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,242,994 | 0.030582 | 70756319 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,098,205 | 63.687074 | 70756319 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,074,923 | 15.653085 | 70756319 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | USDC/VVV | 3000 | 1,066,941 | 0.045678 | 70756319 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,043,853 | 89.178577 | 70756319 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,021,480 | 1,397.936384 | 70756319 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 987,354 | 0.000000 | 70756319 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 448 | 970,198 | 0.000022 | 70756319 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 916,317 | 0.005881 | 70756319 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 866,271 | 0.866237 | 70756319 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 835,578 | 459.027839 | 70756319 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 779,126 | 4,337.123996 | 70756319 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | USDC/SAPIEN | 4665 | 774,361 | 23.630469 | 70756319 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 772,231 | 15,010.542410 | 70756319 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 721,622 | 32,614,732.799728 | 70756319 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 690,503 | 0.000000 | 70756319 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 677,534 | 0.000022 | 70756319 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 642,634 | 84.400283 | 70756319 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 640,109 | 557,205.214192 | 70756319 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 634,333 | 0.104673 | 70756319 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 614,249 | 22,424,585.395471 | 70756319 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 608,790 | 0.034131 | 70756319 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 608,753 | 0.010416 | 70756319 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 593,290 | 0.001618 | 70756319 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 542,604 | 1,074.904894 | 70756319 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 481,702 | 0.284704 | 70756319 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 476,935 | 4,143,644.973776 | 70756319 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 472,930 | 0.799459 | 70756319 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | CRV/cbBTC | 3000 | 458,537 | 0.000003 | 70756319 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 449,865 | 0.025096 | 70756319 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 408,994 | 1,397.652143 | 70756319 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 405,160 | 4,307.428481 | 70756319 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4076 | 398,139 | 561,450.993191 | 70756319 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/USDC | 3000 | 357,727 | 1,399.561196 | 70756319 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 351,614 | 359.470751 | 70756319 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 327,172 | 2.204599 | 70756319 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 322,324 | 0.000007 | 70756319 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 316,399 | 1.001940 | 70756319 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 309,643 | 0.039868 | 70756319 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 296,273 | 1.391627 | 70756319 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 286,161 | 0.030560 | 70756319 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | WETH/SPX | 10000 | 283,235 | 5,960.991713 | 70756319 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 268,448 | 3,007,820.757966 | 70756319 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/USDC | 100 | 257,761 | 1,398.191897 | 70756319 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/TALNT | 3000 | 257,451 | 31.104635 | 70756319 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | WETH/VVV | 8409 | 256,677 | 63.787300 | 70756319 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 26848 ; routes examinées : 285394240 ; candidats optimisés : 109666 ; net attendu > 0 : 50 ; dernier cycle 1611.2 ms
- Rejets (moteur) : {'spread_below_threshold': 276747851, 'liquidity_below_min': 5130808, 'unquotable': 529082, 'negative_expected_net': 109616, 'borrow_bound_too_small': 27349, 'cycle_budget_exhausted': 14276}
- Enregistrements de la session : 13713 ; net attendu > 0 : 50 ; simulés (eth_call de la vraie tx) : 3 (ok 3, échec 0) ; étiquettes ghost N+1 : 0/3 positives
- Décisions : {'REJECTED': 13713} ; motifs de rejet : {'below_safety_margin': 42, 'negative_expected_net': 13663, 'p_lower_below_threshold': 50}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 70710382 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 66.694095 USDC | 0.023214 USDC | 0.000000 USDC | 0.004247 USDC | 0.018967 USDC (0.0174 €) | — | 2.84 | 0.375 (n=689) | REJECTED | p_lower_below_threshold(0.38<0.75) |
| 70710382 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.047937 WETH | 0.000017 WETH | 0.000000 WETH | 0.000003 WETH | 0.000014 WETH (0.0174 €) | 0.000014 WETH | 2.85 | 0.375 (n=689) | REJECTED | p_lower_below_threshold(0.38<0.75) |
| 70710382 | USDC→[pancakeswap_v3]→USDT→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 64.044418 USDC | 0.021908 USDC | 0.000000 USDC | 0.004247 USDC | 0.017661 USDC (0.0162 €) | — | 2.76 | 0.294 (n=1775) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 70710382 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→USDT→[uniswap_v3]→WETH | 0.046237 WETH | 0.000016 WETH | 0.000000 WETH | 0.000003 WETH | 0.000013 WETH (0.0162 €) | 0.000013 WETH | 2.75 | 0.294 (n=1775) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 70710382 | USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 61.513836 USDC | 0.019878 USDC | 0.000000 USDC | 0.004247 USDC | 0.015631 USDC (0.0144 €) | — | 2.54 | 0.375 (n=689) | REJECTED | p_lower_below_threshold(0.38<0.75) |
| 70710382 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH | 0.044461 WETH | 0.000014 WETH | 0.000000 WETH | 0.000003 WETH | 0.000011 WETH (0.0143 €) | 0.000011 WETH | 2.53 | 0.375 (n=689) | REJECTED | p_lower_below_threshold(0.38<0.75) |
| 70710382 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 57.434671 USDC | 0.015091 USDC | 0.000000 USDC | 0.004247 USDC | 0.010844 USDC (0.0100 €) | — | 1.89 | 0.294 (n=1775) | REJECTED | below_safety_margin(10844<11486), p_lower_below_threshold(0.29<0.75) |
| 70710382 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.041584 WETH | 0.000011 WETH | 0.000000 WETH | 0.000003 WETH | 0.000008 WETH (0.0099 €) | — | 1.88 | 0.294 (n=1775) | REJECTED | below_safety_margin(7803248046815<8316761995084), p_lower_below_threshold(0.29<0.75) |
| 70710382 | USDC→[pancakeswap_v3]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 54.848625 USDC | 0.014011 USDC | 0.000000 USDC | 0.004247 USDC | 0.009764 USDC (0.0090 €) | — | 1.78 | 0.294 (n=1775) | REJECTED | below_safety_margin(9764<10969), p_lower_below_threshold(0.29<0.75) |
| 70710382 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→USDT→[uniswap_v3]→WETH | 0.039612 WETH | 0.000010 WETH | 0.000000 WETH | 0.000003 WETH | 0.000007 WETH (0.0089 €) | — | 1.77 | 0.294 (n=1775) | REJECTED | below_safety_margin(7024896904897<7922392254100), p_lower_below_threshold(0.29<0.75) |
| 70710382 | USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 51.683200 USDC | 0.012240 USDC | 0.000000 USDC | 0.004247 USDC | 0.007993 USDC (0.0074 €) | — | 1.55 | 0.294 (n=1775) | REJECTED | below_safety_margin(7993<10336), p_lower_below_threshold(0.29<0.75) |
| 70710382 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH | 0.037632 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0073 €) | — | 1.53 | 0.294 (n=1775) | REJECTED | below_safety_margin(5749647710456<7526463704747), p_lower_below_threshold(0.29<0.75) |
| 70710382 | USDC→[aerodrome_slipstream]→TIG→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 23.194060 USDC | 0.011174 USDC | 0.000000 USDC | 0.004247 USDC | 0.006927 USDC (0.0064 €) | — | 2.99 | 0.375 (n=689) | REJECTED | p_lower_below_threshold(0.38<0.75) |
| 70710382 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→TIG→[uniswap_v3]→WETH | 0.016780 WETH | 0.000008 WETH | 0.000000 WETH | 0.000003 WETH | 0.000005 WETH (0.0063 €) | — | 2.97 | 0.375 (n=689) | REJECTED | p_lower_below_threshold(0.38<0.75) |
| 70710382 | USDC→[aerodrome]→AERO→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 64.511895 USDC | 0.009202 USDC | 0.000000 USDC | 0.004052 USDC | 0.005150 USDC (0.0047 €) | — | 0.80 | 0.287 (n=257) | REJECTED | below_safety_margin(5150<12902), p_lower_below_threshold(0.29<0.75) |
| 70710382 | WETH→[uniswap_v3]→USDC→[aerodrome]→AERO→[uniswap_v3]→WETH | 0.045998 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0047 €) | — | 0.80 | 0.287 (n=257) | REJECTED | below_safety_margin(3700741585140<9199676441946), p_lower_below_threshold(0.29<0.75) |
| 70710382 | USDC→[aerodrome_slipstream]→TIG→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 19.526648 USDC | 0.007777 USDC | 0.000000 USDC | 0.004247 USDC | 0.003530 USDC (0.0032 €) | — | 1.81 | 0.294 (n=1775) | REJECTED | below_safety_margin(3530<3905), p_lower_below_threshold(0.29<0.75) |
| 70710382 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→TIG→[uniswap_v3]→WETH | 0.014248 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0032 €) | — | 1.78 | 0.294 (n=1775) | REJECTED | below_safety_margin(2534497941929<2849502152730), p_lower_below_threshold(0.29<0.75) |
| 70710383 | USDC→[aerodrome_slipstream]→TIG→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 19.145548 USDC | 0.007521 USDC | 0.000000 USDC | 0.004249 USDC | 0.003272 USDC (0.0030 €) | — | 1.71 | 0.294 (n=1776) | REJECTED | below_safety_margin(3272<3829), p_lower_below_threshold(0.29<0.75) |
| 70710384 | USDC→[aerodrome_slipstream]→TIG→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 19.145548 USDC | 0.007521 USDC | 0.000000 USDC | 0.004251 USDC | 0.003270 USDC (0.0030 €) | — | 1.71 | 0.294 (n=1776) | REJECTED | below_safety_margin(3270<3829), p_lower_below_threshold(0.29<0.75) |
| 70710383 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→TIG→[uniswap_v3]→WETH | 0.013752 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0030 €) | — | 1.71 | 0.294 (n=1776) | REJECTED | below_safety_margin(2347678617618<2750301810630), p_lower_below_threshold(0.29<0.75) |
| 70710384 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→TIG→[uniswap_v3]→WETH | 0.013752 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0030 €) | — | 1.71 | 0.294 (n=1776) | REJECTED | below_safety_margin(2346558059858<2750301810630), p_lower_below_threshold(0.29<0.75) |
| 70710386 | USDC→[aerodrome_slipstream]→TIG→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 17.681099 USDC | 0.006407 USDC | 0.000000 USDC | 0.004246 USDC | 0.002161 USDC (0.0020 €) | — | 1.22 | 0.294 (n=1776) | REJECTED | below_safety_margin(2161<3536), p_lower_below_threshold(0.29<0.75) |
| 70710385 | USDC→[aerodrome_slipstream]→TIG→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 17.681099 USDC | 0.006407 USDC | 0.000000 USDC | 0.004248 USDC | 0.002159 USDC (0.0020 €) | — | 1.22 | 0.294 (n=1776) | REJECTED | below_safety_margin(2159<3536), p_lower_below_threshold(0.29<0.75) |
| 70710386 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→TIG→[uniswap_v3]→WETH | 0.012765 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0020 €) | — | 1.21 | 0.294 (n=1776) | REJECTED | below_safety_margin(1548802855464<2553003777333), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9305 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
