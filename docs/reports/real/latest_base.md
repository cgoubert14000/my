# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-06T03:13:02+00:00 ; durée 268.46 min ; blocs 66601476 → 66682005 (29132 vus)

## Connexion
- Requêtes RPC : 237715 ; erreurs : 5 ; latence p50/p95 : 99.0/872.3 ms
- Rafraîchissements d'état : 29132 ; âge des données au dernier bloc : 6.37 s ; changements de frais LP observés (pools à frais dynamiques) : 13145
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 6374 ; cycles déclenchés par événement : 1180 ; avance médiane sur le rafraîchissement multicall : 139 ms
- Gaz : base fee 0.005758 gwei ; prix ETH (pool le plus profond) : 1,387.63 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 370 pools, 221 jetons, 11466 routes
- Par DEX : uniswap_v3 108, aerodrome 150, aerodrome_slipstream 77, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3515 (énumérés 227, par paires 0), mesurés 373, sous le plancher de 10000.0 $ : 3 → gardés 370 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1334.751448, 'cbBTC': 43476.048216, 'AERO': 0.312168}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,705,475 | 1,386.707590 | 66682024 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 17,586,024 | 0.031428 | 66682024 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,194,574 | 57.938080 | 66682024 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,794,651 | 0.031385 | 66682024 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,081,372 | 1,383.180847 | 66682024 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,017,548 | 0.000023 | 66682024 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,793,063 | 0.031416 | 66682024 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,397,298 | 1,382.691083 | 66682024 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,380,037 | 3.136126 | 66682024 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,323,764 | 0.997836 | 66682024 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,068,448 | 42,106.851814 | 66682024 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 247 | 1,750,474 | 1,382.926717 | 66682024 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,462,109 | 0.853744 | 66682024 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,404,843 | 0.000023 | 66682024 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,291,234 | 1,169,517.545089 | 66682024 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2525 | 1,279,689 | 0.031404 | 66682024 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,099,219 | 14.784872 | 66682024 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,073,426 | 0.000000 | 66682024 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 1,049,142 | 0.041881 | 66682024 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,048,035 | 57.531702 | 66682024 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,040,901 | 89.685241 | 66682024 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,020,343 | 1,386.690170 | 66682024 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 949,995 | 0.000023 | 66682024 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 884,807 | 0.005639 | 66682024 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 841,687 | 424.622028 | 66682024 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 775,172 | 13,514.686471 | 66682024 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 745,624 | 29,211,704.271970 | 66682024 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | WETH/AERO | 3000 | 743,616 | 4,343.508908 | 66682024 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 667,531 | 0.000000 | 66682024 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 664,442 | 0.000023 | 66682024 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 661,304 | 497,057.310824 | 66682024 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| aerodrome | USDC/NOCK | 3000 | 660,619 | 98.186721 | 66682024 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/TOSHI | 10000 | 625,122 | 22,295,493.646272 | 66682024 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 624,935 | 0.011120 | 66682024 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 598,062 | 0.001767 | 66682024 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 586,252 | 0.032244 | 66682024 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 558,464 | 1,386.770235 | 66682024 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| pancakeswap_v3 | ELSA/USDC | 100 | 552,364 | 0.082241 | 66682024 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4575 | 501,753 | 39.533946 | 66682024 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 468,786 | 0.805933 | 66682024 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 454,169 | 4,476,446.613248 | 66682024 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 436,406 | 0.240085 | 66682024 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome_slipstream | WETH/BRETT | 4061 | 418,503 | 500,007.521691 | 66682024 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/AERO | 10000 | 415,813 | 4,314.298459 | 66682024 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 414,807 | 1,383.227262 | 66682024 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/MORPHO | 3000 | 411,527 | 1,091.388685 | 66682024 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | FLOCK/USDC | 3000 | 395,923 | 0.020958 | 66682024 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/UNI | 10000 | 353,867 | 358.345349 | 66682024 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | USDC/MAI (stable) | 3000 | 338,033 | 1.355806 | 66682024 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/cbZEC | 10000 | 325,201 | 1.677047 | 66682024 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 316,802 | 0.000007 | 66682024 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 312,840 | 1.002461 | 66682024 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 300,092 | 0.037447 | 66682024 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 283,194 | 5,872.776976 | 66682024 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 2823 | 275,014 | 57.947754 | 66682024 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | USDC/REPPO | 3000 | 272,910 | 152.680942 | 66682024 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| uniswap_v3 | WETH/DEGEN | 3000 | 270,683 | 2,921,903.605667 | 66682024 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 257,200 | 31.165317 | 66682024 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,753 | 0.700117 | 66682024 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 248,750 | 0.002732 | 66682024 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 30311 ; routes examinées : 347545926 ; candidats optimisés : 189328 ; net attendu > 0 : 541 ; dernier cycle 1275.6 ms
- Rejets (moteur) : {'spread_below_threshold': 330757413, 'liquidity_below_min': 11668321, 'negative_expected_net': 188787, 'borrow_bound_too_small': 141100, 'cycle_budget_exhausted': 31112}
- Enregistrements de la session : 53986 ; net attendu > 0 : 541 ; simulés (eth_call de la vraie tx) : 17 (ok 17, échec 0) ; étiquettes ghost N+1 : 14/14 positives
- Décisions : {'REJECTED': 53986} ; motifs de rejet : {'below_safety_margin': 235, 'negative_expected_net': 53445, 'p_lower_below_threshold': 533, 'reliability_not_demonstrated': 8, 'sim_below_estimate': 2, 'stale_data': 54}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66624785 | USDC→[aerodrome]→AERO→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 109.160421 USDC | 0.096680 USDC | 0.000000 USDC | 0.004133 USDC | 0.092547 USDC (0.0851 €) | — | 8.48 | 0.030 (n=48) | REJECTED | p_lower_below_threshold(0.03<0.75) |
| 66624786 | USDC→[aerodrome]→AERO→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 109.160421 USDC | 0.096680 USDC | 0.000000 USDC | 0.004146 USDC | 0.092534 USDC (0.0851 €) | — | 8.48 | 0.043 (n=49) | REJECTED | p_lower_below_threshold(0.04<0.75) |
| 66624785 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AERO→[pancakeswap_v3]→WETH | 0.082033 WETH | 0.000072 WETH | 0.000000 WETH | 0.000003 WETH | 0.000069 WETH (0.0850 €) | 0.000069 WETH | 8.45 | 0.030 (n=48) | REJECTED | p_lower_below_threshold(0.03<0.75) |
| 66624786 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AERO→[pancakeswap_v3]→WETH | 0.082033 WETH | 0.000072 WETH | 0.000000 WETH | 0.000003 WETH | 0.000069 WETH (0.0850 €) | 0.000069 WETH | 8.45 | 0.043 (n=49) | REJECTED | p_lower_below_threshold(0.04<0.75) |
| 66624785 | USDC→[aerodrome]→AERO→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 87.452162 USDC | 0.080109 USDC | 0.000000 USDC | 0.004133 USDC | 0.075976 USDC (0.0699 €) | — | 8.69 | 0.139 (n=73) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66624786 | USDC→[aerodrome]→AERO→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 87.452162 USDC | 0.080109 USDC | 0.000000 USDC | 0.004146 USDC | 0.075963 USDC (0.0699 €) | — | 8.69 | 0.149 (n=74) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 66624785 | WETH→[uniswap_v3]→USDC→[aerodrome]→AERO→[pancakeswap_v3]→WETH | 0.065838 WETH | 0.000060 WETH | 0.000000 WETH | 0.000003 WETH | 0.000057 WETH (0.0698 €) | 0.000057 WETH | 8.65 | 0.139 (n=73) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66624786 | WETH→[uniswap_v3]→USDC→[aerodrome]→AERO→[pancakeswap_v3]→WETH | 0.065838 WETH | 0.000060 WETH | 0.000000 WETH | 0.000003 WETH | 0.000057 WETH (0.0698 €) | 0.000057 WETH | 8.65 | 0.149 (n=74) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 66624785 | USDC→[aerodrome]→AERO→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 71.752656 USDC | 0.050395 USDC | 0.000000 USDC | 0.004133 USDC | 0.046262 USDC (0.0426 €) | — | 6.45 | 0.208 (n=147) | REJECTED | p_lower_below_threshold(0.21<0.75) |
| 66624786 | USDC→[aerodrome]→AERO→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 71.752656 USDC | 0.050395 USDC | 0.000000 USDC | 0.004146 USDC | 0.046249 USDC (0.0425 €) | — | 6.45 | 0.213 (n=148) | REJECTED | p_lower_below_threshold(0.21<0.75) |
| 66624785 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AERO→[pancakeswap_v3]→WETH | 0.053909 WETH | 0.000038 WETH | 0.000000 WETH | 0.000003 WETH | 0.000035 WETH (0.0425 €) | 0.000035 WETH | 6.43 | 0.208 (n=147) | REJECTED | p_lower_below_threshold(0.21<0.75) |
| 66624786 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AERO→[pancakeswap_v3]→WETH | 0.053909 WETH | 0.000038 WETH | 0.000000 WETH | 0.000003 WETH | 0.000035 WETH (0.0425 €) | 0.000035 WETH | 6.43 | 0.213 (n=148) | REJECTED | p_lower_below_threshold(0.21<0.75) |
| 66624785 | USDC→[aerodrome_slipstream]→AERO→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 40.885977 USDC | 0.041146 USDC | 0.000000 USDC | 0.004114 USDC | 0.037032 USDC (0.0341 €) | — | 9.06 | 0.179 (n=258) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66624786 | USDC→[aerodrome_slipstream]→AERO→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 40.885977 USDC | 0.041146 USDC | 0.000000 USDC | 0.004127 USDC | 0.037019 USDC (0.0341 €) | — | 9.05 | 0.179 (n=258) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66624785 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→AERO→[pancakeswap_v3]→WETH | 0.030684 WETH | 0.000031 WETH | 0.000000 WETH | 0.000003 WETH | 0.000028 WETH (0.0340 €) | — | 9.04 | 0.179 (n=258) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66624786 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→AERO→[pancakeswap_v3]→WETH | 0.030684 WETH | 0.000031 WETH | 0.000000 WETH | 0.000003 WETH | 0.000028 WETH (0.0340 €) | — | 9.04 | 0.179 (n=258) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66624785 | USDC→[uniswap_v3]→VIRTUAL→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 43.615843 USDC | 0.040750 USDC | 0.000000 USDC | 0.004114 USDC | 0.036636 USDC (0.0337 €) | — | 8.40 | 0.179 (n=258) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66624786 | USDC→[uniswap_v3]→VIRTUAL→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 43.615843 USDC | 0.040750 USDC | 0.000000 USDC | 0.004127 USDC | 0.036623 USDC (0.0337 €) | — | 8.40 | 0.179 (n=258) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66624785 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→VIRTUAL→[aerodrome_slipstream]→WETH | 0.032798 WETH | 0.000031 WETH | 0.000000 WETH | 0.000003 WETH | 0.000027 WETH (0.0336 €) | — | 8.37 | 0.179 (n=258) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66624786 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→VIRTUAL→[aerodrome_slipstream]→WETH | 0.032798 WETH | 0.000031 WETH | 0.000000 WETH | 0.000003 WETH | 0.000027 WETH (0.0336 €) | — | 8.36 | 0.179 (n=258) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66624785 | USDC→[aerodrome_slipstream]→AERO→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 38.329983 USDC | 0.039798 USDC | 0.000000 USDC | 0.004114 USDC | 0.035684 USDC (0.0328 €) | — | 9.31 | 0.179 (n=258) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66624786 | USDC→[aerodrome_slipstream]→AERO→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 38.329983 USDC | 0.039798 USDC | 0.000000 USDC | 0.004127 USDC | 0.035671 USDC (0.0328 €) | — | 9.31 | 0.179 (n=258) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66624785 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→AERO→[pancakeswap_v3]→WETH | 0.028863 WETH | 0.000030 WETH | 0.000000 WETH | 0.000003 WETH | 0.000027 WETH (0.0328 €) | — | 9.26 | 0.179 (n=258) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66624786 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→AERO→[pancakeswap_v3]→WETH | 0.028863 WETH | 0.000030 WETH | 0.000000 WETH | 0.000003 WETH | 0.000027 WETH (0.0327 €) | — | 9.26 | 0.179 (n=258) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66624785 | USDC→[uniswap_v3]→VIRTUAL→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 40.563924 USDC | 0.039083 USDC | 0.000000 USDC | 0.004114 USDC | 0.034969 USDC (0.0322 €) | — | 8.62 | 0.130 (n=171) | REJECTED | p_lower_below_threshold(0.13<0.75) |

## Fiabilité et décision
- Observations ghost : 9070 ; taux observé 0.246 ; borne inférieure crédible (0.9) 0.241 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.1% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
