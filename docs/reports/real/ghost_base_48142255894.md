# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-09T00:40:33+00:00 ; durée 296.49 min ; blocs 67843308 → 67932245 (15684 vus)

## Connexion
- Requêtes RPC : 160194 ; erreurs : 0 ; latence p50/p95 : 509.1/1,679.4 ms
- Rafraîchissements d'état : 15684 ; âge des données au dernier bloc : 8.97 s ; changements de frais LP observés (pools à frais dynamiques) : 8356
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 20310 ; cycles déclenchés par événement : 8148 ; avance médiane sur le rafraîchissement multicall : 357 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,430.41 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 230 jetons, 11728 routes
- Par DEX : uniswap_v3 114, aerodrome 154, aerodrome_slipstream 80, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3528 (énumérés 233, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1438.120289, 'cbBTC': 47648.037347, 'AERO': 0.304358}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,184,227 | 1,430.413025 | 67932272 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,330,822 | 0.030203 | 67932272 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,635,490 | 0.030178 | 67932272 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,145,480 | 62.333473 | 67932272 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,417,071 | 0.000021 | 67932272 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,056,241 | 1,432.676441 | 67932272 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,933,329 | 0.030194 | 67932272 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,490,366 | 1.000001 | 67932272 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,479,861 | 1,432.976624 | 67932272 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,314,760 | 3.203247 | 67932272 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,151,042 | 41,370.100292 | 67932272 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 154 | 1,812,062 | 1,432.843389 | 67932272 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,575,766 | 0.000021 | 67932272 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,360,281 | 0.856118 | 67932272 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,333,466 | 1,165,275.185364 | 67932272 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,324,774 | 0.030254 | 67932272 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,146,154 | 13.306050 | 67932272 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,082,872 | 62.587383 | 67932272 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,069,678 | 0.000000 | 67932272 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 1,046,681 | 0.043562 | 67932272 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,033,491 | 90.975841 | 67932272 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,032,147 | 1,430.122408 | 67932272 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 532 | 1,029,337 | 0.000021 | 67932272 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 917,112 | 0.005699 | 67932272 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 868,215 | 425.118241 | 67932272 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 819,832 | 14,075.575340 | 67932272 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 760,024 | 4,581.211042 | 67932272 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 745,742 | 31,724,479.645447 | 67932272 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 705,341 | 0.000021 | 67932272 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 686,530 | 0.013186 | 67932272 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 676,671 | 507,229.152214 | 67932272 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| aerodrome | USDC/NOCK | 3000 | 656,870 | 80.781688 | 67932272 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 656,078 | 0.000000 | 67932272 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 649,572 | 21,977,838.093584 | 67932272 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 627,264 | 0.102772 | 67932272 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 626,118 | 0.035708 | 67932272 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 621,893 | 0.001660 | 67932272 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome_slipstream | USDC/SAPIEN | 4795 | 621,319 | 30.814330 | 67932272 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 491,490 | 1,145.231598 | 67932272 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 483,303 | 0.801173 | 67932272 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 472,954 | 4,401,033.344165 | 67932272 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 470,638 | 0.272909 | 67932272 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 455,192 | 1,436.042126 | 67932272 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 444,135 | 0.024705 | 67932272 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 434,783 | 1.001969 | 67932272 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| uniswap_v3 | CRV/cbBTC | 3000 | 427,985 | 0.000003 | 67932272 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| pancakeswap_v3 | WETH/USDC | 500 | 427,960 | 1,432.674915 | 67932272 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4046 | 427,011 | 507,324.708918 | 67932272 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/AERO | 10000 | 409,923 | 4,551.431277 | 67932272 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 357,055 | 368.755596 | 67932272 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 352,844 | 1.866621 | 67932272 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,686 | 1.349301 | 67932272 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 323,388 | 0.000007 | 67932272 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 313,646 | 0.040906 | 67932272 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 310,717 | 1.002053 | 67932272 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 300,185 | 5,554.072309 | 67932272 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 288,925 | 2,722,229.449838 | 67932272 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2724 | 282,165 | 62.362261 | 67932272 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,835 | 31.254031 | 67932272 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,757 | 0.700527 | 67932272 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 23831 ; routes examinées : 279489968 ; candidats optimisés : 269265 ; net attendu > 0 : 122 ; dernier cycle 1269.0 ms
- Rejets (moteur) : {'spread_below_threshold': 271933940, 'liquidity_below_min': 5099662, 'negative_expected_net': 269143, 'borrow_bound_too_small': 39430, 'cycle_budget_exhausted': 258}
- Enregistrements de la session : 69791 ; net attendu > 0 : 98 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 69791} ; motifs de rejet : {'below_safety_margin': 98, 'negative_expected_net': 69693, 'p_lower_below_threshold': 92, 'reliability_not_demonstrated': 6}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67918527 | WETH→[uniswap_v2]→USDC→[pancakeswap_v3]→WETH | 0.048539 WETH | 0.000007 WETH | 0.000000 WETH | 0.000002 WETH | 0.000005 WETH (0.0069 €) | — | 1.08 | 0.156 (n=2) | REJECTED | below_safety_margin(5265058432062<9707898294189), reliability_not_demonstrated |
| 67918528 | WETH→[uniswap_v2]→USDC→[pancakeswap_v3]→WETH | 0.048539 WETH | 0.000007 WETH | 0.000000 WETH | 0.000002 WETH | 0.000005 WETH (0.0069 €) | — | 1.08 | 0.156 (n=2) | REJECTED | below_safety_margin(5265058432062<9707898294189), reliability_not_demonstrated |
| 67918528 | WETH→[uniswap_v2]→USDC→[pancakeswap_v3]→WETH | 0.048539 WETH | 0.000007 WETH | 0.000000 WETH | 0.000002 WETH | 0.000005 WETH (0.0069 €) | — | 1.08 | 0.156 (n=2) | REJECTED | below_safety_margin(5265058432062<9707898294189), reliability_not_demonstrated |
| 67918527 | USDC→[pancakeswap_v3]→WETH→[uniswap_v2]→USDC | 68.659407 USDC | 0.010278 USDC | 0.000000 USDC | 0.002774 USDC | 0.007504 USDC (0.0069 €) | — | 1.09 | 0.156 (n=2) | REJECTED | below_safety_margin(7504<13731), reliability_not_demonstrated |
| 67918528 | USDC→[pancakeswap_v3]→WETH→[uniswap_v2]→USDC | 68.659407 USDC | 0.010278 USDC | 0.000000 USDC | 0.002774 USDC | 0.007504 USDC (0.0069 €) | — | 1.09 | 0.156 (n=2) | REJECTED | below_safety_margin(7504<13731), reliability_not_demonstrated |
| 67918528 | USDC→[pancakeswap_v3]→WETH→[uniswap_v2]→USDC | 68.659407 USDC | 0.010278 USDC | 0.000000 USDC | 0.002774 USDC | 0.007504 USDC (0.0069 €) | — | 1.09 | 0.156 (n=2) | REJECTED | below_safety_margin(7504<13731), reliability_not_demonstrated |
| 67918527 | WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.029462 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0029 €) | — | 0.74 | 0.293 (n=1767) | REJECTED | below_safety_margin(2190773069006<5892418784149), p_lower_below_threshold(0.29<0.75) |
| 67918528 | WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.029462 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0029 €) | — | 0.74 | 0.293 (n=1767) | REJECTED | below_safety_margin(2190773069006<5892418784149), p_lower_below_threshold(0.29<0.75) |
| 67918528 | WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.029462 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0029 €) | — | 0.74 | 0.293 (n=1767) | REJECTED | below_safety_margin(2190773069006<5892418784149), p_lower_below_threshold(0.29<0.75) |
| 67918527 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC | 41.644136 USDC | 0.007419 USDC | 0.000000 USDC | 0.004306 USDC | 0.003113 USDC (0.0029 €) | — | 0.75 | 0.293 (n=1767) | REJECTED | below_safety_margin(3113<8328), p_lower_below_threshold(0.29<0.75) |
| 67918528 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC | 41.644136 USDC | 0.007419 USDC | 0.000000 USDC | 0.004306 USDC | 0.003113 USDC (0.0029 €) | — | 0.75 | 0.293 (n=1767) | REJECTED | below_safety_margin(3113<8328), p_lower_below_threshold(0.29<0.75) |
| 67918528 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC | 41.644136 USDC | 0.007419 USDC | 0.000000 USDC | 0.004306 USDC | 0.003113 USDC (0.0029 €) | — | 0.75 | 0.293 (n=1767) | REJECTED | below_safety_margin(3113<8328), p_lower_below_threshold(0.29<0.75) |
| 67918527 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.024786 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000002 WETH (0.0026 €) | — | 0.79 | 0.110 (n=33) | REJECTED | below_safety_margin(1963956453790<4957133233962), p_lower_below_threshold(0.11<0.75) |
| 67918528 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.024786 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000002 WETH (0.0026 €) | — | 0.79 | 0.110 (n=33) | REJECTED | below_safety_margin(1963956453790<4957133233962), p_lower_below_threshold(0.11<0.75) |
| 67918528 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.024786 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000002 WETH (0.0026 €) | — | 0.79 | 0.110 (n=33) | REJECTED | below_safety_margin(1963956453790<4957133233962), p_lower_below_threshold(0.11<0.75) |
| 67918527 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 35.626181 USDC | 0.005815 USDC | 0.000000 USDC | 0.003021 USDC | 0.002794 USDC (0.0026 €) | — | 0.78 | 0.110 (n=33) | REJECTED | below_safety_margin(2794<7125), p_lower_below_threshold(0.11<0.75) |
| 67918528 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 35.626181 USDC | 0.005815 USDC | 0.000000 USDC | 0.003021 USDC | 0.002794 USDC (0.0026 €) | — | 0.78 | 0.110 (n=33) | REJECTED | below_safety_margin(2794<7125), p_lower_below_threshold(0.11<0.75) |
| 67918528 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 35.626181 USDC | 0.005815 USDC | 0.000000 USDC | 0.003021 USDC | 0.002794 USDC (0.0026 €) | — | 0.78 | 0.110 (n=33) | REJECTED | below_safety_margin(2794<7125), p_lower_below_threshold(0.11<0.75) |
| 67870290 | WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.012371 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0015 €) | — | 0.94 | 0.293 (n=1767) | REJECTED | below_safety_margin(1165064704854<2474203925034), p_lower_below_threshold(0.29<0.75) |
| 67870294 | WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.012371 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0015 €) | — | 0.94 | 0.293 (n=1767) | REJECTED | below_safety_margin(1165064704854<2474203925034), p_lower_below_threshold(0.29<0.75) |
| 67870291 | WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.012371 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0015 €) | — | 0.94 | 0.293 (n=1767) | REJECTED | below_safety_margin(1165064704854<2474203925034), p_lower_below_threshold(0.29<0.75) |
| 67870290 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC | 17.665644 USDC | 0.006204 USDC | 0.000000 USDC | 0.004543 USDC | 0.001661 USDC (0.0015 €) | — | 0.94 | 0.293 (n=1767) | REJECTED | below_safety_margin(1661<3533), p_lower_below_threshold(0.29<0.75) |
| 67870294 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC | 17.665644 USDC | 0.006204 USDC | 0.000000 USDC | 0.004543 USDC | 0.001661 USDC (0.0015 €) | — | 0.94 | 0.293 (n=1767) | REJECTED | below_safety_margin(1661<3533), p_lower_below_threshold(0.29<0.75) |
| 67870291 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC | 17.665644 USDC | 0.006204 USDC | 0.000000 USDC | 0.004543 USDC | 0.001661 USDC (0.0015 €) | — | 0.94 | 0.293 (n=1767) | REJECTED | below_safety_margin(1661<3533), p_lower_below_threshold(0.29<0.75) |
| 67870290 | WETH→[uniswap_v3]→AERO→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.017795 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0015 €) | — | 0.63 | 0.377 (n=686) | REJECTED | below_safety_margin(1128080247772<3558935372260), p_lower_below_threshold(0.38<0.75) |

## Fiabilité et décision
- Observations ghost : 9206 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
