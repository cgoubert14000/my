# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-08T02:03:01+00:00 ; durée 319.18 min ; blocs 67429248 → 67524983 (18941 vus)

## Connexion
- Requêtes RPC : 193398 ; erreurs : 0 ; latence p50/p95 : 445.9/1,266.8 ms
- Rafraîchissements d'état : 18941 ; âge des données au dernier bloc : 7.45 s ; changements de frais LP observés (pools à frais dynamiques) : 10776
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 30991 ; cycles déclenchés par événement : 11312 ; avance médiane sur le rafraîchissement multicall : 357 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,430.51 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 230 jetons, 11432 routes
- Par DEX : uniswap_v3 113, aerodrome 155, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3535 (énumérés 234, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1457.456073, 'cbBTC': 47718.479989, 'AERO': 0.320324}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,729,772 | 1,430.506035 | 67525002 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,032,333 | 0.030461 | 67525002 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,667,028 | 0.030538 | 67525002 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,242,697 | 60.546281 | 67525002 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,243,927 | 0.000021 | 67525002 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,152,819 | 1,428.670451 | 67525002 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,921,455 | 0.030449 | 67525002 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,476,352 | 0.996911 | 67525002 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,474,173 | 1,428.139898 | 67525002 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,339,833 | 3.188762 | 67525002 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,118,134 | 42,673.015921 | 67525002 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,824,046 | 1,428.301145 | 67525002 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,521,976 | 0.000021 | 67525002 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,277 | 0.853280 | 67525002 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,333,784 | 1,164,870.008324 | 67525002 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2555 | 1,324,283 | 0.030523 | 67525002 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,122,660 | 14.007580 | 67525002 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,086,390 | 60.411287 | 67525002 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,077,930 | 0.000000 | 67525002 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 1,070,547 | 0.042348 | 67525002 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,035,200 | 90.675707 | 67525002 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,032,067 | 1,430.932389 | 67525002 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 592 | 1,019,959 | 0.000021 | 67525002 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 906,024 | 0.005587 | 67525002 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 865,380 | 431.668889 | 67525002 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 810,296 | 14,150.784712 | 67525002 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 765,367 | 4,563.801442 | 67525002 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 744,336 | 31,476,055.118166 | 67525002 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 729,657 | 0.014850 | 67525002 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 698,230 | 0.000021 | 67525002 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 682,266 | 495,989.062812 | 67525002 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 670,777 | 0.000000 | 67525002 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome | USDC/NOCK | 3000 | 650,066 | 82.481529 | 67525002 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/TOSHI | 10000 | 642,735 | 22,379,732.948843 | 67525002 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 636,052 | 0.105584 | 67525002 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 616,130 | 0.001657 | 67525002 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 604,818 | 0.033804 | 67525002 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4510 | 569,326 | 34.229987 | 67525002 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 500,339 | 1,108.630162 | 67525002 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 484,088 | 0.802267 | 67525002 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 474,858 | 0.277582 | 67525002 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 469,118 | 1,432.372112 | 67525002 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 468,303 | 4,488,107.928072 | 67525002 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 433,070 | 0.023759 | 67525002 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 432,011 | 493,200.802031 | 67525002 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 424,039 | 1,428.720436 | 67525002 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 417,820 | 4,563.285810 | 67525002 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 357,107 | 370.604648 | 67525002 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 343,384 | 1.918845 | 67525002 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,879 | 1.348427 | 67525002 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 323,984 | 0.000007 | 67525002 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 306,884 | 0.039161 | 67525002 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 302,802 | 1.002994 | 67525002 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 296,556 | 5,691.577091 | 67525002 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 285,332 | 2,788,399.655707 | 67525002 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2766 | 279,497 | 60.576220 | 67525002 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,410 | 31.357803 | 67525002 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,386 | 0.002834 | 67525002 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67525002 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 232,280 | 0.030461 | 67525002 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 30252 ; routes examinées : 295025624 ; candidats optimisés : 559884 ; net attendu > 0 : 554 ; dernier cycle 2665.0 ms
- Rejets (moteur) : {'spread_below_threshold': 285917358, 'liquidity_below_min': 5477443, 'negative_expected_net': 559330, 'unquotable': 465674, 'borrow_bound_too_small': 45212, 'cycle_budget_exhausted': 1694}
- Enregistrements de la session : 287052 ; net attendu > 0 : 554 ; simulés (eth_call de la vraie tx) : 9 (ok 2, échec 7) ; étiquettes ghost N+1 : 1/9 positives
- Décisions : {'REJECTED': 287052} ; motifs de rejet : {'below_safety_margin': 474, 'negative_expected_net': 286498, 'p_lower_below_threshold': 514, 'reliability_not_demonstrated': 40, 'sim_below_estimate': 2, 'simulation_failed': 7, 'stale_data': 19}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67518103 | cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.019836 cbBTC | 0.000006 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000005 cbBTC (0.2361 €) | — | 2.76 | 0.291 (n=1758) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 67518103 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.680720 WETH | 0.000183 WETH | 0.000000 WETH | 0.000004 WETH | 0.000179 WETH (0.2360 €) | 0.000014 WETH | 2.63 | 0.291 (n=1758) | REJECTED | sim_below_estimate(17735309333980<182553524105856), p_lower_below_threshold(0.29<0.75) |
| 67518103 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 933.650453 USDC | 0.261236 USDC | 0.000000 USDC | 0.004998 USDC | 0.256238 USDC (0.2357 €) | — | 2.74 | 0.291 (n=1758) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 67518103 | cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→cbBTC | 0.016375 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000003 cbBTC (0.1426 €) | — | 2.02 | 0.291 (n=1758) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 67518103 | WETH→[uniswap_v3]→cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.536260 WETH | 0.000111 WETH | 0.000000 WETH | 0.000003 WETH | 0.000108 WETH (0.1426 €) | — | 2.02 | 0.291 (n=1758) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.29<0.75) |
| 67518103 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→cbBTC→[uniswap_v3]→USDC | 817.748819 USDC | 0.159311 USDC | 0.000000 USDC | 0.004780 USDC | 0.154531 USDC (0.1422 €) | — | 1.89 | 0.291 (n=1758) | REJECTED | below_safety_margin(154531<163549), p_lower_below_threshold(0.29<0.75) |
| 67518103 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.318031 WETH | 0.000091 WETH | 0.000000 WETH | 0.000003 WETH | 0.000088 WETH (0.1161 €) | 0.000011 WETH | 2.77 | 0.121 (n=400) | REJECTED | sim_below_estimate(13598669222427<90607544393008), p_lower_below_threshold(0.12<0.75) |
| 67518103 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 455.884105 USDC | 0.129750 USDC | 0.000000 USDC | 0.003683 USDC | 0.126067 USDC (0.1160 €) | — | 2.77 | 0.121 (n=400) | REJECTED | p_lower_below_threshold(0.12<0.75) |
| 67464584 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 502.416600 USDC | 0.125895 USDC | 0.000000 USDC | 0.003277 USDC | 0.122618 USDC (0.1128 €) | — | 2.44 | 0.104 (n=129) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67464584 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.345495 WETH | 0.000086 WETH | 0.000000 WETH | 0.000002 WETH | 0.000084 WETH (0.1126 €) | — | 2.44 | 0.104 (n=129) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.10<0.75) |
| 67494871 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.173516 WETH | 0.000075 WETH | 0.000000 WETH | 0.000002 WETH | 0.000073 WETH (0.0970 €) | — | 4.21 | 0.081 (n=530) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.08<0.75) |
| 67494871 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 248.898804 USDC | 0.108388 USDC | 0.000000 USDC | 0.003252 USDC | 0.105136 USDC (0.0967 €) | — | 4.22 | 0.081 (n=530) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 67518135 | cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.012897 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0922 €) | — | 1.66 | 0.291 (n=1760) | REJECTED | below_safety_margin(214<257), p_lower_below_threshold(0.29<0.75) |
| 67518136 | cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.012897 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0922 €) | — | 1.66 | 0.291 (n=1760) | REJECTED | below_safety_margin(214<257), p_lower_below_threshold(0.29<0.75) |
| 67518135 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.431165 WETH | 0.000073 WETH | 0.000000 WETH | 0.000003 WETH | 0.000070 WETH (0.0921 €) | — | 1.62 | 0.291 (n=1760) | REJECTED | below_safety_margin(69810564717623<86232903099314), p_lower_below_threshold(0.29<0.75) |
| 67518136 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.431165 WETH | 0.000073 WETH | 0.000000 WETH | 0.000003 WETH | 0.000070 WETH (0.0921 €) | — | 1.62 | 0.291 (n=1760) | REJECTED | below_safety_margin(69810564717623<86232903099314), p_lower_below_threshold(0.29<0.75) |
| 67518135 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 580.638259 USDC | 0.103966 USDC | 0.000000 USDC | 0.004344 USDC | 0.099622 USDC (0.0917 €) | — | 1.72 | 0.291 (n=1760) | REJECTED | below_safety_margin(99622<116127), p_lower_below_threshold(0.29<0.75) |
| 67518136 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 580.638259 USDC | 0.103966 USDC | 0.000000 USDC | 0.004344 USDC | 0.099622 USDC (0.0917 €) | — | 1.72 | 0.291 (n=1760) | REJECTED | below_safety_margin(99622<116127), p_lower_below_threshold(0.29<0.75) |
| 67494871 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.239326 WETH | 0.000070 WETH | 0.000000 WETH | 0.000003 WETH | 0.000067 WETH (0.0887 €) | — | 2.79 | 0.153 (n=61) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.15<0.75) |
| 67494871 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 333.280140 USDC | 0.100421 USDC | 0.000000 USDC | 0.004351 USDC | 0.096070 USDC (0.0884 €) | — | 2.88 | 0.153 (n=61) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 67494871 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.006683 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0883 €) | — | 3.04 | 0.315 (n=20) | REJECTED | reliability_not_demonstrated |
| 67464584 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 373.702455 USDC | 0.094642 USDC | 0.000000 USDC | 0.003497 USDC | 0.091145 USDC (0.0839 €) | — | 2.44 | 0.122 (n=398) | REJECTED | p_lower_below_threshold(0.12<0.75) |
| 67464584 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.257209 WETH | 0.000065 WETH | 0.000000 WETH | 0.000002 WETH | 0.000063 WETH (0.0837 €) | — | 2.43 | 0.122 (n=398) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.12<0.75) |
| 67518103 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.309081 WETH | 0.000065 WETH | 0.000000 WETH | 0.000003 WETH | 0.000061 WETH (0.0808 €) | — | 1.98 | 0.291 (n=1758) | REJECTED | below_safety_margin(61282711700434<61816138092908), p_lower_below_threshold(0.29<0.75) |
| 67518103 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 439.516301 USDC | 0.092450 USDC | 0.000000 USDC | 0.004780 USDC | 0.087670 USDC (0.0807 €) | — | 1.99 | 0.291 (n=1758) | REJECTED | below_safety_margin(87670<87903), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9170 ; taux observé 0.249 ; borne inférieure crédible (0.9) 0.243 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.3% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
