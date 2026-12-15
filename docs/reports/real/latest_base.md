# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-15T06:36:40+00:00 ; durée 177.04 min ; blocs 70577979 → 70631106 (17010 vus)

## Connexion
- Requêtes RPC : 124287 ; erreurs : 0 ; latence p50/p95 : 165.3/1,162.5 ms
- Rafraîchissements d'état : 17010 ; âge des données au dernier bloc : 4.11 s ; changements de frais LP observés (pools à frais dynamiques) : 7224
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 8809 ; cycles déclenchés par événement : 3388 ; avance médiane sur le rafraîchissement multicall : 237 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,371.30 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 371 pools, 223 jetons, 10542 routes
- Par DEX : uniswap_v3 109, aerodrome 149, aerodrome_slipstream 78, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3500 (énumérés 226, par paires 0), mesurés 373, sous le plancher de 10000.0 $ : 2 → gardés 371 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1381.498118, 'cbBTC': 45185.50884, 'AERO': 0.317239}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 67,678,003 | 1,371.301899 | 70631119 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,289,614 | 0.031123 | 70631119 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 5,777,066 | 64.782725 | 70631119 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,763,620 | 0.031045 | 70631119 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,043,105 | 0.000023 | 70631119 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,901,758 | 1,371.403956 | 70631119 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,742,962 | 0.031119 | 70631119 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,329,861 | 1,370.855340 | 70631119 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,318,047 | 0.999148 | 70631119 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,265,439 | 3.201060 | 70631119 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,094,118 | 40,116.681574 | 70631119 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 107 | 1,647,353 | 1,370.907439 | 70631119 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,519,047 | 0.000023 | 70631119 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,272,487 | 1,176,053.017419 | 70631119 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2540 | 1,206,819 | 0.031058 | 70631119 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,091,814 | 0.866019 | 70631119 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,090,266 | 64.899934 | 70631119 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,065,537 | 16.017392 | 70631119 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | USDC/VVV | 3000 | 1,062,094 | 0.047009 | 70631119 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,044,030 | 89.148455 | 70631119 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,011,525 | 1,371.448648 | 70631119 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 966,554 | 0.000000 | 70631119 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 901,651 | 0.005904 | 70631119 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 412 | 898,797 | 0.000023 | 70631119 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 818,090 | 462.254387 | 70631119 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 759,349 | 4,385.604374 | 70631119 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | USDC/SAPIEN | 5190 | 749,711 | 24.666888 | 70631119 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 747,162 | 14,863.009018 | 70631119 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 706,857 | 32,764,427.458152 | 70631119 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 671,508 | 0.000000 | 70631119 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 654,062 | 0.000023 | 70631119 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 645,129 | 83.748807 | 70631119 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 629,299 | 0.103100 | 70631119 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/BRETT | 10000 | 624,837 | 564,903.750408 | 70631119 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | QUID/USDC | 100 | 603,580 | 0.033679 | 70631119 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 600,756 | 22,530,893.495087 | 70631119 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 577,496 | 0.009410 | 70631119 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 576,117 | 0.001646 | 70631119 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 528,510 | 1,088.181414 | 70631119 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 483,482 | 0.286806 | 70631119 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 463,814 | 0.799504 | 70631119 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 460,570 | 4,274,266.474727 | 70631119 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 441,568 | 0.000003 | 70631119 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 436,674 | 0.024051 | 70631119 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 401,750 | 1,371.403956 | 70631119 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 395,828 | 4,359.821265 | 70631119 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 387,640 | 563,753.410516 | 70631119 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/USDC | 3000 | 354,736 | 1,373.222580 | 70631119 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 341,151 | 366.350243 | 70631119 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 322,995 | 2.187239 | 70631119 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 312,126 | 0.000007 | 70631119 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 307,385 | 0.039289 | 70631119 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 307,370 | 1.002044 | 70631119 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/MAI (stable) | 3000 | 296,273 | 1.391627 | 70631119 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 276,961 | 0.031120 | 70631119 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | WETH/SPX | 10000 | 274,466 | 6,105.969924 | 70631119 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 263,445 | 3,004,195.880293 | 70631119 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 257,444 | 31.106289 | 70631119 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,984 | 0.701605 | 70631119 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | WETH/VVV | 8409 | 249,639 | 64.803700 | 70631119 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 20397 ; routes examinées : 215025174 ; candidats optimisés : 97228 ; net attendu > 0 : 28 ; dernier cycle 611.6 ms
- Rejets (moteur) : {'spread_below_threshold': 208117297, 'liquidity_below_min': 3770914, 'unquotable': 348228, 'negative_expected_net': 97200, 'borrow_bound_too_small': 20803, 'cycle_budget_exhausted': 822}
- Enregistrements de la session : 13933 ; net attendu > 0 : 25 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 13933} ; motifs de rejet : {'below_safety_margin': 25, 'negative_expected_net': 13908, 'p_lower_below_threshold': 24, 'reliability_not_demonstrated': 1}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 70587664 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001564 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0095 €) | — | 1.47 | 0.148 (n=63) | REJECTED | below_safety_margin(23<31), p_lower_below_threshold(0.15<0.75) |
| 70587662 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001564 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0095 €) | — | 1.47 | 0.148 (n=63) | REJECTED | below_safety_margin(23<31), p_lower_below_threshold(0.15<0.75) |
| 70587664 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 71.834754 USDC | 0.014568 USDC | 0.000000 USDC | 0.004358 USDC | 0.010210 USDC (0.0094 €) | — | 1.42 | 0.148 (n=63) | REJECTED | below_safety_margin(10210<14366), p_lower_below_threshold(0.15<0.75) |
| 70587662 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 71.834754 USDC | 0.014568 USDC | 0.000000 USDC | 0.004358 USDC | 0.010210 USDC (0.0094 €) | — | 1.42 | 0.148 (n=63) | REJECTED | below_safety_margin(10210<14366), p_lower_below_threshold(0.15<0.75) |
| 70587664 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.052389 WETH | 0.000011 WETH | 0.000000 WETH | 0.000003 WETH | 0.000007 WETH (0.0094 €) | — | 1.42 | 0.148 (n=63) | REJECTED | below_safety_margin(7425918490617<10477728494174), p_lower_below_threshold(0.15<0.75) |
| 70587662 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.052389 WETH | 0.000011 WETH | 0.000000 WETH | 0.000003 WETH | 0.000007 WETH (0.0094 €) | — | 1.42 | 0.148 (n=63) | REJECTED | below_safety_margin(7425918490617<10477728494174), p_lower_below_threshold(0.15<0.75) |
| 70587664 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.035429 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0041 €) | — | 0.92 | 0.294 (n=1773) | REJECTED | below_safety_margin(3275696765025<7085776070539), p_lower_below_threshold(0.29<0.75) |
| 70587662 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.035429 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0041 €) | — | 0.92 | 0.294 (n=1773) | REJECTED | below_safety_margin(3275696765025<7085776070539), p_lower_below_threshold(0.29<0.75) |
| 70587664 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 39.970239 USDC | 0.008529 USDC | 0.000000 USDC | 0.004149 USDC | 0.004380 USDC (0.0040 €) | — | 1.10 | 0.294 (n=1773) | REJECTED | below_safety_margin(4380<7994), p_lower_below_threshold(0.29<0.75) |
| 70587662 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 39.970239 USDC | 0.008529 USDC | 0.000000 USDC | 0.004149 USDC | 0.004380 USDC (0.0040 €) | — | 1.10 | 0.294 (n=1773) | REJECTED | below_safety_margin(4380<7994), p_lower_below_threshold(0.29<0.75) |
| 70587664 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.032400 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0040 €) | — | 0.97 | 0.294 (n=1773) | REJECTED | below_safety_margin(3152403532795<6480012837445), p_lower_below_threshold(0.29<0.75) |
| 70587662 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.032400 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0040 €) | — | 0.97 | 0.294 (n=1773) | REJECTED | below_safety_margin(3152403532795<6480012837445), p_lower_below_threshold(0.29<0.75) |
| 70587664 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 46.838958 USDC | 0.008197 USDC | 0.000000 USDC | 0.004149 USDC | 0.004048 USDC (0.0037 €) | — | 0.86 | 0.294 (n=1773) | REJECTED | below_safety_margin(4048<9367), p_lower_below_threshold(0.29<0.75) |
| 70587662 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 46.838958 USDC | 0.008197 USDC | 0.000000 USDC | 0.004149 USDC | 0.004048 USDC (0.0037 €) | — | 0.86 | 0.294 (n=1773) | REJECTED | below_safety_margin(4048<9367), p_lower_below_threshold(0.29<0.75) |
| 70587664 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000983 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0037 €) | — | 0.92 | 0.294 (n=1773) | REJECTED | below_safety_margin(9<19), p_lower_below_threshold(0.29<0.75) |
| 70587664 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.000920 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0037 €) | — | 0.98 | 0.294 (n=1773) | REJECTED | below_safety_margin(9<18), p_lower_below_threshold(0.29<0.75) |
| 70587662 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000983 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0037 €) | — | 0.92 | 0.294 (n=1773) | REJECTED | below_safety_margin(9<19), p_lower_below_threshold(0.29<0.75) |
| 70587662 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.000920 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0037 €) | — | 0.98 | 0.294 (n=1773) | REJECTED | below_safety_margin(9<18), p_lower_below_threshold(0.29<0.75) |
| 70587664 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 31.126125 USDC | 0.005555 USDC | 0.000000 USDC | 0.004149 USDC | 0.001406 USDC (0.0013 €) | — | 0.45 | 0.294 (n=1773) | REJECTED | below_safety_margin(1406<6225), p_lower_below_threshold(0.29<0.75) |
| 70587662 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 31.126125 USDC | 0.005555 USDC | 0.000000 USDC | 0.004149 USDC | 0.001406 USDC (0.0013 €) | — | 0.45 | 0.294 (n=1773) | REJECTED | below_safety_margin(1406<6225), p_lower_below_threshold(0.29<0.75) |
| 70587664 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.021686 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0012 €) | — | 0.43 | 0.294 (n=1773) | REJECTED | below_safety_margin(931961706389<4337185087814), p_lower_below_threshold(0.29<0.75) |
| 70587662 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.021686 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0012 €) | — | 0.43 | 0.294 (n=1773) | REJECTED | below_safety_margin(931961706389<4337185087814), p_lower_below_threshold(0.29<0.75) |
| 70587664 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000613 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0008 €) | — | 0.33 | 0.294 (n=1773) | REJECTED | below_safety_margin(2<12), p_lower_below_threshold(0.29<0.75) |
| 70587662 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000613 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0008 €) | — | 0.33 | 0.294 (n=1773) | REJECTED | below_safety_margin(2<12), p_lower_below_threshold(0.29<0.75) |
| 70586527 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 16.872327 USDC | 0.003550 USDC | 0.000000 USDC | 0.003453 USDC | 0.000097 USDC (0.0001 €) | — | 0.06 | 0.310 (n=23) | REJECTED | below_safety_margin(97<3374), reliability_not_demonstrated |

## Fiabilité et décision
- Observations ghost : 9300 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
