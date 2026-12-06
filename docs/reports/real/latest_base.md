# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-06T22:58:12+00:00 ; durée 73.1 min ; blocs 67015635 → 67037552 (7899 vus)

## Connexion
- Requêtes RPC : 69180 ; erreurs : 10 ; latence p50/p95 : 98.9/826.4 ms
- Rafraîchissements d'état : 7899 ; âge des données au dernier bloc : 6.01 s ; changements de frais LP observés (pools à frais dynamiques) : 3098
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 1494 ; cycles déclenchés par événement : 315 ; avance médiane sur le rafraîchissement multicall : 130 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,424.11 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 230 jetons, 11496 routes
- Par DEX : uniswap_v3 111, aerodrome 155, aerodrome_slipstream 81, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3538 (énumérés 236, par paires 0), mesurés 386, sous le plancher de 10000.0 $ : 3 → gardés 383 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1445.143306, 'cbBTC': 46571.041568, 'AERO': 0.329364}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,733,817 | 1,424.105351 | 67037569 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 18,429,302 | 0.031160 | 67037569 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,576,361 | 0.031154 | 67037569 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,222,531 | 60.426855 | 67037569 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 4,157,322 | 1,425.798139 | 67037569 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,727,867 | 0.000022 | 67037569 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,865,986 | 0.031165 | 67037569 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,408,382 | 0.997318 | 67037569 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,390,783 | 3.063934 | 67037569 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,373,001 | 1,425.991280 | 67037569 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | WETH/KTA | 3000 | 2,141,409 | 41,377.627293 | 67037569 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 169 | 1,811,560 | 1,426.171118 | 67037569 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,339,527 | 0.000022 | 67037569 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,322,540 | 1,174,183.773113 | 67037569 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,302,998 | 0.031155 | 67037569 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,106,838 | 14.509562 | 67037569 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,098,598 | 0.000000 | 67037569 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,065,090 | 60.868443 | 67037569 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,040,318 | 0.042381 | 67037569 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,035,699 | 90.588391 | 67037569 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,033,828 | 1,427.980481 | 67037569 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 556 | 995,560 | 0.000022 | 67037569 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 915,223 | 0.005687 | 67037569 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 862,189 | 429.422019 | 67037569 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 796,925 | 13,784.113103 | 67037569 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 787,085 | 4,374.189271 | 67037569 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 751,561 | 30,702,789.266980 | 67037569 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 701,137 | 87.166323 | 67037569 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 692,138 | 0.000000 | 67037569 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 688,572 | 0.000022 | 67037569 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 678,536 | 497,344.685349 | 67037569 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 664,315 | 0.012447 | 67037569 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 647,939 | 21,908,976.055341 | 67037569 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 613,996 | 0.001738 | 67037569 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 601,545 | 0.033525 | 67037569 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 581,811 | 0.089600 | 67037569 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4505 | 517,811 | 38.062163 | 67037569 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | TIG/USDC | 10000 | 506,045 | 0.315362 | 67037569 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 483,993 | 4,156,220.876433 | 67037569 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 481,921 | 0.802267 | 67037569 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| aerodrome | WETH/USDC | 3000 | 469,062 | 1,427.094351 | 67037569 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 429,408 | 494,395.900997 | 67037569 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/AERO | 10000 | 425,591 | 4,396.817044 | 67037569 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 424,752 | 1,425.731730 | 67037569 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | FLOCK/USDC | 3000 | 415,977 | 0.022454 | 67037569 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 403,367 | 1,144.229219 | 67037569 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | WETH/UNI | 10000 | 365,374 | 357.673329 | 67037569 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 353,580 | 1.748424 | 67037569 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 339,312 | 1.346904 | 67037569 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 326,145 | 0.000007 | 67037569 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 308,620 | 0.039605 | 67037569 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 307,678 | 1.002055 | 67037569 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 295,924 | 5,664.850594 | 67037569 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 286,861 | 2,637,774.350783 | 67037569 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 284,430 | 143.788991 | 67037569 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome_slipstream | WETH/VVV | 2706 | 279,377 | 60.415067 | 67037569 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 255,946 | 31.471512 | 67037569 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,731 | 0.700404 | 67037569 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,334 | 0.002811 | 67037569 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| uniswap_v3 | WETH/ADS | 3000 | 229,747 | 5,291.578819 | 67037569 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |

## Recherche d'opportunités
- Cycles : 8213 ; routes examinées : 94416648 ; candidats optimisés : 113414 ; net attendu > 0 : 94 ; dernier cycle 225.0 ms
- Rejets (moteur) : {'spread_below_threshold': 91864611, 'liquidity_below_min': 1394923, 'negative_expected_net': 113320, 'cycle_budget_exhausted': 19150, 'borrow_bound_too_small': 17258}
- Enregistrements de la session : 36592 ; net attendu > 0 : 94 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 36592} ; motifs de rejet : {'below_safety_margin': 94, 'negative_expected_net': 36498, 'p_lower_below_threshold': 94, 'stale_data': 8}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67030998 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.033938 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0075 €) | — | 1.67 | 0.290 (n=1746) | REJECTED | below_safety_margin(5670026976237<6787632483923), p_lower_below_threshold(0.29<0.75) |
| 67030994 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.033938 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0075 €) | — | 1.67 | 0.290 (n=1746) | REJECTED | below_safety_margin(5669089920587<6787632483923), p_lower_below_threshold(0.29<0.75) |
| 67030995 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.033938 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0075 €) | — | 1.67 | 0.290 (n=1746) | REJECTED | below_safety_margin(5669089920587<6787632483923), p_lower_below_threshold(0.29<0.75) |
| 67030996 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.033938 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0075 €) | — | 1.67 | 0.290 (n=1746) | REJECTED | below_safety_margin(5669089920587<6787632483923), p_lower_below_threshold(0.29<0.75) |
| 67030997 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.033938 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0075 €) | — | 1.67 | 0.290 (n=1746) | REJECTED | below_safety_margin(5669089920587<6787632483923), p_lower_below_threshold(0.29<0.75) |
| 67030993 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.033938 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0075 €) | — | 1.67 | 0.290 (n=1746) | REJECTED | below_safety_margin(5666278753637<6787632483923), p_lower_below_threshold(0.29<0.75) |
| 67030998 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 47.443560 USDC | 0.012586 USDC | 0.000000 USDC | 0.004609 USDC | 0.007977 USDC (0.0073 €) | — | 1.68 | 0.290 (n=1746) | REJECTED | below_safety_margin(7977<9488), p_lower_below_threshold(0.29<0.75) |
| 67030994 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 47.443560 USDC | 0.012586 USDC | 0.000000 USDC | 0.004611 USDC | 0.007975 USDC (0.0073 €) | — | 1.68 | 0.290 (n=1746) | REJECTED | below_safety_margin(7975<9488), p_lower_below_threshold(0.29<0.75) |
| 67030995 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 47.443560 USDC | 0.012586 USDC | 0.000000 USDC | 0.004611 USDC | 0.007975 USDC (0.0073 €) | — | 1.68 | 0.290 (n=1746) | REJECTED | below_safety_margin(7975<9488), p_lower_below_threshold(0.29<0.75) |
| 67030996 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 47.443560 USDC | 0.012586 USDC | 0.000000 USDC | 0.004611 USDC | 0.007975 USDC (0.0073 €) | — | 1.68 | 0.290 (n=1746) | REJECTED | below_safety_margin(7975<9488), p_lower_below_threshold(0.29<0.75) |
| 67030997 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 47.443560 USDC | 0.012586 USDC | 0.000000 USDC | 0.004611 USDC | 0.007975 USDC (0.0073 €) | — | 1.68 | 0.290 (n=1746) | REJECTED | below_safety_margin(7975<9488), p_lower_below_threshold(0.29<0.75) |
| 67030993 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 47.443560 USDC | 0.012586 USDC | 0.000000 USDC | 0.004615 USDC | 0.007971 USDC (0.0073 €) | — | 1.68 | 0.290 (n=1746) | REJECTED | below_safety_margin(7971<9488), p_lower_below_threshold(0.29<0.75) |
| 67030993 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.001058 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0072 €) | — | 1.61 | 0.290 (n=1746) | REJECTED | below_safety_margin(17<21), p_lower_below_threshold(0.29<0.75) |
| 67030994 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.001058 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0072 €) | — | 1.61 | 0.290 (n=1746) | REJECTED | below_safety_margin(17<21), p_lower_below_threshold(0.29<0.75) |
| 67030995 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.001058 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0072 €) | — | 1.61 | 0.290 (n=1746) | REJECTED | below_safety_margin(17<21), p_lower_below_threshold(0.29<0.75) |
| 67030996 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.001058 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0072 €) | — | 1.61 | 0.290 (n=1746) | REJECTED | below_safety_margin(17<21), p_lower_below_threshold(0.29<0.75) |
| 67030997 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.001058 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0072 €) | — | 1.61 | 0.290 (n=1746) | REJECTED | below_safety_margin(17<21), p_lower_below_threshold(0.29<0.75) |
| 67030998 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.001058 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0072 €) | — | 1.61 | 0.290 (n=1746) | REJECTED | below_safety_margin(17<21), p_lower_below_threshold(0.29<0.75) |
| 67030998 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 49.118519 USDC | 0.009352 USDC | 0.000000 USDC | 0.004609 USDC | 0.004743 USDC (0.0044 €) | — | 0.97 | 0.290 (n=1746) | REJECTED | below_safety_margin(4743<9823), p_lower_below_threshold(0.29<0.75) |
| 67030994 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 49.118519 USDC | 0.009352 USDC | 0.000000 USDC | 0.004611 USDC | 0.004741 USDC (0.0044 €) | — | 0.97 | 0.290 (n=1746) | REJECTED | below_safety_margin(4741<9823), p_lower_below_threshold(0.29<0.75) |
| 67030995 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 49.118519 USDC | 0.009352 USDC | 0.000000 USDC | 0.004611 USDC | 0.004741 USDC (0.0044 €) | — | 0.97 | 0.290 (n=1746) | REJECTED | below_safety_margin(4741<9823), p_lower_below_threshold(0.29<0.75) |
| 67030996 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 49.118519 USDC | 0.009352 USDC | 0.000000 USDC | 0.004611 USDC | 0.004741 USDC (0.0044 €) | — | 0.97 | 0.290 (n=1746) | REJECTED | below_safety_margin(4741<9823), p_lower_below_threshold(0.29<0.75) |
| 67030997 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 49.118519 USDC | 0.009352 USDC | 0.000000 USDC | 0.004611 USDC | 0.004741 USDC (0.0044 €) | — | 0.97 | 0.290 (n=1746) | REJECTED | below_safety_margin(4741<9823), p_lower_below_threshold(0.29<0.75) |
| 67030993 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 49.118519 USDC | 0.009352 USDC | 0.000000 USDC | 0.004615 USDC | 0.004737 USDC (0.0044 €) | — | 0.96 | 0.290 (n=1746) | REJECTED | below_safety_margin(4737<9823), p_lower_below_threshold(0.29<0.75) |
| 67030998 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.033938 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0043 €) | — | 0.97 | 0.290 (n=1746) | REJECTED | below_safety_margin(3299578078582<6787632483923), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9090 ; taux observé 0.247 ; borne inférieure crédible (0.9) 0.241 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.1% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
