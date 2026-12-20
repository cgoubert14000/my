# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-20T16:30:33+00:00 ; durée 311.77 min ; blocs 72875729 → 72969246 (20576 vus)

## Connexion
- Requêtes RPC : 186168 ; erreurs : 25 ; latence p50/p95 : 485.1/1,954.2 ms
- Rafraîchissements d'état : 20576 ; âge des données au dernier bloc : 9.04 s ; changements de frais LP observés (pools à frais dynamiques) : 11504
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 29736 ; cycles déclenchés par événement : 7961 ; avance médiane sur le rafraîchissement multicall : 274 ms
- Gaz : base fee 0.005001 gwei ; prix ETH (pool le plus profond) : 1,536.70 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 225 jetons, 11992 routes
- Par DEX : uniswap_v3 116, aerodrome 150, aerodrome_slipstream 82, pancakeswap_v3 27, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 128 (rejetés 2) → 533 jetons ; pools candidats 3497 (énumérés 229, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1548.278399, 'cbBTC': 46394.886333, 'AERO': 0.420697}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,145,853 | 1,536.696339 | 72969247 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,252,641 | 0.033094 | 72969247 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,472,965 | 47.765164 | 72969247 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,568,568 | 0.033042 | 72969247 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,710,065 | 1,537.636383 | 72969247 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,411,738 | 0.000022 | 72969247 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,715,676 | 0.033083 | 72969247 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,687,600 | 1,537.217191 | 72969247 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,520,873 | 2.425421 | 72969247 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,442,180 | 1.000000 | 72969247 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,214,958 | 45,028.610379 | 72969247 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 146 | 1,822,191 | 1,537.044325 | 72969247 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,691,356 | 0.000022 | 72969247 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,370,891 | 1,272,440.073581 | 72969247 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,334,206 | 47.786419 | 72969247 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,284,480 | 0.033037 | 72969247 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,283,457 | 0.030915 | 72969247 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,091,668 | 0.000000 | 72969247 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,070,712 | 1,536.580854 | 72969247 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,053,762 | 87.509389 | 72969247 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,012,624 | 18.401048 | 72969247 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | CLANKER/WETH | 10000 | 965,838 | 0.005527 | 72969247 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 947,634 | 0.000022 | 72969247 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 912,721 | 473.928981 | 72969247 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 898,068 | 0.868883 | 72969247 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/AERO | 3000 | 864,858 | 3,730.020296 | 72969247 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 809,829 | 31,074,886.560139 | 72969247 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 809,221 | 0.000000 | 72969247 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 800,992 | 14,353.457074 | 72969247 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4670 | 719,904 | 26.334919 | 72969247 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/BRETT | 10000 | 691,841 | 585,385.452498 | 72969247 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 677,215 | 0.000022 | 72969247 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/TOSHI | 10000 | 643,972 | 24,245,730.668456 | 72969247 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 640,015 | 880.584075 | 72969247 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | ELSA/USDC | 100 | 633,414 | 0.104186 | 72969247 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | XDP/USDC | 100 | 629,582 | 0.011075 | 72969247 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 620,162 | 0.035136 | 72969247 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 616,278 | 0.001695 | 72969247 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 616,136 | 91.816174 | 72969247 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | CRV/cbBTC | 3000 | 586,372 | 0.000003 | 72969247 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 566,170 | 0.390202 | 72969247 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 541,445 | 1.000827 | 72969247 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 520,082 | 0.798482 | 72969247 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 513,164 | 4,328,090.192282 | 72969247 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 472,960 | 3,703.398349 | 72969247 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 463,752 | 0.026177 | 72969247 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 429,273 | 1,537.922334 | 72969247 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4046 | 427,150 | 589,469.882088 | 72969247 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 384,047 | 342.846282 | 72969247 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | WETH/USDC | 3000 | 373,327 | 1,541.868040 | 72969247 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/USDT | 8 | 372,586 | 1.000743 | 72969247 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 357,782 | 0.000009 | 72969247 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 346,590 | 2.280574 | 72969247 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/MORPHO | 10000 | 316,917 | 0.574916 | 72969247 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | AWE/USDC | 3000 | 314,215 | 0.041054 | 72969247 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,493 | 1.357931 | 72969247 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 299,036 | 6,025.815330 | 72969247 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 290,855 | 3,118,488.295209 | 72969247 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8409 | 286,854 | 47.772903 | 72969247 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/AERO | 10000 | 285,008 | 3,706.772481 | 72969247 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 28536 ; routes examinées : 342203712 ; candidats optimisés : 297485 ; net attendu > 0 : 72 ; dernier cycle 277.2 ms
- Rejets (moteur) : {'spread_below_threshold': 333374587, 'liquidity_below_min': 5122804, 'borrow_bound_too_small': 665615, 'negative_expected_net': 297413, 'cycle_budget_exhausted': 8031}
- Enregistrements de la session : 63121 ; net attendu > 0 : 24 ; simulés (eth_call de la vraie tx) : 5 (ok 0, échec 5) ; étiquettes ghost N+1 : 2/5 positives
- Décisions : {'REJECTED': 63121} ; motifs de rejet : {'below_safety_margin': 18, 'negative_expected_net': 63097, 'p_lower_below_threshold': 24, 'simulation_failed': 5}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 72881233 | USDC→[aerodrome_slipstream]→USDbC→[aerodrome]→AERO→[uniswap_v3]→USDC | 35.614359 USDC | 0.025066 USDC | 0.000000 USDC | 0.004443 USDC | 0.020623 USDC (0.0190 €) | — | 5.79 | 0.193 (n=360) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |
| 72881233 | USDC→[aerodrome]→AERO→[uniswap_v3]→USDC | 45.009918 USDC | 0.013339 USDC | 0.000000 USDC | 0.003266 USDC | 0.010073 USDC (0.0093 €) | — | 2.24 | 0.241 (n=36) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.24<0.75) |
| 72908939 | USDC→[uniswap_v3]→FLOCK→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 17.358244 USDC | 0.009885 USDC | 0.000000 USDC | 0.005201 USDC | 0.004684 USDC (0.0043 €) | — | 2.70 | 0.296 (n=1782) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.30<0.75) |
| 72908939 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→FLOCK→[uniswap_v3]→WETH | 0.011047 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0043 €) | — | 2.70 | 0.296 (n=1782) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.30<0.75) |
| 72908939 | USDC→[uniswap_v3]→FLOCK→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 16.368653 USDC | 0.009162 USDC | 0.000000 USDC | 0.005201 USDC | 0.003961 USDC (0.0036 €) | — | 2.42 | 0.374 (n=691) | REJECTED | p_lower_below_threshold(0.37<0.75) |
| 72908939 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→FLOCK→[uniswap_v3]→WETH | 0.010581 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0036 €) | — | 2.38 | 0.374 (n=691) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.37<0.75) |
| 72881233 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→AERO→[uniswap_v3]→USDC | 26.169337 USDC | 0.006886 USDC | 0.000000 USDC | 0.004443 USDC | 0.002443 USDC (0.0022 €) | — | 0.93 | 0.360 (n=177) | REJECTED | below_safety_margin(2443<5233), p_lower_below_threshold(0.36<0.75) |
| 72881233 | WETH→[aerodrome]→AERO→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.017025 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0022 €) | — | 0.92 | 0.360 (n=177) | REJECTED | below_safety_margin(1567358440004<3404946653494), p_lower_below_threshold(0.36<0.75) |
| 72881233 | USDC→[uniswap_v3]→WETH→[aerodrome]→AERO→[uniswap_v3]→USDC | 25.269847 USDC | 0.006674 USDC | 0.000000 USDC | 0.004443 USDC | 0.002231 USDC (0.0021 €) | — | 0.88 | 0.288 (n=259) | REJECTED | below_safety_margin(2231<5053), p_lower_below_threshold(0.29<0.75) |
| 72881233 | WETH→[aerodrome]→AERO→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.016308 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0020 €) | — | 0.88 | 0.288 (n=259) | REJECTED | below_safety_margin(1430330684848<3261557641735), p_lower_below_threshold(0.29<0.75) |
| 72908939 | USDC→[aerodrome]→LCAP→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 21.531636 USDC | 0.006948 USDC | 0.000000 USDC | 0.004962 USDC | 0.001986 USDC (0.0018 €) | — | 0.92 | 0.360 (n=177) | REJECTED | below_safety_margin(1986<4306), p_lower_below_threshold(0.36<0.75) |
| 72908939 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→LCAP→[aerodrome_slipstream]→WETH | 0.013829 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0018 €) | — | 0.91 | 0.360 (n=177) | REJECTED | below_safety_margin(1260399074483<2765849458655), p_lower_below_threshold(0.36<0.75) |
| 72881233 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→AERO→[uniswap_v3]→USDC | 24.844649 USDC | 0.006305 USDC | 0.000000 USDC | 0.004443 USDC | 0.001862 USDC (0.0017 €) | — | 0.75 | 0.288 (n=259) | REJECTED | below_safety_margin(1862<4968), p_lower_below_threshold(0.29<0.75) |
| 72881233 | WETH→[aerodrome]→AERO→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.016170 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0017 €) | — | 0.74 | 0.288 (n=259) | REJECTED | below_safety_margin(1193338415699<3234008729989), p_lower_below_threshold(0.29<0.75) |
| 72881233 | USDC→[sushiswap_v3]→WETH→[aerodrome]→AERO→[uniswap_v3]→USDC | 19.717152 USDC | 0.005651 USDC | 0.000000 USDC | 0.004443 USDC | 0.001208 USDC (0.0011 €) | — | 0.61 | 0.288 (n=259) | REJECTED | below_safety_margin(1208<3943), p_lower_below_threshold(0.29<0.75) |
| 72881233 | WETH→[aerodrome]→AERO→[uniswap_v3]→USDC→[sushiswap_v3]→WETH | 0.012728 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0011 €) | — | 0.61 | 0.288 (n=259) | REJECTED | below_safety_margin(771237724977<2545549875393), p_lower_below_threshold(0.29<0.75) |
| 72908939 | USDC→[aerodrome]→LCAP→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 19.605593 USDC | 0.006010 USDC | 0.000000 USDC | 0.004962 USDC | 0.001048 USDC (0.0010 €) | — | 0.53 | 0.288 (n=259) | REJECTED | below_safety_margin(1048<3921), p_lower_below_threshold(0.29<0.75) |
| 72908939 | WETH→[uniswap_v3]→USDC→[aerodrome]→LCAP→[aerodrome_slipstream]→WETH | 0.012619 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0010 €) | — | 0.52 | 0.288 (n=259) | REJECTED | below_safety_margin(661388554093<2523729252322), p_lower_below_threshold(0.29<0.75) |
| 72908939 | USDC→[aerodrome]→LCAP→[aerodrome]→WETH→[pancakeswap_v3]→USDC | 12.907837 USDC | 0.005608 USDC | 0.000000 USDC | 0.004723 USDC | 0.000885 USDC (0.0008 €) | — | 0.69 | 0.259 (n=105) | REJECTED | below_safety_margin(885<2581), p_lower_below_threshold(0.26<0.75) |
| 72908939 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→LCAP→[aerodrome]→WETH | 0.008369 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0008 €) | — | 0.67 | 0.259 (n=105) | REJECTED | below_safety_margin(557307695221<1673750163609), p_lower_below_threshold(0.26<0.75) |
| 72881233 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→AERO→[uniswap_v3]→USDC | 21.867804 USDC | 0.005240 USDC | 0.000000 USDC | 0.004443 USDC | 0.000797 USDC (0.0007 €) | — | 0.36 | 0.360 (n=177) | REJECTED | below_safety_margin(797<4373), p_lower_below_threshold(0.36<0.75) |
| 72881233 | WETH→[aerodrome]→AERO→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.014122 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0007 €) | — | 0.36 | 0.360 (n=177) | REJECTED | below_safety_margin(506377960450<2824388838607), p_lower_below_threshold(0.36<0.75) |
| 72908939 | USDC→[aerodrome]→LCAP→[aerodrome]→WETH→[uniswap_v3]→USDC | 12.194989 USDC | 0.005107 USDC | 0.000000 USDC | 0.004723 USDC | 0.000384 USDC (0.0004 €) | — | 0.31 | 0.288 (n=259) | REJECTED | below_safety_margin(384<2438), p_lower_below_threshold(0.29<0.75) |
| 72908939 | WETH→[uniswap_v3]→USDC→[aerodrome]→LCAP→[aerodrome]→WETH | 0.007834 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0003 €) | — | 0.30 | 0.288 (n=259) | REJECTED | below_safety_margin(237128242011<1566899574496), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9366 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
