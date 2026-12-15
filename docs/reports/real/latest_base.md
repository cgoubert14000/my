# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-15T18:11:48+00:00 ; durée 182.42 min ; blocs 70784899 → 70839650 (11106 vus)

## Connexion
- Requêtes RPC : 107481 ; erreurs : 0 ; latence p50/p95 : 265.5/1,014.2 ms
- Rafraîchissements d'état : 11106 ; âge des données au dernier bloc : 3.88 s ; changements de frais LP observés (pools à frais dynamiques) : 8522
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 20773 ; cycles déclenchés par événement : 6268 ; avance médiane sur le rafraîchissement multicall : 351 ms
- Gaz : base fee 0.006626 gwei ; prix ETH (pool le plus profond) : 1,415.38 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 371 pools, 222 jetons, 10674 routes
- Par DEX : uniswap_v3 109, aerodrome 147, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 125 (rejetés 2) → 530 jetons ; pools candidats 3486 (énumérés 226, par paires 0), mesurés 373, sous le plancher de 10000.0 $ : 2 → gardés 371 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1381.158723, 'cbBTC': 44919.30052, 'AERO': 0.316317}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,533,768 | 1,415.381803 | 70839650 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,321,205 | 0.031033 | 70839650 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,102,784 | 61.844197 | 70839650 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,962,057 | 0.030977 | 70839650 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,240,451 | 0.000022 | 70839650 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,008,691 | 1,412.591616 | 70839650 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,839,921 | 0.031046 | 70839650 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,398,234 | 1.000001 | 70839650 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,381,043 | 1,413.098134 | 70839650 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,314,020 | 3.067239 | 70839650 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,152,183 | 40,462.266942 | 70839650 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 247 | 1,728,035 | 1,412.775188 | 70839650 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,551,112 | 0.000022 | 70839650 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,064 | 0.867192 | 70839650 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,317,010 | 1,169,596.805655 | 70839650 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2575 | 1,248,217 | 0.030989 | 70839650 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,115,592 | 61.917200 | 70839650 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,101,078 | 0.043490 | 70839650 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,062,505 | 16.139032 | 70839650 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,043,870 | 89.175696 | 70839650 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,027,756 | 1,415.512608 | 70839650 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,004,150 | 0.000000 | 70839650 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 460 | 968,508 | 0.000022 | 70839650 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 944,142 | 0.006006 | 70839650 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 846,844 | 456.807299 | 70839650 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 791,153 | 4,340.178931 | 70839650 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 776,599 | 14,735.415596 | 70839650 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4870 | 736,624 | 25.346240 | 70839650 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 731,866 | 32,440,848.221985 | 70839650 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 705,658 | 0.000000 | 70839650 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 675,662 | 0.000022 | 70839650 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 648,779 | 555,213.305935 | 70839650 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 626,408 | 0.102164 | 70839650 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | USDC/NOCK | 3000 | 622,413 | 89.973360 | 70839650 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/TOSHI | 10000 | 619,383 | 22,575,396.575047 | 70839650 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 607,915 | 0.034055 | 70839650 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 596,141 | 0.010001 | 70839650 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 592,869 | 0.001627 | 70839650 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 544,373 | 1,094.200642 | 70839650 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 485,299 | 4,101,570.675465 | 70839650 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 482,274 | 0.285371 | 70839650 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 478,737 | 0.799459 | 70839650 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | CRV/cbBTC | 3000 | 457,063 | 0.000003 | 70839650 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 451,621 | 0.025235 | 70839650 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 410,818 | 4,315.325998 | 70839650 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 407,776 | 1,412.391997 | 70839650 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4046 | 403,831 | 559,041.718582 | 70839650 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/USDC | 3000 | 359,830 | 1,416.318773 | 70839650 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 353,609 | 359.861451 | 70839650 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 324,907 | 0.000007 | 70839650 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 320,949 | 2.275011 | 70839650 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/USDT | 100 | 316,372 | 1.002089 | 70839650 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 313,696 | 0.040919 | 70839650 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,543 | 1.365429 | 70839650 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 287,822 | 5,915.143436 | 70839650 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 286,791 | 0.031035 | 70839650 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | WETH/DEGEN | 3000 | 270,708 | 3,029,978.369678 | 70839650 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8502 | 264,879 | 61.842242 | 70839650 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/USDC | 100 | 260,055 | 1,412.982188 | 70839650 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/TALNT | 3000 | 257,540 | 31.083112 | 70839650 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 17373 ; routes examinées : 185439402 ; candidats optimisés : 82996 ; net attendu > 0 : 28 ; dernier cycle 1238.4 ms
- Rejets (moteur) : {'spread_below_threshold': 180348412, 'liquidity_below_min': 2976142, 'unquotable': 382206, 'negative_expected_net': 82968, 'borrow_bound_too_small': 18374, 'cycle_budget_exhausted': 1639}
- Enregistrements de la session : 7977 ; net attendu > 0 : 28 ; simulés (eth_call de la vraie tx) : 1 (ok 0, échec 1) ; étiquettes ghost N+1 : 0/1 positives
- Décisions : {'REJECTED': 7977} ; motifs de rejet : {'below_safety_margin': 27, 'negative_expected_net': 7949, 'p_lower_below_threshold': 16, 'reliability_not_demonstrated': 12, 'simulation_failed': 1}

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
| 70838265 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.001951 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0034 €) | — | 0.41 | 0.148 (n=63) | REJECTED | below_safety_margin(8<39), p_lower_below_threshold(0.15<0.75) |
| 70838265 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 90.847882 USDC | 0.009298 USDC | 0.000000 USDC | 0.005751 USDC | 0.003547 USDC (0.0033 €) | — | 0.39 | 0.148 (n=63) | REJECTED | below_safety_margin(3547<18169), p_lower_below_threshold(0.15<0.75) |
| 70838265 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.069132 WETH | 0.000007 WETH | 0.000000 WETH | 0.000004 WETH | 0.000002 WETH (0.0032 €) | — | 0.35 | 0.148 (n=63) | REJECTED | below_safety_margin(2443505302500<13826423861618), p_lower_below_threshold(0.15<0.75) |
| 70837937 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 8.190664 USDC | 0.008186 USDC | 0.000000 USDC | 0.004813 USDC | 0.003373 USDC (0.0031 €) | — | 4.12 | 0.243 (n=1400) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.24<0.75) |
| 70796849 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 40.298958 USDC | 0.007162 USDC | 0.000000 USDC | 0.004238 USDC | 0.002924 USDC (0.0027 €) | — | 0.73 | 0.294 (n=1776) | REJECTED | below_safety_margin(2924<8059), p_lower_below_threshold(0.29<0.75) |
| 70796850 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 40.298958 USDC | 0.007162 USDC | 0.000000 USDC | 0.004238 USDC | 0.002924 USDC (0.0027 €) | — | 0.73 | 0.294 (n=1776) | REJECTED | below_safety_margin(2924<8059), p_lower_below_threshold(0.29<0.75) |
| 70796849 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.029141 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0027 €) | — | 0.72 | 0.294 (n=1776) | REJECTED | below_safety_margin(2101271722740<5828150866686), p_lower_below_threshold(0.29<0.75) |
| 70796850 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.029141 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0027 €) | — | 0.72 | 0.294 (n=1776) | REJECTED | below_safety_margin(2101271722740<5828150866686), p_lower_below_threshold(0.29<0.75) |
| 70796849 | USDC→[sushiswap_v3]→WETH→[uniswap_v3]→USDC | 39.055277 USDC | 0.004077 USDC | 0.000000 USDC | 0.003382 USDC | 0.000695 USDC (0.0006 €) | — | 0.18 | 0.105 (n=137) | REJECTED | below_safety_margin(695<7811), p_lower_below_threshold(0.10<0.75) |

## Fiabilité et décision
- Observations ghost : 9306 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
