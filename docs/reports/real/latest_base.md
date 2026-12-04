# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-04T14:31:43+00:00 ; durée 143.66 min ; blocs 65978517 → 66021619 (13361 vus)

## Connexion
- Requêtes RPC : 109276 ; erreurs : 90 ; latence p50/p95 : 175.7/1,003.5 ms
- Rafraîchissements d'état : 13361 ; âge des données au dernier bloc : 3.8 s ; changements de frais LP observés (pools à frais dynamiques) : 8358
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 36982 ; cycles déclenchés par événement : 8422 ; avance médiane sur le rafraîchissement multicall : 294 ms
- Gaz : base fee 0.005648 gwei ; prix ETH (pool le plus profond) : 1,582.10 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 392 pools, 237 jetons, 11064 routes
- Par DEX : uniswap_v3 114, aerodrome 161, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 9, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 138 (rejetés 2) → 543 jetons ; pools candidats 3557 (énumérés 240, par paires 0), mesurés 394, sous le plancher de 10000.0 $ : 2 → gardés 392 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1564.700023, 'cbBTC': 51064.075234, 'AERO': 0.354851}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 99,833,044 | 1,582.100061 | 66021619 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 24,332,033 | 0.030629 | 66021619 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,735,746 | 0.030586 | 66021619 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,433,481 | 69.778338 | 66021619 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 5,419,045 | 1,584.968892 | 66021619 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,478,575 | 0.000019 | 66021619 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,674,799 | 0.030628 | 66021619 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,906,195 | 1,585.448443 | 66021619 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,722,363 | 0.997202 | 66021619 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,651,067 | 2.759178 | 66021619 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,238,787 | 46,723.708869 | 66021619 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| uniswap_v3 | USDC/cbBTC | 3000 | 2,087,012 | 0.000019 | 66021619 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/USDC | 107 | 2,020,667 | 1,585.603322 | 66021619 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2560 | 1,665,724 | 0.030598 | 66021619 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,460,550 | 0.851742 | 66021619 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,417,172 | 1,262,095.061626 | 66021619 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,222,206 | 11.420265 | 66021619 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,170,499 | 0.000000 | 66021619 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 1,167,998 | 0.000019 | 66021619 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | WETH/VVV | 10000 | 1,138,869 | 69.488888 | 66021619 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,051,521 | 0.044091 | 66021619 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,048,371 | 88.411584 | 66021619 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 1,037,733 | 0.005821 | 66021619 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 964,003 | 408.766620 | 66021619 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 959,852 | 0.000019 | 66021619 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v2 | WETH/USDC | 3000 | 947,762 | 1,584.495966 | 66021619 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 907,827 | 13,377.578620 | 66021619 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 894,431 | 4,363.475610 | 66021619 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 830,725 | 31,000,152.151130 | 66021619 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 749,080 | 0.000000 | 66021619 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 735,600 | 532,724.143263 | 66021619 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 712,051 | 22,263,340.493129 | 66021619 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 696,291 | 987.188777 | 66021619 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 691,906 | 89.507585 | 66021619 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 678,722 | 0.001663 | 66021619 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 649,178 | 0.011827 | 66021619 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 640,977 | 0.037128 | 66021619 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 627,898 | 1,583.553483 | 66021619 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 588,982 | 32.324773 | 66021619 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 566,331 | 1,585.007500 | 66021619 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| pancakeswap_v3 | ELSA/USDC | 100 | 543,001 | 0.080266 | 66021619 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 535,696 | 0.802738 | 66021619 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 507,463 | 4,646,043.060325 | 66021619 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 473,812 | 4,362.975422 | 66021619 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 460,592 | 0.026015 | 66021619 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 459,445 | 536,127.389327 | 66021619 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/USDC | 10000 | 450,864 | 1,578.390326 | 66021619 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| uniswap_v2 | WETH/NPC | 3000 | 436,322 | 168,931.994329 | 66021619 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| uniswap_v3 | TIG/USDC | 10000 | 428,938 | 0.234884 | 66021619 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | WETH/cbZEC | 10000 | 380,412 | 1.713251 | 66021619 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | WETH/MORPHO | 3166 | 379,916 | 987.163641 | 66021619 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 363,097 | 0.000007 | 66021619 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/UNI | 10000 | 350,746 | 367.711542 | 66021619 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/USDC | 100 | 345,634 | 1,585.179402 | 66021619 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,540 | 1.500333 | 66021619 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 325,822 | 0.044143 | 66021619 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 322,147 | 5,899.628374 | 66021619 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 317,881 | 2,606,921.950513 | 66021619 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 306,236 | 131.550005 | 66021619 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome_slipstream | WETH/VVV | 2727 | 286,551 | 69.812825 | 66021619 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 21782 ; routes examinées : 240996048 ; candidats optimisés : 245795 ; net attendu > 0 : 116 ; dernier cycle 192.2 ms
- Rejets (moteur) : {'spread_below_threshold': 235279535, 'liquidity_below_min': 3266617, 'negative_expected_net': 245679, 'borrow_bound_too_small': 37023, 'cycle_budget_exhausted': 1638}
- Enregistrements de la session : 79589 ; net attendu > 0 : 116 ; simulés (eth_call de la vraie tx) : 8 (ok 6, échec 2) ; étiquettes ghost N+1 : 5/8 positives
- Décisions : {'REJECTED': 79589} ; motifs de rejet : {'below_safety_margin': 99, 'negative_expected_net': 79473, 'p_lower_below_threshold': 110, 'reliability_not_demonstrated': 6, 'simulation_failed': 2}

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
