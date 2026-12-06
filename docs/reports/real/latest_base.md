# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-06T17:09:54+00:00 ; durée 67.12 min ; blocs 66912930 → 66933076 (6380 vus)

## Connexion
- Requêtes RPC : 45584 ; erreurs : 0 ; latence p50/p95 : 332.6/1,420.5 ms
- Rafraîchissements d'état : 6380 ; âge des données au dernier bloc : 3.95 s ; changements de frais LP observés (pools à frais dynamiques) : 3396
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 0 ; cycles déclenchés par événement : 0 ; avance médiane sur le rafraîchissement multicall : — ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,451.07 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 381 pools, 230 jetons, 11430 routes
- Par DEX : uniswap_v3 110, aerodrome 155, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3544 (énumérés 236, par paires 0), mesurés 383, sous le plancher de 10000.0 $ : 2 → gardés 381 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1436.805802, 'cbBTC': 46427.353484, 'AERO': 0.328047}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,881,445 | 1,451.072760 | 66933076 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 18,578,180 | 0.031044 | 66933076 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,709,869 | 0.031113 | 66933076 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,235,017 | 62.529829 | 66933076 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 4,243,102 | 1,451.796812 | 66933076 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,794,453 | 0.000021 | 66933076 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,926,584 | 0.031032 | 66933076 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,460,257 | 0.997901 | 66933076 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,415,674 | 1,452.214471 | 66933076 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,409,277 | 3.031303 | 66933076 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,136,047 | 43,175.512035 | 66933076 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 169 | 1,841,394 | 1,452.038124 | 66933076 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,463,783 | 0.856718 | 66933076 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,385,437 | 0.000021 | 66933076 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,341,328 | 1,185,162.441804 | 66933076 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2530 | 1,329,972 | 0.031108 | 66933076 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,117,604 | 0.000000 | 66933076 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,115,407 | 14.230026 | 66933076 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,066,387 | 62.093448 | 66933076 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v2 | WETH/USDC | 3000 | 1,043,537 | 1,451.367206 | 66933076 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,035,701 | 90.587959 | 66933076 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/VVV | 3000 | 1,031,114 | 0.043050 | 66933076 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,016,206 | 0.000021 | 66933076 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 937,240 | 0.005722 | 66933076 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 878,194 | 430.095064 | 66933076 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 813,317 | 13,852.595738 | 66933076 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 797,924 | 4,397.086388 | 66933076 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 771,557 | 29,928,669.398330 | 66933076 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 714,646 | 0.000000 | 66933076 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 701,026 | 0.000021 | 66933076 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 697,028 | 486,485.440398 | 66933076 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| aerodrome | USDC/NOCK | 3000 | 683,994 | 91.590424 | 66933076 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | XDP/USDC | 100 | 666,434 | 0.012507 | 66933076 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 657,103 | 22,086,952.317246 | 66933076 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 630,263 | 0.001750 | 66933076 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 596,637 | 0.033107 | 66933076 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 580,326 | 0.089207 | 66933076 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4505 | 517,816 | 38.059754 | 66933076 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 490,230 | 0.804946 | 66933076 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 475,778 | 4,461,454.969856 | 66933076 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 473,482 | 1,453.633090 | 66933076 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | TIG/USDC | 10000 | 472,738 | 0.281355 | 66933076 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 442,585 | 489,446.289583 | 66933076 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 432,661 | 1,451.753541 | 66933076 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 431,906 | 4,373.214336 | 66933076 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 420,962 | 0.022836 | 66933076 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 402,742 | 1,173.499010 | 66933076 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | WETH/UNI | 10000 | 372,812 | 356.937467 | 66933076 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 358,013 | 1.719939 | 66933076 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 338,033 | 1.355803 | 66933076 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 331,415 | 0.000007 | 66933076 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 308,168 | 1.002207 | 66933076 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 307,230 | 0.039249 | 66933076 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 301,122 | 5,680.157148 | 66933076 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 284,634 | 2,786,572.930267 | 66933076 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2745 | 280,804 | 62.543293 | 66933076 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | USDC/REPPO | 3000 | 279,860 | 147.349397 | 66933076 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome | USDC/TALNT | 3000 | 255,706 | 31.530597 | 66933076 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,728 | 0.700390 | 66933076 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,248 | 0.002809 | 66933076 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 6379 ; routes examinées : 72911970 ; candidats optimisés : 24671 ; net attendu > 0 : 44 ; dernier cycle 2095.3 ms
- Rejets (moteur) : {'spread_below_threshold': 70842047, 'liquidity_below_min': 1041358, 'negative_expected_net': 24627, 'borrow_bound_too_small': 12128, 'cycle_budget_exhausted': 501}
- Enregistrements de la session : 7698 ; net attendu > 0 : 44 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 7698} ; motifs de rejet : {'below_safety_margin': 44, 'negative_expected_net': 7654, 'p_lower_below_threshold': 44, 'stale_data': 4}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66927438 | USDC→[aerodrome]→AERO→[aerodrome]→WETH→[pancakeswap_v3]→USDC | 44.523734 USDC | 0.011541 USDC | 0.000000 USDC | 0.004008 USDC | 0.007533 USDC (0.0069 €) | — | 1.69 | 0.226 (n=100) | REJECTED | below_safety_margin(7533<8904), p_lower_below_threshold(0.23<0.75) |
| 66927438 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AERO→[aerodrome]→WETH | 0.030525 WETH | 0.000008 WETH | 0.000000 WETH | 0.000003 WETH | 0.000005 WETH (0.0069 €) | — | 1.69 | 0.226 (n=100) | REJECTED | below_safety_margin(5164122156987<6105077030143), p_lower_below_threshold(0.23<0.75) |
| 66927438 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.001058 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0026 €) | — | 0.57 | 0.158 (n=59) | REJECTED | below_safety_margin(6<21), p_lower_below_threshold(0.16<0.75) |
| 66927438 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.044211 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0025 €) | — | 0.42 | 0.158 (n=59) | REJECTED | below_safety_margin(1878677257549<8842285944578), p_lower_below_threshold(0.16<0.75) |
| 66927438 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 55.290733 USDC | 0.006972 USDC | 0.000000 USDC | 0.004409 USDC | 0.002563 USDC (0.0024 €) | — | 0.46 | 0.158 (n=59) | REJECTED | below_safety_margin(2563<11058), p_lower_below_threshold(0.16<0.75) |
| 66927438 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.001058 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0021 €) | — | 0.47 | 0.158 (n=59) | REJECTED | below_safety_margin(5<21), p_lower_below_threshold(0.16<0.75) |
| 66927439 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.001058 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0021 €) | — | 0.47 | 0.158 (n=59) | REJECTED | below_safety_margin(5<21), p_lower_below_threshold(0.16<0.75) |
| 66927440 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.001058 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0021 €) | — | 0.47 | 0.158 (n=59) | REJECTED | below_safety_margin(5<21), p_lower_below_threshold(0.16<0.75) |
| 66927438 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 51.313864 USDC | 0.006860 USDC | 0.000000 USDC | 0.004629 USDC | 0.002231 USDC (0.0021 €) | — | 0.43 | 0.158 (n=59) | REJECTED | below_safety_margin(2231<10262), p_lower_below_threshold(0.16<0.75) |
| 66927438 | USDC→[aerodrome]→AERO→[aerodrome]→WETH→[uniswap_v3]→USDC | 28.939619 USDC | 0.006176 USDC | 0.000000 USDC | 0.004008 USDC | 0.002168 USDC (0.0020 €) | — | 0.75 | 0.281 (n=255) | REJECTED | below_safety_margin(2168<5787), p_lower_below_threshold(0.28<0.75) |
| 66927438 | WETH→[uniswap_v3]→USDC→[aerodrome]→AERO→[aerodrome]→WETH | 0.020312 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0020 €) | — | 0.73 | 0.281 (n=255) | REJECTED | below_safety_margin(1480952129515<4062396974041), p_lower_below_threshold(0.28<0.75) |
| 66927438 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.033786 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0020 €) | — | 0.43 | 0.158 (n=59) | REJECTED | below_safety_margin(1467148574098<6757272724076), p_lower_below_threshold(0.16<0.75) |
| 66927440 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.042841 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0020 €) | — | 0.34 | 0.158 (n=59) | REJECTED | below_safety_margin(1466942438258<8568224694901), p_lower_below_threshold(0.16<0.75) |
| 66927439 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.042841 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0020 €) | — | 0.34 | 0.158 (n=59) | REJECTED | below_safety_margin(1466625280392<8568224694901), p_lower_below_threshold(0.16<0.75) |
| 66927440 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 49.340485 USDC | 0.006433 USDC | 0.000000 USDC | 0.004408 USDC | 0.002025 USDC (0.0019 €) | — | 0.41 | 0.158 (n=59) | REJECTED | below_safety_margin(2025<9868), p_lower_below_threshold(0.16<0.75) |
| 66927439 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 49.340485 USDC | 0.006433 USDC | 0.000000 USDC | 0.004409 USDC | 0.002024 USDC (0.0019 €) | — | 0.41 | 0.158 (n=59) | REJECTED | below_safety_margin(2024<9868), p_lower_below_threshold(0.16<0.75) |
| 66927439 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.001058 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0017 €) | — | 0.38 | 0.158 (n=59) | REJECTED | below_safety_margin(4<21), p_lower_below_threshold(0.16<0.75) |
| 66927440 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.001058 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0017 €) | — | 0.38 | 0.158 (n=59) | REJECTED | below_safety_margin(4<21), p_lower_below_threshold(0.16<0.75) |
| 66927440 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 41.970149 USDC | 0.006382 USDC | 0.000000 USDC | 0.004629 USDC | 0.001753 USDC (0.0016 €) | — | 0.42 | 0.158 (n=59) | REJECTED | below_safety_margin(1753<8394), p_lower_below_threshold(0.16<0.75) |
| 66927439 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 41.970149 USDC | 0.006382 USDC | 0.000000 USDC | 0.004630 USDC | 0.001752 USDC (0.0016 €) | — | 0.42 | 0.158 (n=59) | REJECTED | below_safety_margin(1752<8394), p_lower_below_threshold(0.16<0.75) |
| 66927440 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.028831 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0016 €) | — | 0.42 | 0.158 (n=59) | REJECTED | below_safety_margin(1198122323596<5766135410190), p_lower_below_threshold(0.16<0.75) |
| 66927439 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.028831 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0016 €) | — | 0.42 | 0.158 (n=59) | REJECTED | below_safety_margin(1197789124896<5766135410190), p_lower_below_threshold(0.16<0.75) |
| 66927438 | USDC→[aerodrome]→AERO→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 57.044658 USDC | 0.005173 USDC | 0.000000 USDC | 0.004208 USDC | 0.000965 USDC (0.0009 €) | — | 0.17 | 0.366 (n=172) | REJECTED | below_safety_margin(965<11408), stale_data(4113ms>4000.0), p_lower_below_threshold(0.37<0.75) |
| 66927438 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AERO→[uniswap_v3]→WETH | 0.039777 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0009 €) | — | 0.16 | 0.366 (n=172) | REJECTED | below_safety_margin(654893624927<7955447914935), stale_data(4107ms>4000.0), p_lower_below_threshold(0.37<0.75) |
| 66927438 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000659 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0009 €) | — | 0.30 | 0.158 (n=59) | REJECTED | below_safety_margin(2<13), p_lower_below_threshold(0.16<0.75) |

## Fiabilité et décision
- Observations ghost : 9084 ; taux observé 0.247 ; borne inférieure crédible (0.9) 0.241 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.1% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
