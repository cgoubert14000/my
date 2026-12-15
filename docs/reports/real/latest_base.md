# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-15T16:34:25+00:00 ; durée 85.03 min ; blocs 70784899 → 70810424 (4889 vus)

## Connexion
- Requêtes RPC : 48193 ; erreurs : 0 ; latence p50/p95 : 408.5/1,055.6 ms
- Rafraîchissements d'état : 4889 ; âge des données au dernier bloc : 5.08 s ; changements de frais LP observés (pools à frais dynamiques) : 4565
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 11828 ; cycles déclenchés par événement : 3278 ; avance médiane sur le rafraîchissement multicall : 429 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,385.15 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 371 pools, 222 jetons, 10674 routes
- Par DEX : uniswap_v3 109, aerodrome 147, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 125 (rejetés 2) → 530 jetons ; pools candidats 3486 (énumérés 226, par paires 0), mesurés 373, sous le plancher de 10000.0 $ : 2 → gardés 371 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1381.158723, 'cbBTC': 44919.30052, 'AERO': 0.316317}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,262,609 | 1,385.147403 | 70810424 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,936,118 | 0.030845 | 70810424 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 5,961,813 | 62.064460 | 70810424 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,853,258 | 0.030776 | 70810424 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,202,840 | 0.000022 | 70810424 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,932,781 | 1,383.649099 | 70810424 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,789,546 | 0.030833 | 70810424 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,362,575 | 0.999123 | 70810424 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,334,186 | 1,383.334056 | 70810424 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,291,328 | 3.128293 | 70810424 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,106,663 | 40,444.838686 | 70810424 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 138 | 1,693,214 | 1,383.194567 | 70810424 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,532,229 | 0.000022 | 70810424 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,360,038 | 0.867209 | 70810424 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,296,556 | 1,155,784.576085 | 70810424 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,225,584 | 0.030789 | 70810424 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,089,055 | 62.004414 | 70810424 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,081,249 | 0.045211 | 70810424 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,054,363 | 16.472352 | 70810424 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,043,849 | 89.179341 | 70810424 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,016,698 | 1,385.080681 | 70810424 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 987,823 | 0.000000 | 70810424 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 955,303 | 0.000022 | 70810424 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 926,435 | 0.006025 | 70810424 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 830,065 | 453.579379 | 70810424 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 774,980 | 4,326.000122 | 70810424 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 764,942 | 14,706.867196 | 70810424 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4535 | 748,930 | 24.767853 | 70810424 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 718,270 | 32,178,616.612673 | 70810424 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 687,647 | 0.000000 | 70810424 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 665,970 | 0.000022 | 70810424 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 637,911 | 85.654843 | 70810424 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 635,533 | 553,662.131801 | 70810424 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 633,443 | 0.104382 | 70810424 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 608,531 | 22,423,136.355904 | 70810424 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 607,640 | 0.034031 | 70810424 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 601,935 | 0.010190 | 70810424 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 582,719 | 0.001621 | 70810424 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 534,534 | 1,087.381088 | 70810424 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 481,702 | 0.284704 | 70810424 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 475,454 | 4,092,528.171358 | 70810424 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 468,510 | 0.799459 | 70810424 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | CRV/cbBTC | 3000 | 450,027 | 0.000003 | 70810424 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 448,448 | 0.024981 | 70810424 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 402,420 | 4,315.325998 | 70810424 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 399,783 | 1,382.831743 | 70810424 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4067 | 395,774 | 556,132.276267 | 70810424 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/USDC | 3000 | 355,966 | 1,385.347108 | 70810424 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 346,142 | 359.861450 | 70810424 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 319,139 | 0.000007 | 70810424 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 316,380 | 1.002059 | 70810424 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/cbZEC | 10000 | 313,794 | 2.281044 | 70810424 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 310,401 | 0.040063 | 70810424 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 296,273 | 1.391627 | 70810424 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 281,885 | 0.030841 | 70810424 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | WETH/SPX | 10000 | 281,674 | 5,915.143436 | 70810424 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 267,368 | 2,978,025.502127 | 70810424 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8478 | 257,877 | 62.070243 | 70810424 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 257,372 | 31.123755 | 70810424 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| uniswap_v3 | WETH/USDC | 100 | 255,492 | 1,383.570826 | 70810424 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |

## Recherche d'opportunités
- Cycles : 8166 ; routes examinées : 87163884 ; candidats optimisés : 31190 ; net attendu > 0 : 24 ; dernier cycle 137.7 ms
- Rejets (moteur) : {'spread_below_threshold': 84855107, 'liquidity_below_min': 1353731, 'unquotable': 179652, 'negative_expected_net': 31166, 'borrow_bound_too_small': 8172, 'cycle_budget_exhausted': 248}
- Enregistrements de la session : 687 ; net attendu > 0 : 24 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 687} ; motifs de rejet : {'below_safety_margin': 24, 'negative_expected_net': 663, 'p_lower_below_threshold': 12, 'reliability_not_demonstrated': 12}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 70796849 | USDC→[uniswap_v2]→WETH→[pancakeswap_v3]→USDC | 87.561011 USDC | 0.017603 USDC | 0.000000 USDC | 0.002741 USDC | 0.014862 USDC (0.0137 €) | — | 1.70 | 0.156 (n=2) | REJECTED | below_safety_margin(14862<17512), reliability_not_demonstrated |
| 70796850 | USDC→[uniswap_v2]→WETH→[pancakeswap_v3]→USDC | 87.561011 USDC | 0.017603 USDC | 0.000000 USDC | 0.002741 USDC | 0.014862 USDC (0.0137 €) | — | 1.70 | 0.156 (n=2) | REJECTED | below_safety_margin(14862<17512), reliability_not_demonstrated |
| 70796849 | WETH→[pancakeswap_v3]→USDC→[uniswap_v2]→WETH | 0.063831 WETH | 0.000013 WETH | 0.000000 WETH | 0.000002 WETH | 0.000011 WETH (0.0136 €) | — | 1.68 | 0.156 (n=2) | REJECTED | below_safety_margin(10724624035449<12766117512209), reliability_not_demonstrated |
| 70796850 | WETH→[pancakeswap_v3]→USDC→[uniswap_v2]→WETH | 0.063831 WETH | 0.000013 WETH | 0.000000 WETH | 0.000002 WETH | 0.000011 WETH (0.0136 €) | — | 1.68 | 0.156 (n=2) | REJECTED | below_safety_margin(10724624035449<12766117512209), reliability_not_demonstrated |
| 70796849 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→USDC | 66.945812 USDC | 0.010734 USDC | 0.000000 USDC | 0.003172 USDC | 0.007562 USDC (0.0070 €) | — | 1.13 | 0.125 (n=410) | REJECTED | below_safety_margin(7562<13389), p_lower_below_threshold(0.13<0.75) |
| 70796850 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→USDC | 66.945812 USDC | 0.010734 USDC | 0.000000 USDC | 0.003172 USDC | 0.007562 USDC (0.0070 €) | — | 1.13 | 0.125 (n=410) | REJECTED | below_safety_margin(7562<13389), p_lower_below_threshold(0.13<0.75) |
| 70796849 | WETH→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH | 0.048551 WETH | 0.000008 WETH | 0.000000 WETH | 0.000002 WETH | 0.000005 WETH (0.0069 €) | — | 1.12 | 0.125 (n=410) | REJECTED | below_safety_margin(5452833173884<9710110239454), p_lower_below_threshold(0.13<0.75) |
| 70796850 | WETH→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH | 0.048551 WETH | 0.000008 WETH | 0.000000 WETH | 0.000002 WETH | 0.000005 WETH (0.0069 €) | — | 1.12 | 0.125 (n=410) | REJECTED | below_safety_margin(5452833173884<9710110239454), p_lower_below_threshold(0.13<0.75) |
| 70796849 | USDC→[uniswap_v2]→WETH→[uniswap_v3]→USDC | 56.977802 USDC | 0.008200 USDC | 0.000000 USDC | 0.002952 USDC | 0.005248 USDC (0.0048 €) | — | 0.92 | 0.001 (n=8) | REJECTED | below_safety_margin(5248<11395), reliability_not_demonstrated |
| 70796850 | USDC→[uniswap_v2]→WETH→[uniswap_v3]→USDC | 56.977802 USDC | 0.008200 USDC | 0.000000 USDC | 0.002952 USDC | 0.005248 USDC (0.0048 €) | — | 0.92 | 0.001 (n=8) | REJECTED | below_safety_margin(5248<11395), reliability_not_demonstrated |
| 70796849 | WETH→[uniswap_v3]→USDC→[uniswap_v2]→WETH | 0.041197 WETH | 0.000006 WETH | 0.000000 WETH | 0.000002 WETH | 0.000004 WETH (0.0048 €) | — | 0.92 | 0.001 (n=8) | REJECTED | below_safety_margin(3783077249814<8239464170749), reliability_not_demonstrated |
| 70796850 | WETH→[uniswap_v3]→USDC→[uniswap_v2]→WETH | 0.041197 WETH | 0.000006 WETH | 0.000000 WETH | 0.000002 WETH | 0.000004 WETH (0.0048 €) | — | 0.92 | 0.001 (n=8) | REJECTED | below_safety_margin(3783077249814<8239464170749), reliability_not_demonstrated |
| 70796849 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 64.827930 USDC | 0.007745 USDC | 0.000000 USDC | 0.003172 USDC | 0.004573 USDC (0.0042 €) | — | 0.71 | 0.310 (n=23) | REJECTED | below_safety_margin(4573<12965), reliability_not_demonstrated |
| 70796850 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 64.827930 USDC | 0.007745 USDC | 0.000000 USDC | 0.003172 USDC | 0.004573 USDC (0.0042 €) | — | 0.71 | 0.310 (n=23) | REJECTED | below_safety_margin(4573<12965), reliability_not_demonstrated |
| 70796849 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.047151 WETH | 0.000006 WETH | 0.000000 WETH | 0.000002 WETH | 0.000003 WETH (0.0042 €) | — | 0.70 | 0.310 (n=23) | REJECTED | below_safety_margin(3294968525034<9430223880672), reliability_not_demonstrated |
| 70796850 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.047151 WETH | 0.000006 WETH | 0.000000 WETH | 0.000002 WETH | 0.000003 WETH (0.0042 €) | — | 0.70 | 0.310 (n=23) | REJECTED | below_safety_margin(3294968525034<9430223880672), reliability_not_demonstrated |
| 70796849 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 40.298958 USDC | 0.007162 USDC | 0.000000 USDC | 0.004238 USDC | 0.002924 USDC (0.0027 €) | — | 0.73 | 0.294 (n=1776) | REJECTED | below_safety_margin(2924<8059), p_lower_below_threshold(0.29<0.75) |
| 70796850 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 40.298958 USDC | 0.007162 USDC | 0.000000 USDC | 0.004238 USDC | 0.002924 USDC (0.0027 €) | — | 0.73 | 0.294 (n=1776) | REJECTED | below_safety_margin(2924<8059), p_lower_below_threshold(0.29<0.75) |
| 70796849 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.029141 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0027 €) | — | 0.72 | 0.294 (n=1776) | REJECTED | below_safety_margin(2101271722740<5828150866686), p_lower_below_threshold(0.29<0.75) |
| 70796850 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.029141 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0027 €) | — | 0.72 | 0.294 (n=1776) | REJECTED | below_safety_margin(2101271722740<5828150866686), p_lower_below_threshold(0.29<0.75) |
| 70796849 | USDC→[sushiswap_v3]→WETH→[uniswap_v3]→USDC | 39.055277 USDC | 0.004077 USDC | 0.000000 USDC | 0.003382 USDC | 0.000695 USDC (0.0006 €) | — | 0.18 | 0.105 (n=137) | REJECTED | below_safety_margin(695<7811), p_lower_below_threshold(0.10<0.75) |
| 70796850 | USDC→[sushiswap_v3]→WETH→[uniswap_v3]→USDC | 39.055277 USDC | 0.004077 USDC | 0.000000 USDC | 0.003382 USDC | 0.000695 USDC (0.0006 €) | — | 0.18 | 0.105 (n=137) | REJECTED | below_safety_margin(695<7811), p_lower_below_threshold(0.10<0.75) |
| 70796849 | WETH→[uniswap_v3]→USDC→[sushiswap_v3]→WETH | 0.028811 WETH | 0.000003 WETH | 0.000000 WETH | 0.000002 WETH | 0.000000 WETH (0.0006 €) | — | 0.17 | 0.105 (n=137) | REJECTED | below_safety_margin(494603560850<5762259728432), p_lower_below_threshold(0.10<0.75) |
| 70796850 | WETH→[uniswap_v3]→USDC→[sushiswap_v3]→WETH | 0.028811 WETH | 0.000003 WETH | 0.000000 WETH | 0.000002 WETH | 0.000000 WETH (0.0006 €) | — | 0.17 | 0.105 (n=137) | REJECTED | below_safety_margin(494603560850<5762259728432), p_lower_below_threshold(0.10<0.75) |

## Fiabilité et décision
- Observations ghost : 9305 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
