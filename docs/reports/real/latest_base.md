# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-04T14:34:49+00:00 ; durée 146.76 min ; blocs 65978517 → 66022535 (13659 vus)

## Connexion
- Requêtes RPC : 111674 ; erreurs : 90 ; latence p50/p95 : 208.8/1,065.0 ms
- Rafraîchissements d'état : 13659 ; âge des données au dernier bloc : 6.54 s ; changements de frais LP observés (pools à frais dynamiques) : 8537
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 37396 ; cycles déclenchés par événement : 8554 ; avance médiane sur le rafraîchissement multicall : 293 ms
- Gaz : base fee 0.006303 gwei ; prix ETH (pool le plus profond) : 1,590.14 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 392 pools, 237 jetons, 11064 routes
- Par DEX : uniswap_v3 114, aerodrome 161, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 9, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 138 (rejetés 2) → 543 jetons ; pools candidats 3557 (énumérés 240, par paires 0), mesurés 394, sous le plancher de 10000.0 $ : 2 → gardés 392 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1564.700023, 'cbBTC': 51064.075234, 'AERO': 0.354851}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 100,225,369 | 1,590.139012 | 66022553 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 24,387,965 | 0.030628 | 66022553 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,771,668 | 0.030586 | 66022553 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,469,165 | 69.713776 | 66022553 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 5,443,288 | 1,586.562146 | 66022553 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,501,199 | 0.000019 | 66022553 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,693,576 | 0.030623 | 66022553 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,919,318 | 1,585.777745 | 66022553 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,736,300 | 0.997202 | 66022553 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,655,987 | 2.748965 | 66022553 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,250,162 | 46,723.708869 | 66022553 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| uniswap_v3 | USDC/cbBTC | 3000 | 2,091,890 | 0.000019 | 66022553 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/USDC | 131 | 2,029,966 | 1,586.029822 | 66022553 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2515 | 1,674,222 | 0.030598 | 66022553 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,460,176 | 0.851742 | 66022553 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,424,373 | 1,262,095.061626 | 66022553 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,223,914 | 11.383675 | 66022553 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,176,447 | 0.000000 | 66022553 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 448 | 1,173,383 | 0.000019 | 66022553 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | WETH/VVV | 10000 | 1,145,240 | 69.488888 | 66022553 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,055,822 | 0.043926 | 66022553 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,048,371 | 88.411584 | 66022553 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 1,043,006 | 0.005821 | 66022553 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 969,371 | 407.585478 | 66022553 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 964,568 | 0.000019 | 66022553 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v2 | WETH/USDC | 3000 | 950,171 | 1,588.185923 | 66022553 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 913,414 | 13,330.136460 | 66022553 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 898,035 | 4,363.475610 | 66022553 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 834,898 | 31,005,149.660821 | 66022553 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 752,886 | 0.000000 | 66022553 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 739,338 | 532,724.143263 | 66022553 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 715,669 | 22,263,340.493129 | 66022553 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 699,829 | 987.188777 | 66022553 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 689,914 | 90.025390 | 66022553 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 682,717 | 0.001665 | 66022553 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 649,558 | 0.011845 | 66022553 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 640,977 | 0.037128 | 66022553 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 629,491 | 1,589.448077 | 66022553 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 588,982 | 32.324773 | 66022553 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 568,776 | 1,586.563629 | 66022553 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| pancakeswap_v3 | ELSA/USDC | 100 | 544,222 | 0.080525 | 66022553 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 538,418 | 0.802738 | 66022553 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 510,098 | 4,645,020.184081 | 66022553 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 475,896 | 4,362.975422 | 66022553 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 461,780 | 536,127.389327 | 66022553 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | FLOCK/USDC | 3000 | 461,548 | 0.026093 | 66022553 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/USDC | 10000 | 452,386 | 1,578.664225 | 66022553 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| uniswap_v2 | WETH/NPC | 3000 | 438,076 | 169,289.190106 | 66022553 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| uniswap_v3 | TIG/USDC | 10000 | 428,938 | 0.234884 | 66022553 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | WETH/cbZEC | 10000 | 382,345 | 1.713251 | 66022553 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | WETH/MORPHO | 3166 | 381,847 | 987.163641 | 66022553 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 364,665 | 0.000007 | 66022553 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/UNI | 10000 | 352,528 | 367.711542 | 66022553 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/USDC | 100 | 347,072 | 1,585.885429 | 66022553 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,540 | 1.500333 | 66022553 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 326,060 | 0.044208 | 66022553 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 323,784 | 5,899.628374 | 66022553 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 319,243 | 2,610,984.591124 | 66022553 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 306,236 | 131.550005 | 66022553 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome_slipstream | WETH/VVV | 2727 | 288,145 | 69.696855 | 66022553 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 22212 ; routes examinées : 245753568 ; candidats optimisés : 249864 ; net attendu > 0 : 116 ; dernier cycle 1846.6 ms
- Rejets (moteur) : {'spread_below_threshold': 239924489, 'liquidity_below_min': 3313824, 'negative_expected_net': 249748, 'borrow_bound_too_small': 37453, 'cycle_budget_exhausted': 1774}
- Enregistrements de la session : 79600 ; net attendu > 0 : 116 ; simulés (eth_call de la vraie tx) : 8 (ok 6, échec 2) ; étiquettes ghost N+1 : 5/8 positives
- Décisions : {'REJECTED': 79600} ; motifs de rejet : {'below_safety_margin': 99, 'negative_expected_net': 79484, 'p_lower_below_threshold': 110, 'reliability_not_demonstrated': 6, 'simulation_failed': 2}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66009882 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.002887 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0448 €) | 0.000001 cbBTC | 3.22 | 0.075 (n=4) | REJECTED | reliability_not_demonstrated |
| 66009882 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 151.163518 USDC | 0.052305 USDC | 0.000000 USDC | 0.003633 USDC | 0.048672 USDC (0.0448 €) | 0.048672 USDC | 3.22 | 0.075 (n=4) | REJECTED | reliability_not_demonstrated |
| 66009602 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.002817 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0145 €) | — | 1.06 | 0.113 (n=382) | REJECTED | below_safety_margin(30<56), p_lower_below_threshold(0.11<0.75) |
| 66009603 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.002817 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0145 €) | — | 1.06 | 0.113 (n=382) | REJECTED | below_safety_margin(30<56), p_lower_below_threshold(0.11<0.75) |
| 66009602 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 165.848537 USDC | 0.019307 USDC | 0.000000 USDC | 0.003639 USDC | 0.015668 USDC (0.0144 €) | — | 0.94 | 0.113 (n=382) | REJECTED | below_safety_margin(15668<33169), p_lower_below_threshold(0.11<0.75) |
| 66009603 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 165.848537 USDC | 0.019307 USDC | 0.000000 USDC | 0.003651 USDC | 0.015656 USDC (0.0144 €) | — | 0.94 | 0.113 (n=382) | REJECTED | below_safety_margin(15656<33169), p_lower_below_threshold(0.11<0.75) |
| 66009682 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 177.006289 USDC | 0.016462 USDC | 0.000000 USDC | 0.005115 USDC | 0.011347 USDC (0.0104 €) | — | 0.64 | 0.160 (n=48) | REJECTED | below_safety_margin(11347<35401), p_lower_below_threshold(0.16<0.75) |
| 66009682 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 177.006289 USDC | 0.016462 USDC | 0.000000 USDC | 0.005115 USDC | 0.011347 USDC (0.0104 €) | — | 0.64 | 0.160 (n=48) | REJECTED | below_safety_margin(11347<35401), p_lower_below_threshold(0.16<0.75) |
| 66009682 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.125017 WETH | 0.000010 WETH | 0.000000 WETH | 0.000003 WETH | 0.000007 WETH (0.0104 €) | — | 0.57 | 0.160 (n=48) | REJECTED | below_safety_margin(7123053029155<25003370698205), p_lower_below_threshold(0.16<0.75) |
| 66009682 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.125017 WETH | 0.000010 WETH | 0.000000 WETH | 0.000003 WETH | 0.000007 WETH (0.0104 €) | — | 0.57 | 0.160 (n=48) | REJECTED | below_safety_margin(7123053029155<25003370698205), p_lower_below_threshold(0.16<0.75) |
| 66009682 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002790 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0101 €) | — | 0.75 | 0.160 (n=48) | REJECTED | below_safety_margin(21<55), p_lower_below_threshold(0.16<0.75) |
| 66009682 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002790 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0101 €) | — | 0.75 | 0.160 (n=48) | REJECTED | below_safety_margin(21<55), p_lower_below_threshold(0.16<0.75) |
| 66009882 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 129.986694 USDC | 0.015538 USDC | 0.000000 USDC | 0.004855 USDC | 0.010683 USDC (0.0098 €) | — | 0.82 | 0.283 (n=1694) | REJECTED | below_safety_margin(10683<25997), p_lower_below_threshold(0.28<0.75) |
| 66009882 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.081005 WETH | 0.000010 WETH | 0.000000 WETH | 0.000003 WETH | 0.000007 WETH (0.0098 €) | — | 0.82 | 0.283 (n=1694) | REJECTED | below_safety_margin(6672815764147<16201097322509), p_lower_below_threshold(0.28<0.75) |
| 66009882 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002227 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0096 €) | — | 0.90 | 0.283 (n=1694) | REJECTED | below_safety_margin(20<44), p_lower_below_threshold(0.28<0.75) |
| 66009682 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.002790 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0077 €) | — | 0.57 | 0.113 (n=382) | REJECTED | below_safety_margin(16<55), p_lower_below_threshold(0.11<0.75) |
| 66009682 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.002790 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0077 €) | — | 0.57 | 0.113 (n=382) | REJECTED | below_safety_margin(16<55), p_lower_below_threshold(0.11<0.75) |
| 66009682 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 170.250870 USDC | 0.011997 USDC | 0.000000 USDC | 0.003647 USDC | 0.008350 USDC (0.0077 €) | — | 0.49 | 0.113 (n=382) | REJECTED | below_safety_margin(8350<34050), p_lower_below_threshold(0.11<0.75) |
| 66009682 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 170.250870 USDC | 0.011997 USDC | 0.000000 USDC | 0.003647 USDC | 0.008350 USDC (0.0077 €) | — | 0.49 | 0.113 (n=382) | REJECTED | below_safety_margin(8350<34050), p_lower_below_threshold(0.11<0.75) |
| 66009682 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.002790 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0067 €) | — | 0.50 | 0.113 (n=382) | REJECTED | below_safety_margin(14<55), p_lower_below_threshold(0.11<0.75) |
| 66009682 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.002790 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0067 €) | — | 0.50 | 0.113 (n=382) | REJECTED | below_safety_margin(14<55), p_lower_below_threshold(0.11<0.75) |
| 66009682 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 123.996875 USDC | 0.010862 USDC | 0.000000 USDC | 0.003647 USDC | 0.007215 USDC (0.0066 €) | — | 0.58 | 0.113 (n=382) | REJECTED | below_safety_margin(7215<24799), p_lower_below_threshold(0.11<0.75) |
| 66009682 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 123.996875 USDC | 0.010862 USDC | 0.000000 USDC | 0.003647 USDC | 0.007215 USDC (0.0066 €) | — | 0.58 | 0.113 (n=382) | REJECTED | below_safety_margin(7215<24799), p_lower_below_threshold(0.11<0.75) |
| 66021193 | WETH→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→AERO→[pancakeswap_v3]→WETH | 0.021176 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0063 €) | 0.000004 WETH | 2.05 | 0.283 (n=1694) | REJECTED | p_lower_below_threshold(0.28<0.75) |
| 66021193 | cbBTC→[aerodrome_slipstream]→AERO→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.000540 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0062 €) | — | 2.41 | 0.283 (n=1694) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.28<0.75) |

## Fiabilité et décision
- Observations ghost : 8828 ; taux observé 0.235 ; borne inférieure crédible (0.9) 0.229 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 22.9% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
