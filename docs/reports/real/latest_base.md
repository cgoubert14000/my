# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-10T06:14:50+00:00 ; durée 330.03 min ; blocs 68365533 → 68464533 (19844 vus)

## Connexion
- Requêtes RPC : 177535 ; erreurs : 0 ; latence p50/p95 : 423.0/1,616.6 ms
- Rafraîchissements d'état : 19844 ; âge des données au dernier bloc : 8.27 s ; changements de frais LP observés (pools à frais dynamiques) : 11622
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 54443 ; cycles déclenchés par événement : 14302 ; avance médiane sur le rafraîchissement multicall : 323 ms
- Gaz : base fee 0.005015 gwei ; prix ETH (pool le plus profond) : 1,480.32 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 388 pools, 231 jetons, 11514 routes
- Par DEX : uniswap_v3 116, aerodrome 155, aerodrome_slipstream 80, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3513 (énumérés 234, par paires 0), mesurés 390, sous le plancher de 10000.0 $ : 2 → gardés 388 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1501.54978, 'cbBTC': 49949.866971, 'AERO': 0.341123}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 74,302,395 | 1,480.318772 | 68464555 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,147,498 | 0.030435 | 68464555 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,573,279 | 58.347003 | 68464555 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,079,473 | 0.030359 | 68464555 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,328,064 | 0.000021 | 68464555 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,302,185 | 1,481.383390 | 68464555 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,003,147 | 0.030443 | 68464555 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,560,566 | 0.997772 | 68464555 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,494,641 | 1,482.079812 | 68464555 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,396,805 | 2.963718 | 68464555 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,257,678 | 40,220.546697 | 68464555 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 154 | 1,794,198 | 1,481.947273 | 68464555 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,577,592 | 0.000021 | 68464555 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,380,750 | 1,163,990.601986 | 68464555 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2555 | 1,367,711 | 0.030372 | 68464555 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,357,538 | 0.854449 | 68464555 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,177,991 | 58.208888 | 68464555 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,124,309 | 0.039441 | 68464555 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,110,732 | 14.382460 | 68464555 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,080,041 | 0.000000 | 68464555 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,050,344 | 1,480.333372 | 68464555 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 544 | 1,050,150 | 0.000021 | 68464555 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome | USDC/SEND | 3000 | 1,042,208 | 89.460428 | 68464555 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 904,192 | 0.005426 | 68464555 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 890,344 | 445.361655 | 68464555 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 829,095 | 14,645.341525 | 68464555 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 815,358 | 4,385.592083 | 68464555 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 768,926 | 32,169,802.684020 | 68464555 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 741,282 | 0.013600 | 68464555 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | DRB/WETH | 10000 | 740,718 | 0.000000 | 68464555 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 712,125 | 0.000021 | 68464555 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 683,773 | 542,984.015531 | 68464555 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 670,170 | 22,108,660.134752 | 68464555 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 651,933 | 82.009762 | 68464555 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 636,972 | 0.105748 | 68464555 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 635,156 | 0.001642 | 68464555 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome_slipstream | USDC/SAPIEN | 4705 | 630,730 | 30.262772 | 68464555 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | QUID/USDC | 100 | 626,817 | 0.035768 | 68464555 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/MORPHO | 3000 | 515,405 | 1,150.991344 | 68464555 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 500,165 | 0.801173 | 68464555 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | CRV/cbBTC | 3000 | 495,860 | 0.000003 | 68464555 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 488,588 | 4,418,775.206864 | 68464555 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 477,382 | 0.280435 | 68464555 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 461,989 | 1,485.525785 | 68464555 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 452,974 | 0.025401 | 68464555 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 440,526 | 1,481.341503 | 68464555 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | USDC/USDT | 8 | 434,861 | 1.001516 | 68464555 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/AERO | 10000 | 430,548 | 4,399.288290 | 68464555 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4085 | 426,665 | 541,853.736151 | 68464555 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 364,961 | 1.856901 | 68464555 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 360,161 | 382.358282 | 68464555 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 344,767 | 0.000007 | 68464555 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 313,782 | 0.040941 | 68464555 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 304,245 | 5,790.681390 | 68464555 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/MAI (stable) | 3000 | 303,803 | 1.377805 | 68464555 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 296,321 | 1.001456 | 68464555 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome_slipstream | WETH/VVV | 2730 | 291,345 | 58.363878 | 68464555 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/DEGEN | 3000 | 289,384 | 2,903,462.792994 | 68464555 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 279,986 | 0.030435 | 68464555 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/TALNT | 3000 | 256,196 | 31.410045 | 68464555 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 34145 ; routes examinées : 229589160 ; candidats optimisés : 113602 ; net attendu > 0 : 28 ; dernier cycle 889.1 ms
- Rejets (moteur) : {'spread_below_threshold': 223890205, 'liquidity_below_min': 3106026, 'negative_expected_net': 113574, 'borrow_bound_too_small': 21335, 'cycle_budget_exhausted': 385}
- Enregistrements de la session : 16024 ; net attendu > 0 : 28 ; simulés (eth_call de la vraie tx) : 2 (ok 2, échec 0) ; étiquettes ghost N+1 : 0/2 positives
- Décisions : {'REJECTED': 16024} ; motifs de rejet : {'below_safety_margin': 26, 'negative_expected_net': 15996, 'p_lower_below_threshold': 28, 'price_impact': 2, 'stale_data': 25}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 68386157 | WETH→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.050982 WETH | 0.000008 WETH | 0.000000 WETH | 0.000003 WETH | 0.000005 WETH (0.0068 €) | — | 0.98 | 0.293 (n=1767) | REJECTED | below_safety_margin(5016144709844<10196320719208), stale_data(4821ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 68386157 | cbBTC→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001455 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0067 €) | — | 1.03 | 0.293 (n=1767) | REJECTED | below_safety_margin(15<29), stale_data(4836ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 68386157 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 77.026836 USDC | 0.011965 USDC | 0.000000 USDC | 0.004693 USDC | 0.007272 USDC (0.0067 €) | — | 0.94 | 0.293 (n=1767) | REJECTED | below_safety_margin(7272<15405), stale_data(4829ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 68386157 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.045634 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0028 €) | — | 0.46 | 0.293 (n=1767) | REJECTED | below_safety_margin(2088753048069<9126758637569), stale_data(4921ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 68386157 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 56.677262 USDC | 0.007644 USDC | 0.000000 USDC | 0.004693 USDC | 0.002951 USDC (0.0027 €) | — | 0.52 | 0.293 (n=1767) | REJECTED | below_safety_margin(2951<11335), stale_data(4914ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 68386157 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.000976 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0027 €) | — | 0.61 | 0.293 (n=1767) | REJECTED | below_safety_margin(6<19), stale_data(4929ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 68383953 | WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.005376 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0023 €) | 0.000002 WETH | 3.21 | 0.245 (n=1391) | REJECTED | stale_data(4207ms>4000.0), p_lower_below_threshold(0.24<0.75) |
| 68383953 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC | 7.915995 USDC | 0.007158 USDC | 0.000000 USDC | 0.004628 USDC | 0.002530 USDC (0.0023 €) | 0.002530 USDC | 3.20 | 0.245 (n=1391) | REJECTED | stale_data(4202ms>4000.0), p_lower_below_threshold(0.24<0.75) |
| 68386157 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 47.878816 USDC | 0.007153 USDC | 0.000000 USDC | 0.004693 USDC | 0.002460 USDC (0.0023 €) | — | 0.51 | 0.293 (n=1767) | REJECTED | below_safety_margin(2460<9575), p_lower_below_threshold(0.29<0.75) |
| 68386157 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001419 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0022 €) | — | 0.35 | 0.293 (n=1767) | REJECTED | below_safety_margin(5<28), p_lower_below_threshold(0.29<0.75) |
| 68386157 | cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001736 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0022 €) | — | 0.29 | 0.293 (n=1767) | REJECTED | below_safety_margin(5<34), stale_data(5001ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 68386157 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.034335 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0022 €) | — | 0.47 | 0.293 (n=1767) | REJECTED | below_safety_margin(1619018101046<6866962661313), p_lower_below_threshold(0.29<0.75) |
| 68386157 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 72.025548 USDC | 0.007018 USDC | 0.000000 USDC | 0.004693 USDC | 0.002325 USDC (0.0021 €) | — | 0.32 | 0.293 (n=1767) | REJECTED | below_safety_margin(2325<14405), stale_data(4993ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 68386157 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.052156 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0020 €) | — | 0.29 | 0.293 (n=1767) | REJECTED | below_safety_margin(1494002043190<10431219556121), stale_data(4985ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 68386156 | WETH→[uniswap_v3]→AERO→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.018691 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0016 €) | — | 0.63 | 0.377 (n=687) | REJECTED | below_safety_margin(1185607541017<3738245625248), stale_data(4267ms>4000.0), p_lower_below_threshold(0.38<0.75) |
| 68386157 | WETH→[uniswap_v3]→AERO→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.018691 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0016 €) | — | 0.63 | 0.377 (n=687) | REJECTED | below_safety_margin(1185607541017<3738245625248), stale_data(4695ms>4000.0), p_lower_below_threshold(0.38<0.75) |
| 68386156 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→AERO→[uniswap_v3]→USDC | 27.138811 USDC | 0.006433 USDC | 0.000000 USDC | 0.004693 USDC | 0.001740 USDC (0.0016 €) | — | 0.64 | 0.377 (n=687) | REJECTED | below_safety_margin(1740<5427), stale_data(4274ms>4000.0), p_lower_below_threshold(0.38<0.75) |
| 68386157 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→AERO→[uniswap_v3]→USDC | 27.138811 USDC | 0.006433 USDC | 0.000000 USDC | 0.004693 USDC | 0.001740 USDC (0.0016 €) | — | 0.64 | 0.377 (n=687) | REJECTED | below_safety_margin(1740<5427), stale_data(4701ms>4000.0), p_lower_below_threshold(0.38<0.75) |
| 68386157 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.039285 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0015 €) | — | 0.28 | 0.106 (n=135) | REJECTED | below_safety_margin(1093969355685<7856906655177), stale_data(5007ms>4000.0), p_lower_below_threshold(0.11<0.75) |
| 68386157 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 57.822442 USDC | 0.005172 USDC | 0.000000 USDC | 0.003565 USDC | 0.001607 USDC (0.0015 €) | — | 0.28 | 0.106 (n=135) | REJECTED | below_safety_margin(1607<11564), stale_data(5013ms>4000.0), p_lower_below_threshold(0.11<0.75) |
| 68383953 | WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.004840 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0011 €) | — | 1.62 | 0.377 (n=687) | REJECTED | below_safety_margin(785002009621<968005136120), stale_data(4283ms>4000.0), p_lower_below_threshold(0.38<0.75) |
| 68383953 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC | 7.124775 USDC | 0.005775 USDC | 0.000000 USDC | 0.004628 USDC | 0.001147 USDC (0.0011 €) | — | 1.61 | 0.377 (n=687) | REJECTED | below_safety_margin(1147<1424), stale_data(4288ms>4000.0), p_lower_below_threshold(0.38<0.75) |
| 68386157 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→USDC | 27.851526 USDC | 0.005741 USDC | 0.000000 USDC | 0.004693 USDC | 0.001048 USDC (0.0010 €) | — | 0.38 | 0.377 (n=687) | REJECTED | below_safety_margin(1048<5570), stale_data(4733ms>4000.0), p_lower_below_threshold(0.38<0.75) |
| 68386157 | cbBTC→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000526 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0009 €) | — | 0.38 | 0.377 (n=687) | REJECTED | below_safety_margin(2<10), stale_data(4726ms>4000.0), p_lower_below_threshold(0.38<0.75) |
| 68386157 | WETH→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.021743 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0008 €) | — | 0.27 | 0.377 (n=687) | REJECTED | below_safety_margin(580446837948<4348695910996), stale_data(4719ms>4000.0), p_lower_below_threshold(0.38<0.75) |

## Fiabilité et décision
- Observations ghost : 9226 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
