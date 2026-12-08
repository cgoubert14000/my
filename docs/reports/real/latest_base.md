# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-08T15:21:40+00:00 ; durée 85.23 min ; blocs 67739033 → 67764592 (6968 vus)

## Connexion
- Requêtes RPC : 63939 ; erreurs : 28 ; latence p50/p95 : 246.0/925.5 ms
- Rafraîchissements d'état : 6968 ; âge des données au dernier bloc : 5.95 s ; changements de frais LP observés (pools à frais dynamiques) : 5113
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 16204 ; cycles déclenchés par événement : 4494 ; avance médiane sur le rafraîchissement multicall : 307 ms
- Gaz : base fee 0.005931 gwei ; prix ETH (pool le plus profond) : 1,420.73 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 229 jetons, 11730 routes
- Par DEX : uniswap_v3 113, aerodrome 155, aerodrome_slipstream 80, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3519 (énumérés 234, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1446.950278, 'cbBTC': 47707.199391, 'AERO': 0.309565}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,662,912 | 1,420.725628 | 67764606 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,075,808 | 0.030350 | 67764606 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,562,721 | 0.030388 | 67764606 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,016,486 | 64.157068 | 67764606 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,208,866 | 0.000021 | 67764606 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,020,024 | 1,420.846763 | 67764606 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,907,909 | 0.030346 | 67764606 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,461,108 | 1.000001 | 67764606 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,440,321 | 1,420.284893 | 67764606 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,281,062 | 3.302744 | 67764606 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,146,320 | 40,991.411915 | 67764606 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 107 | 1,801,333 | 1,420.457597 | 67764606 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,555,689 | 0.000021 | 67764606 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,361,389 | 0.855368 | 67764606 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,325,472 | 1,163,452.815734 | 67764606 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,312,702 | 0.030387 | 67764606 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,146,507 | 13.295582 | 67764606 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,070,997 | 0.000000 | 67764606 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,060,860 | 64.207562 | 67764606 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,033,556 | 90.964429 | 67764606 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,028,603 | 1,421.632040 | 67764606 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | USDC/VVV | 3000 | 1,025,345 | 0.045115 | 67764606 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/cbBTC | 580 | 1,017,605 | 0.000021 | 67764606 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 907,933 | 0.005696 | 67764606 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 867,540 | 410.955310 | 67764606 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 822,278 | 13,545.655087 | 67764606 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 740,216 | 31,984,181.634199 | 67764606 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | WETH/AERO | 3000 | 738,996 | 4,688.439331 | 67764606 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 696,352 | 0.000021 | 67764606 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 693,981 | 0.013462 | 67764606 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 676,056 | 499,094.344200 | 67764606 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 674,183 | 0.000000 | 67764606 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 643,269 | 22,087,671.399340 | 67764606 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 637,065 | 85.882442 | 67764606 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 628,516 | 0.103189 | 67764606 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 617,099 | 0.034886 | 67764606 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4530 | 616,471 | 30.990681 | 67764606 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 614,246 | 0.001658 | 67764606 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 505,851 | 1,100.564948 | 67764606 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 480,030 | 0.801173 | 67764606 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 473,232 | 0.275938 | 67764606 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 459,197 | 4,604,756.654683 | 67764606 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 453,668 | 1,421.523677 | 67764606 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 441,045 | 0.024381 | 67764606 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4046 | 427,660 | 500,299.956299 | 67764606 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 423,490 | 1,420.770685 | 67764606 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 402,330 | 4,679.653237 | 67764606 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 356,008 | 366.738297 | 67764606 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 341,821 | 1.930198 | 67764606 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/USDT | 100 | 334,175 | 1.002280 | 67764606 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,686 | 1.349301 | 67764606 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 315,635 | 0.000006 | 67764606 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 314,151 | 0.041037 | 67764606 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 297,768 | 5,568.384766 | 67764606 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 286,126 | 2,737,123.573281 | 67764606 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2730 | 271,977 | 64.061313 | 67764606 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,658 | 31.297233 | 67764606 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,825 | 0.002822 | 67764606 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67764606 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 231,136 | 0.030351 | 67764606 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 11461 ; routes examinées : 134437530 ; candidats optimisés : 247719 ; net attendu > 0 : 18 ; dernier cycle 252.7 ms
- Rejets (moteur) : {'spread_below_threshold': 131147381, 'liquidity_below_min': 1857420, 'negative_expected_net': 247701, 'borrow_bound_too_small': 15090, 'cycle_budget_exhausted': 1109}
- Enregistrements de la session : 158068 ; net attendu > 0 : 18 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 158068} ; motifs de rejet : {'below_safety_margin': 18, 'negative_expected_net': 158050, 'p_lower_below_threshold': 18}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67762610 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→AERO→[uniswap_v3]→USDC | 33.207824 USDC | 0.009794 USDC | 0.000000 USDC | 0.005449 USDC | 0.004345 USDC (0.0040 €) | — | 1.31 | 0.293 (n=1765) | REJECTED | below_safety_margin(4345<6641), p_lower_below_threshold(0.29<0.75) |
| 67762610 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→AERO→[uniswap_v3]→USDC | 33.207824 USDC | 0.009794 USDC | 0.000000 USDC | 0.005449 USDC | 0.004345 USDC (0.0040 €) | — | 1.31 | 0.293 (n=1765) | REJECTED | below_safety_margin(4345<6641), p_lower_below_threshold(0.29<0.75) |
| 67762610 | cbBTC→[aerodrome_slipstream]→AERO→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000696 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0039 €) | — | 1.29 | 0.293 (n=1765) | REJECTED | below_safety_margin(9<13), p_lower_below_threshold(0.29<0.75) |
| 67762610 | cbBTC→[aerodrome_slipstream]→AERO→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000696 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0039 €) | — | 1.29 | 0.293 (n=1765) | REJECTED | below_safety_margin(9<13), p_lower_below_threshold(0.29<0.75) |
| 67747349 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→AERO→[aerodrome_slipstream]→USDC | 20.319604 USDC | 0.006210 USDC | 0.000000 USDC | 0.004379 USDC | 0.001831 USDC (0.0017 €) | — | 0.90 | 0.293 (n=1765) | REJECTED | below_safety_margin(1831<4063), p_lower_below_threshold(0.29<0.75) |
| 67747349 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→AERO→[aerodrome_slipstream]→USDC | 20.319604 USDC | 0.006210 USDC | 0.000000 USDC | 0.004379 USDC | 0.001831 USDC (0.0017 €) | — | 0.90 | 0.293 (n=1765) | REJECTED | below_safety_margin(1831<4063), p_lower_below_threshold(0.29<0.75) |
| 67756097 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 135.349523 USDC | 0.007711 USDC | 0.000000 USDC | 0.005997 USDC | 0.001714 USDC (0.0016 €) | — | 0.13 | 0.125 (n=404) | REJECTED | below_safety_margin(1714<27069), p_lower_below_threshold(0.12<0.75) |
| 67756097 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.094518 WETH | 0.000005 WETH | 0.000000 WETH | 0.000004 WETH | 0.000001 WETH (0.0016 €) | — | 0.13 | 0.125 (n=404) | REJECTED | below_safety_margin(1202711643416<18903568602618), p_lower_below_threshold(0.12<0.75) |
| 67749518 | cbBTC→[aerodrome_slipstream]→AERO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000486 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0013 €) | — | 0.62 | 0.293 (n=1765) | REJECTED | below_safety_margin(3<9), p_lower_below_threshold(0.29<0.75) |
| 67749519 | cbBTC→[aerodrome_slipstream]→AERO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000486 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0013 €) | — | 0.62 | 0.293 (n=1765) | REJECTED | below_safety_margin(3<9), p_lower_below_threshold(0.29<0.75) |
| 67747349 | cbBTC→[aerodrome_slipstream]→AERO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000486 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0013 €) | — | 0.62 | 0.293 (n=1765) | REJECTED | below_safety_margin(3<9), p_lower_below_threshold(0.29<0.75) |
| 67747349 | cbBTC→[aerodrome_slipstream]→AERO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000486 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0013 €) | — | 0.62 | 0.293 (n=1765) | REJECTED | below_safety_margin(3<9), p_lower_below_threshold(0.29<0.75) |
| 67749518 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→AERO→[aerodrome_slipstream]→USDC | 15.971651 USDC | 0.006164 USDC | 0.000000 USDC | 0.005104 USDC | 0.001060 USDC (0.0010 €) | — | 0.66 | 0.293 (n=1765) | REJECTED | below_safety_margin(1060<3194), p_lower_below_threshold(0.29<0.75) |
| 67749519 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→AERO→[aerodrome_slipstream]→USDC | 15.971651 USDC | 0.006164 USDC | 0.000000 USDC | 0.005105 USDC | 0.001059 USDC (0.0010 €) | — | 0.66 | 0.293 (n=1765) | REJECTED | below_safety_margin(1059<3194), p_lower_below_threshold(0.29<0.75) |
| 67749516 | WETH→[aerodrome_slipstream]→VIRTUAL→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.009581 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0007 €) | — | 0.55 | 0.366 (n=172) | REJECTED | below_safety_margin(524618073678<1916137762955), p_lower_below_threshold(0.37<0.75) |
| 67749516 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→VIRTUAL→[aerodrome]→USDC | 13.679739 USDC | 0.005604 USDC | 0.000000 USDC | 0.004857 USDC | 0.000747 USDC (0.0007 €) | — | 0.55 | 0.366 (n=172) | REJECTED | below_safety_margin(747<2735), p_lower_below_threshold(0.37<0.75) |
| 67749517 | WETH→[aerodrome_slipstream]→VIRTUAL→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.009581 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0007 €) | — | 0.54 | 0.366 (n=172) | REJECTED | below_safety_margin(516159789651<1916137762955), p_lower_below_threshold(0.37<0.75) |
| 67749517 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→VIRTUAL→[aerodrome]→USDC | 13.679739 USDC | 0.005604 USDC | 0.000000 USDC | 0.004869 USDC | 0.000735 USDC (0.0007 €) | — | 0.54 | 0.366 (n=172) | REJECTED | below_safety_margin(735<2735), p_lower_below_threshold(0.37<0.75) |

## Fiabilité et décision
- Observations ghost : 9194 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
