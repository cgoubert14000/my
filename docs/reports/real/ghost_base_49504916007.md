# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-15T13:06:39+00:00 ; durée 222.23 min ; blocs 70681433 → 70748100 (23992 vus)

## Connexion
- Requêtes RPC : 205395 ; erreurs : 35 ; latence p50/p95 : 84.9/786.6 ms
- Rafraîchissements d'état : 23992 ; âge des données au dernier bloc : 4.83 s ; changements de frais LP observés (pools à frais dynamiques) : 9644
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 2960 ; cycles déclenchés par événement : 812 ; avance médiane sur le rafraîchissement multicall : 113 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,402.00 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 372 pools, 223 jetons, 10630 routes
- Par DEX : uniswap_v3 108, aerodrome 149, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3500 (énumérés 228, par paires 0), mesurés 374, sous le plancher de 10000.0 $ : 2 → gardés 372 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1371.686997, 'cbBTC': 44602.914816, 'AERO': 0.317281}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,624,614 | 1,401.995547 | 70748101 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,286,496 | 0.030545 | 70748101 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 5,951,793 | 63.797737 | 70748101 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,940,537 | 0.030586 | 70748101 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,236,924 | 0.000022 | 70748101 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,973,152 | 1,402.292355 | 70748101 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,837,058 | 0.030558 | 70748101 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,414,833 | 0.999099 | 70748101 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,354,142 | 1,402.371463 | 70748101 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,325,577 | 3.036828 | 70748101 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,133,492 | 40,399.196639 | 70748101 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,711,091 | 1,402.337037 | 70748101 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,578,597 | 0.000022 | 70748101 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,304,453 | 1,169,778.853415 | 70748101 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,246,631 | 0.030582 | 70748101 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,110,768 | 63.687074 | 70748101 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,073,003 | 15.726417 | 70748101 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | USDC/VVV | 3000 | 1,068,815 | 0.045835 | 70748101 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,044,036 | 89.147293 | 70748101 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,022,859 | 1,402.078887 | 70748101 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 990,027 | 0.000000 | 70748101 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 472 | 972,851 | 0.000022 | 70748101 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 921,491 | 0.005901 | 70748101 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 866,271 | 0.866237 | 70748101 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 838,193 | 458.170121 | 70748101 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 794,237 | 4,260.829915 | 70748101 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 775,140 | 14,991.616860 | 70748101 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4660 | 772,143 | 23.721945 | 70748101 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 722,820 | 32,711,220.656910 | 70748101 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 692,074 | 0.000000 | 70748101 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 679,479 | 0.000022 | 70748101 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 644,333 | 83.955829 | 70748101 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 643,611 | 552,767.514394 | 70748101 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 628,724 | 0.102902 | 70748101 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 615,910 | 22,424,585.395471 | 70748101 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 608,525 | 0.034108 | 70748101 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 604,585 | 0.010275 | 70748101 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 594,032 | 0.001612 | 70748101 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 545,726 | 1,068.030509 | 70748101 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 481,695 | 0.284695 | 70748101 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 474,380 | 4,210,885.591473 | 70748101 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 474,209 | 0.799459 | 70748101 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | CRV/cbBTC | 3000 | 459,979 | 0.000003 | 70748101 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 450,790 | 0.025171 | 70748101 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 410,914 | 4,290.114897 | 70748101 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 410,002 | 1,402.152262 | 70748101 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 400,877 | 550,807.815836 | 70748101 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/USDC | 3000 | 358,211 | 1,406.570868 | 70748101 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 352,872 | 359.470751 | 70748101 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 332,079 | 2.203895 | 70748101 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 327,409 | 0.000007 | 70748101 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 316,409 | 1.001880 | 70748101 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 310,006 | 0.039962 | 70748101 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 296,273 | 1.391627 | 70748101 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 286,998 | 0.030547 | 70748101 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | WETH/SPX | 10000 | 285,652 | 5,892.302358 | 70748101 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 268,837 | 3,015,033.046562 | 70748101 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/USDC | 100 | 258,323 | 1,402.278517 | 70748101 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/TALNT | 3000 | 257,451 | 31.104635 | 70748101 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | WETH/VVV | 8460 | 257,327 | 63.787300 | 70748101 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 24803 ; routes examinées : 263655890 ; candidats optimisés : 97163 ; net attendu > 0 : 50 ; dernier cycle 1401.6 ms
- Rejets (moteur) : {'spread_below_threshold': 255492509, 'liquidity_below_min': 4834975, 'unquotable': 484092, 'negative_expected_net': 97113, 'borrow_bound_too_small': 25304, 'cycle_budget_exhausted': 13184}
- Enregistrements de la session : 13633 ; net attendu > 0 : 50 ; simulés (eth_call de la vraie tx) : 3 (ok 3, échec 0) ; étiquettes ghost N+1 : 0/3 positives
- Décisions : {'REJECTED': 13633} ; motifs de rejet : {'below_safety_margin': 42, 'negative_expected_net': 13583, 'p_lower_below_threshold': 50}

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
