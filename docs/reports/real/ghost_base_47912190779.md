# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-08T01:26:09+00:00 ; durée 282.31 min ; blocs 67429248 → 67513926 (16769 vus)

## Connexion
- Requêtes RPC : 170326 ; erreurs : 0 ; latence p50/p95 : 378.8/1,203.1 ms
- Rafraîchissements d'état : 16769 ; âge des données au dernier bloc : 7.46 s ; changements de frais LP observés (pools à frais dynamiques) : 9652
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 27695 ; cycles déclenchés par événement : 10048 ; avance médiane sur le rafraîchissement multicall : 363 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,433.99 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 230 jetons, 11432 routes
- Par DEX : uniswap_v3 113, aerodrome 155, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3535 (énumérés 234, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1457.456073, 'cbBTC': 47718.479989, 'AERO': 0.320324}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,857,860 | 1,433.987044 | 67513948 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,030,072 | 0.030583 | 67513948 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,673,058 | 0.030507 | 67513948 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,267,265 | 60.365239 | 67513948 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,233,715 | 0.000021 | 67513948 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,163,486 | 1,433.876772 | 67513948 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,922,199 | 0.030595 | 67513948 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,479,156 | 1,434.119135 | 67513948 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,472,513 | 0.996911 | 67513948 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,339,833 | 3.188762 | 67513948 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,122,326 | 42,711.689082 | 67513948 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 123 | 1,828,112 | 1,433.965276 | 67513948 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,520,144 | 0.000021 | 67513948 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,253 | 0.853280 | 67513948 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,337,030 | 1,164,870.008324 | 67513948 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,324,945 | 0.030521 | 67513948 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,126,164 | 13.885329 | 67513948 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,090,046 | 60.411281 | 67513948 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,080,549 | 0.000000 | 67513948 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 1,074,116 | 0.042053 | 67513948 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,035,200 | 90.675707 | 67513948 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,033,320 | 1,433.988010 | 67513948 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 484 | 1,018,559 | 0.000021 | 67513948 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 908,228 | 0.005587 | 67513948 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 867,235 | 432.295551 | 67513948 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 809,856 | 14,151.876481 | 67513948 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 765,720 | 4,564.363952 | 67513948 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 746,112 | 31,480,250.355980 | 67513948 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 724,868 | 0.014660 | 67513948 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 697,218 | 0.000021 | 67513948 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 683,442 | 496,947.131632 | 67513948 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 668,488 | 0.000000 | 67513948 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome | USDC/NOCK | 3000 | 650,070 | 82.480561 | 67513948 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/TOSHI | 10000 | 643,624 | 22,419,513.830896 | 67513948 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 634,806 | 0.105245 | 67513948 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 614,591 | 0.001654 | 67513948 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 603,472 | 0.033706 | 67513948 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4540 | 570,926 | 34.108196 | 67513948 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 501,054 | 1,110.179918 | 67513948 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 485,265 | 0.802267 | 67513948 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 474,904 | 0.277636 | 67513948 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 469,689 | 1,436.005574 | 67513948 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 469,443 | 4,488,107.928072 | 67513948 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 432,624 | 495,124.679217 | 67513948 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | FLOCK/USDC | 3000 | 431,883 | 0.023666 | 67513948 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 424,977 | 1,433.961426 | 67513948 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 418,328 | 4,563.285810 | 67513948 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 357,974 | 370.606802 | 67513948 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 341,925 | 1.938915 | 67513948 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,879 | 1.348427 | 67513948 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 323,826 | 0.000007 | 67513948 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 307,085 | 0.039212 | 67513948 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 302,957 | 1.002987 | 67513948 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 297,277 | 5,691.577091 | 67513948 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 285,658 | 2,795,309.871959 | 67513948 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2745 | 280,442 | 60.346652 | 67513948 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,410 | 31.357803 | 67513948 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,386 | 0.002834 | 67513948 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67513948 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/ADS | 3000 | 232,845 | 5,221.618350 | 67513948 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |

## Recherche d'opportunités
- Cycles : 26816 ; routes examinées : 255745272 ; candidats optimisés : 499048 ; net attendu > 0 : 304 ; dernier cycle 2421.2 ms
- Rejets (moteur) : {'spread_below_threshold': 247928776, 'liquidity_below_min': 4643969, 'negative_expected_net': 498744, 'unquotable': 424156, 'borrow_bound_too_small': 38662, 'cycle_budget_exhausted': 1127}
- Enregistrements de la session : 260408 ; net attendu > 0 : 304 ; simulés (eth_call de la vraie tx) : 6 (ok 0, échec 6) ; étiquettes ghost N+1 : 0/6 positives
- Décisions : {'REJECTED': 260408} ; motifs de rejet : {'below_safety_margin': 282, 'negative_expected_net': 260104, 'p_lower_below_threshold': 268, 'reliability_not_demonstrated': 36, 'simulation_failed': 6, 'stale_data': 6}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67464584 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 502.416600 USDC | 0.125895 USDC | 0.000000 USDC | 0.003277 USDC | 0.122618 USDC (0.1128 €) | — | 2.44 | 0.104 (n=129) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67464584 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.345495 WETH | 0.000086 WETH | 0.000000 WETH | 0.000002 WETH | 0.000084 WETH (0.1126 €) | — | 2.44 | 0.104 (n=129) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.10<0.75) |
| 67494871 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.173516 WETH | 0.000075 WETH | 0.000000 WETH | 0.000002 WETH | 0.000073 WETH (0.0970 €) | — | 4.21 | 0.081 (n=530) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.08<0.75) |
| 67494871 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 248.898804 USDC | 0.108388 USDC | 0.000000 USDC | 0.003252 USDC | 0.105136 USDC (0.0967 €) | — | 4.22 | 0.081 (n=530) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 67494871 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.239326 WETH | 0.000070 WETH | 0.000000 WETH | 0.000003 WETH | 0.000067 WETH (0.0887 €) | — | 2.79 | 0.153 (n=61) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.15<0.75) |
| 67494871 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 333.280140 USDC | 0.100421 USDC | 0.000000 USDC | 0.004351 USDC | 0.096070 USDC (0.0884 €) | — | 2.88 | 0.153 (n=61) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 67494871 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.006683 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0883 €) | — | 3.04 | 0.315 (n=20) | REJECTED | reliability_not_demonstrated |
| 67464584 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 373.702455 USDC | 0.094642 USDC | 0.000000 USDC | 0.003497 USDC | 0.091145 USDC (0.0839 €) | — | 2.44 | 0.122 (n=398) | REJECTED | p_lower_below_threshold(0.12<0.75) |
| 67464584 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.257209 WETH | 0.000065 WETH | 0.000000 WETH | 0.000002 WETH | 0.000063 WETH (0.0837 €) | — | 2.43 | 0.122 (n=398) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.12<0.75) |
| 67494871 | WETH→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.228214 WETH | 0.000061 WETH | 0.000000 WETH | 0.000003 WETH | 0.000058 WETH (0.0773 €) | — | 2.55 | 0.291 (n=1757) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.29<0.75) |
| 67494871 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 330.058082 USDC | 0.088285 USDC | 0.000000 USDC | 0.004351 USDC | 0.083934 USDC (0.0772 €) | — | 2.54 | 0.291 (n=1757) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 67494871 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→cbBTC | 0.006356 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0770 €) | — | 2.78 | 0.291 (n=1757) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 67494871 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.248092 WETH | 0.000057 WETH | 0.000000 WETH | 0.000002 WETH | 0.000054 WETH (0.0721 €) | — | 2.19 | 0.121 (n=400) | REJECTED | p_lower_below_threshold(0.12<0.75) |
| 67494871 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 355.437601 USDC | 0.081330 USDC | 0.000000 USDC | 0.003252 USDC | 0.078078 USDC (0.0718 €) | — | 2.20 | 0.121 (n=400) | REJECTED | p_lower_below_threshold(0.12<0.75) |
| 67464584 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 350.373572 USDC | 0.063049 USDC | 0.000000 USDC | 0.004384 USDC | 0.058665 USDC (0.0540 €) | — | 1.67 | 0.291 (n=1757) | REJECTED | below_safety_margin(58665<70074), p_lower_below_threshold(0.29<0.75) |
| 67464584 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.248492 WETH | 0.000043 WETH | 0.000000 WETH | 0.000003 WETH | 0.000040 WETH (0.0539 €) | — | 1.62 | 0.291 (n=1757) | REJECTED | below_safety_margin(40315636868121<49698422477275), p_lower_below_threshold(0.29<0.75) |
| 67464584 | cbBTC→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.007993 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0537 €) | — | 1.53 | 0.291 (n=1757) | REJECTED | below_safety_margin(122<159), p_lower_below_threshold(0.29<0.75) |
| 67486731 | cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.005937 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0464 €) | — | 1.79 | 0.121 (n=400) | REJECTED | below_safety_margin(106<118), p_lower_below_threshold(0.12<0.75) |
| 67486731 | USDC→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 282.482117 USDC | 0.053142 USDC | 0.000000 USDC | 0.003291 USDC | 0.049851 USDC (0.0459 €) | — | 1.76 | 0.121 (n=400) | REJECTED | below_safety_margin(49851<56496), p_lower_below_threshold(0.12<0.75) |
| 67494871 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.073922 WETH | 0.000034 WETH | 0.000000 WETH | 0.000003 WETH | 0.000031 WETH (0.0405 €) | — | 4.13 | 0.243 (n=1386) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67494871 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.002260 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0405 €) | — | 4.12 | 0.243 (n=1386) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67494871 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 107.146829 USDC | 0.048542 USDC | 0.000000 USDC | 0.004570 USDC | 0.043972 USDC (0.0405 €) | — | 4.10 | 0.243 (n=1386) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67494871 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.150789 WETH | 0.000031 WETH | 0.000000 WETH | 0.000003 WETH | 0.000028 WETH (0.0375 €) | — | 1.87 | 0.153 (n=61) | REJECTED | below_safety_margin(28268585908513<30157827966254), p_lower_below_threshold(0.15<0.75) |
| 67494871 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.004235 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0374 €) | — | 2.03 | 0.153 (n=61) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 67494871 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 210.298133 USDC | 0.044933 USDC | 0.000000 USDC | 0.004351 USDC | 0.040582 USDC (0.0373 €) | — | 1.93 | 0.153 (n=61) | REJECTED | below_safety_margin(40582<42059), p_lower_below_threshold(0.15<0.75) |

## Fiabilité et décision
- Observations ghost : 9167 ; taux observé 0.249 ; borne inférieure crédible (0.9) 0.243 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.3% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
