# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-18T05:54:51+00:00 ; durée 280.5 min ; blocs 71830395 → 71914556 (20867 vus)

## Connexion
- Requêtes RPC : 191414 ; erreurs : 375 ; latence p50/p95 : 330.4/1,129.8 ms
- Rafraîchissements d'état : 20867 ; âge des données au dernier bloc : 3.84 s ; changements de frais LP observés (pools à frais dynamiques) : 8002
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 26654 ; cycles déclenchés par événement : 8120 ; avance médiane sur le rafraîchissement multicall : 291 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,431.16 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 224 jetons, 11534 routes
- Par DEX : uniswap_v3 116, aerodrome 149, aerodrome_slipstream 82, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 128 (rejetés 2) → 533 jetons ; pools candidats 3500 (énumérés 230, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1449.898538, 'cbBTC': 45185.288373, 'AERO': 0.35437}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,207,730 | 1,431.159839 | 71914556 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,000,487 | 0.031944 | 71914556 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,505,826 | 54.668400 | 71914556 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,788,666 | 0.031971 | 71914556 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,307,577 | 1,428.436229 | 71914556 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,999,568 | 0.000022 | 71914556 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,808,132 | 0.031933 | 71914556 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,482,817 | 1,428.352334 | 71914556 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,373,511 | 2.828513 | 71914556 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,356,418 | 0.999950 | 71914556 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,154,986 | 41,261.691894 | 71914556 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 169 | 1,748,629 | 1,428.319284 | 71914556 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,586,214 | 0.000022 | 71914556 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,327,560 | 1,176,888.094777 | 71914556 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,240,446 | 0.031961 | 71914556 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,235,038 | 54.746975 | 71914556 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,204,547 | 0.038040 | 71914556 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,084,044 | 0.868791 | 71914556 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | USDC/SEND | 3000 | 1,072,945 | 84.408107 | 71914556 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,044,100 | 16.912832 | 71914556 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,033,989 | 1,430.436417 | 71914556 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,003,824 | 0.000000 | 71914556 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 448 | 961,751 | 0.000022 | 71914556 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 951,519 | 0.005981 | 71914556 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 862,983 | 442.534333 | 71914556 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 782,626 | 13,835.192572 | 71914556 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 766,148 | 24.117258 | 71914556 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/AERO | 3000 | 764,958 | 4,039.390327 | 71914556 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 746,795 | 31,780,590.431232 | 71914556 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 716,761 | 0.000000 | 71914556 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 655,289 | 0.000022 | 71914556 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 647,748 | 576,319.627598 | 71914556 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 629,813 | 0.103072 | 71914556 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 627,563 | 22,508,932.448605 | 71914556 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 609,023 | 0.034146 | 71914556 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | CRV/cbBTC | 3000 | 605,270 | 0.000003 | 71914556 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | USDC/NOCK | 3000 | 604,261 | 95.460305 | 71914556 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/MORPHO | 3000 | 597,416 | 996.030099 | 71914556 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | XDP/USDC | 100 | 590,900 | 0.009801 | 71914556 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 584,103 | 0.001636 | 71914556 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | USDC/USDT | 100 | 500,724 | 1.001425 | 71914556 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | TIG/USDC | 10000 | 496,555 | 0.302107 | 71914556 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 484,170 | 0.799141 | 71914556 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 482,918 | 4,236,849.968747 | 71914556 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 474,282 | 0.027065 | 71914556 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 424,552 | 4,033.125560 | 71914556 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 403,664 | 1,428.372007 | 71914556 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 400,836 | 575,483.004235 | 71914556 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 11 | 371,108 | 1.001502 | 71914556 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 361,032 | 1,432.645470 | 71914556 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 352,897 | 360.529031 | 71914556 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 338,193 | 0.000008 | 71914556 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 333,622 | 2.193434 | 71914556 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 313,264 | 0.040806 | 71914556 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71914556 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 280,996 | 5,919.165295 | 71914556 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 280,660 | 2,803,638.918089 | 71914556 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 259,252 | 30.673939 | 71914556 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | WETH/VVV | 8475 | 259,160 | 54.658680 | 71914556 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | DOLA/USDC (stable) | 3000 | 250,803 | 0.691327 | 71914556 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 28986 ; routes examinées : 334324524 ; candidats optimisés : 437667 ; net attendu > 0 : 24 ; dernier cycle 598.8 ms
- Rejets (moteur) : {'spread_below_threshold': 326029251, 'liquidity_below_min': 5208487, 'negative_expected_net': 437643, 'borrow_bound_too_small': 33947, 'cycle_budget_exhausted': 14145}
- Enregistrements de la session : 242293 ; net attendu > 0 : 24 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 242293} ; motifs de rejet : {'below_safety_margin': 24, 'negative_expected_net': 242269, 'p_lower_below_threshold': 24, 'stale_data': 6}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 71909104 | USDC→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC | 860.529259 USDC | 0.013064 USDC | 0.000000 USDC | 0.003209 USDC | 0.009855 USDC (0.0091 €) | — | 0.11 | 0.105 (n=137) | REJECTED | below_safety_margin(9855<172105), p_lower_below_threshold(0.10<0.75) |
| 71909105 | USDC→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC | 860.529259 USDC | 0.013064 USDC | 0.000000 USDC | 0.003209 USDC | 0.009855 USDC (0.0091 €) | — | 0.11 | 0.105 (n=137) | REJECTED | below_safety_margin(9855<172105), p_lower_below_threshold(0.10<0.75) |
| 71895599 | USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 19.148539 USDC | 0.006162 USDC | 0.000000 USDC | 0.004283 USDC | 0.001879 USDC (0.0017 €) | — | 0.98 | 0.294 (n=1777) | REJECTED | below_safety_margin(1879<3829), p_lower_below_threshold(0.29<0.75) |
| 71895600 | USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 19.148539 USDC | 0.006162 USDC | 0.000000 USDC | 0.004283 USDC | 0.001879 USDC (0.0017 €) | — | 0.98 | 0.294 (n=1777) | REJECTED | below_safety_margin(1879<3829), p_lower_below_threshold(0.29<0.75) |
| 71895601 | USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 19.148539 USDC | 0.006162 USDC | 0.000000 USDC | 0.004283 USDC | 0.001879 USDC (0.0017 €) | — | 0.98 | 0.294 (n=1777) | REJECTED | below_safety_margin(1879<3829), p_lower_below_threshold(0.29<0.75) |
| 71895599 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH | 0.013401 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0017 €) | — | 0.98 | 0.294 (n=1777) | REJECTED | below_safety_margin(1317977549894<2680249555570), p_lower_below_threshold(0.29<0.75) |
| 71895600 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH | 0.013401 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0017 €) | — | 0.98 | 0.294 (n=1777) | REJECTED | below_safety_margin(1317977549894<2680249555570), p_lower_below_threshold(0.29<0.75) |
| 71895601 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH | 0.013401 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0017 €) | — | 0.98 | 0.294 (n=1777) | REJECTED | below_safety_margin(1317977549894<2680249555570), p_lower_below_threshold(0.29<0.75) |
| 71895599 | USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 18.067944 USDC | 0.005651 USDC | 0.000000 USDC | 0.004283 USDC | 0.001368 USDC (0.0013 €) | — | 0.76 | 0.294 (n=1777) | REJECTED | below_safety_margin(1368<3613), p_lower_below_threshold(0.29<0.75) |
| 71895600 | USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 18.067944 USDC | 0.005651 USDC | 0.000000 USDC | 0.004283 USDC | 0.001368 USDC (0.0013 €) | — | 0.76 | 0.294 (n=1777) | REJECTED | below_safety_margin(1368<3613), p_lower_below_threshold(0.29<0.75) |
| 71895601 | USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 18.067944 USDC | 0.005651 USDC | 0.000000 USDC | 0.004283 USDC | 0.001368 USDC (0.0013 €) | — | 0.76 | 0.294 (n=1777) | REJECTED | below_safety_margin(1368<3613), p_lower_below_threshold(0.29<0.75) |
| 71895599 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH | 0.012564 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0013 €) | — | 0.76 | 0.294 (n=1777) | REJECTED | below_safety_margin(958848667587<2512758229225), p_lower_below_threshold(0.29<0.75) |
| 71895600 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH | 0.012564 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0013 €) | — | 0.76 | 0.294 (n=1777) | REJECTED | below_safety_margin(958848667587<2512758229225), p_lower_below_threshold(0.29<0.75) |
| 71895601 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH | 0.012564 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0013 €) | — | 0.76 | 0.294 (n=1777) | REJECTED | below_safety_margin(958848667587<2512758229225), p_lower_below_threshold(0.29<0.75) |
| 71909104 | USDC→[uniswap_v3]→AAVE→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 22.448208 USDC | 0.005172 USDC | 0.000000 USDC | 0.004294 USDC | 0.000878 USDC (0.0008 €) | — | 0.39 | 0.294 (n=1777) | REJECTED | below_safety_margin(878<4489), p_lower_below_threshold(0.29<0.75) |
| 71909105 | USDC→[uniswap_v3]→AAVE→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 22.448208 USDC | 0.005172 USDC | 0.000000 USDC | 0.004294 USDC | 0.000878 USDC (0.0008 €) | — | 0.39 | 0.294 (n=1777) | REJECTED | below_safety_margin(878<4489), p_lower_below_threshold(0.29<0.75) |
| 71909104 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→AAVE→[uniswap_v3]→WETH | 0.015891 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0008 €) | — | 0.38 | 0.294 (n=1777) | REJECTED | below_safety_margin(603077019131<3178205863556), p_lower_below_threshold(0.29<0.75) |
| 71909105 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→AAVE→[uniswap_v3]→WETH | 0.015891 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0008 €) | — | 0.38 | 0.294 (n=1777) | REJECTED | below_safety_margin(603077019131<3178205863556), p_lower_below_threshold(0.29<0.75) |
| 71851287 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 20.745419 USDC | 0.004779 USDC | 0.000000 USDC | 0.004179 USDC | 0.000600 USDC (0.0006 €) | — | 0.29 | 0.360 (n=177) | REJECTED | below_safety_margin(600<4149), stale_data(4578ms>4000.0), p_lower_below_threshold(0.36<0.75) |
| 71851287 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 20.745419 USDC | 0.004779 USDC | 0.000000 USDC | 0.004179 USDC | 0.000600 USDC (0.0006 €) | — | 0.29 | 0.360 (n=177) | REJECTED | below_safety_margin(600<4149), stale_data(5128ms>4000.0), p_lower_below_threshold(0.36<0.75) |
| 71851287 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.014176 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0005 €) | — | 0.26 | 0.360 (n=177) | REJECTED | below_safety_margin(363248345018<2835190579943), stale_data(4575ms>4000.0), p_lower_below_threshold(0.36<0.75) |
| 71851287 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.014176 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0005 €) | — | 0.26 | 0.360 (n=177) | REJECTED | below_safety_margin(363248345018<2835190579943), stale_data(5125ms>4000.0), p_lower_below_threshold(0.36<0.75) |
| 71851287 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC | 0.000406 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 0.25 | 0.360 (n=177) | REJECTED | below_safety_margin(1<8), stale_data(4581ms>4000.0), p_lower_below_threshold(0.36<0.75) |
| 71851287 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC | 0.000406 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 0.25 | 0.360 (n=177) | REJECTED | below_safety_margin(1<8), stale_data(5131ms>4000.0), p_lower_below_threshold(0.36<0.75) |

## Fiabilité et décision
- Observations ghost : 9337 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
