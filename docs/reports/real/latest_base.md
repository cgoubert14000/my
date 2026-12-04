# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-04T18:05:35+00:00 ; durée 12.19 min ; blocs 66082095 → 66085761 (694 vus)

## Connexion
- Requêtes RPC : 7069 ; erreurs : 13 ; latence p50/p95 : 574.9/1,307.7 ms
- Rafraîchissements d'état : 694 ; âge des données au dernier bloc : 8.19 s ; changements de frais LP observés (pools à frais dynamiques) : 909
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 1540 ; cycles déclenchés par événement : 320 ; avance médiane sur le rafraîchissement multicall : 398 ms
- Gaz : base fee 0.012283 gwei ; prix ETH (pool le plus profond) : 1,538.22 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 389 pools, 235 jetons, 11206 routes
- Par DEX : uniswap_v3 114, aerodrome 160, aerodrome_slipstream 79, pancakeswap_v3 25, uniswap_v2 9, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 137 (rejetés 2) → 542 jetons ; pools candidats 3549 (énumérés 238, par paires 0), mesurés 391, sous le plancher de 10000.0 $ : 2 → gardés 389 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1550.225142, 'cbBTC': 50327.750798, 'AERO': 0.350954}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 97,739,775 | 1,538.220025 | 66085760 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 23,552,482 | 0.031041 | 66085760 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,494,985 | 0.031035 | 66085760 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,244,317 | 70.018354 | 66085760 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 5,371,025 | 1,539.652737 | 66085760 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,659,642 | 0.000020 | 66085760 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,507,148 | 0.031052 | 66085760 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,829,735 | 1,538.981753 | 66085761 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,611,632 | 0.997227 | 66085760 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,596,298 | 2.876537 | 66085760 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,181,737 | 46,507.916405 | 66085760 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| uniswap_v3 | USDC/cbBTC | 3000 | 2,031,964 | 0.000020 | 66085760 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/USDC | 231 | 1,969,679 | 1,539.435852 | 66085760 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2660 | 1,607,620 | 0.031032 | 66085760 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,460,189 | 0.851581 | 66085760 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,387,727 | 1,244,222.415396 | 66085760 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,197,129 | 11.983652 | 66085760 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,126,434 | 0.000000 | 66085760 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,124,510 | 0.000020 | 66085760 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | WETH/VVV | 10000 | 1,102,476 | 70.161165 | 66085760 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,047,176 | 88.613429 | 66085760 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/VVV | 3000 | 1,024,229 | 0.045485 | 66085760 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | CLANKER/WETH | 10000 | 989,197 | 0.005747 | 66085760 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 938,494 | 406.459730 | 66085760 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v2 | WETH/USDC | 3000 | 934,601 | 1,538.030798 | 66085760 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 922,192 | 0.000020 | 66085760 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 877,254 | 13,109.571759 | 66085760 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 860,133 | 4,422.465917 | 66085760 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 807,641 | 31,005,989.918760 | 66085760 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 715,906 | 0.000000 | 66085760 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 710,132 | 543,195.396355 | 66085760 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 688,279 | 22,482,384.072953 | 66085760 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 678,728 | 980.180144 | 66085760 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 678,264 | 93.144448 | 66085760 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 654,483 | 0.001680 | 66085760 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 633,481 | 0.036408 | 66085760 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 633,046 | 0.011410 | 66085760 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | WETH/USDC | 3000 | 619,129 | 1,538.262028 | 66085760 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/SAPIEN | 4585 | 564,906 | 34.090751 | 66085760 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 551,891 | 1,539.348187 | 66085760 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| pancakeswap_v3 | ELSA/USDC | 100 | 546,132 | 0.080944 | 66085760 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 520,713 | 0.803127 | 66085760 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 499,881 | 4,526,345.401086 | 66085760 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 457,569 | 4,389.654313 | 66085760 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 442,388 | 0.024548 | 66085760 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/USDC | 10000 | 442,382 | 1,544.344490 | 66085760 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| aerodrome_slipstream | WETH/BRETT | 4211 | 442,201 | 545,915.856471 | 66085760 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | TIG/USDC | 10000 | 429,750 | 0.235767 | 66085760 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/NPC | 3000 | 418,791 | 173,359.407966 | 66085760 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| uniswap_v3 | WETH/cbZEC | 10000 | 386,610 | 1.716470 | 66085760 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | WETH/MORPHO | 3181 | 368,475 | 980.397504 | 66085760 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 348,417 | 0.000007 | 66085760 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | USDC/MAI (stable) | 3000 | 343,326 | 1.399436 | 66085760 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/USDC | 100 | 337,623 | 1,539.527484 | 66085760 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| uniswap_v3 | WETH/UNI | 10000 | 334,382 | 376.399160 | 66085760 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | AWE/USDC | 3000 | 319,217 | 0.042372 | 66085760 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 311,598 | 5,960.913689 | 66085760 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/REPPO | 3000 | 305,554 | 131.959307 | 66085760 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| uniswap_v3 | WETH/DEGEN | 3000 | 304,251 | 2,688,230.658342 | 66085760 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2805 | 278,305 | 70.007004 | 66085760 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 1013 ; routes examinées : 11351678 ; candidats optimisés : 14813 ; net attendu > 0 : 55 ; dernier cycle 327.9 ms
- Rejets (moteur) : {'spread_below_threshold': 11022305, 'liquidity_below_min': 143249, 'negative_expected_net': 14758, 'borrow_bound_too_small': 1572, 'cycle_budget_exhausted': 809}
- Enregistrements de la session : 1839 ; net attendu > 0 : 19 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 1839} ; motifs de rejet : {'below_safety_margin': 19, 'negative_expected_net': 1820, 'p_lower_below_threshold': 17, 'reliability_not_demonstrated': 2, 'stale_data': 6}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66085642 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 122.125319 USDC | 0.012714 USDC | 0.000000 USDC | 0.007763 USDC | 0.004951 USDC (0.0046 €) | — | 0.41 | 0.228 (n=20) | REJECTED | below_safety_margin(4951<24425), stale_data(4808ms>4000.0), reliability_not_demonstrated |
| 66085642 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.079455 WETH | 0.000008 WETH | 0.000000 WETH | 0.000005 WETH | 0.000003 WETH (0.0045 €) | — | 0.40 | 0.228 (n=20) | REJECTED | below_safety_margin(3198674080782<15891015701854), stale_data(4804ms>4000.0), reliability_not_demonstrated |
| 66085642 | USDC→[aerodrome_slipstream]→EURC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 20.075626 USDC | 0.012555 USDC | 0.000000 USDC | 0.010382 USDC | 0.002173 USDC (0.0020 €) | — | 1.08 | 0.283 (n=1706) | REJECTED | below_safety_margin(2173<4015), p_lower_below_threshold(0.28<0.75) |
| 66085642 | USDC→[aerodrome_slipstream]→EURC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 20.075626 USDC | 0.012555 USDC | 0.000000 USDC | 0.010382 USDC | 0.002173 USDC (0.0020 €) | — | 1.08 | 0.283 (n=1706) | REJECTED | below_safety_margin(2173<4015), stale_data(4471ms>4000.0), p_lower_below_threshold(0.28<0.75) |
| 66085642 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→EURC→[pancakeswap_v3]→WETH | 0.012925 WETH | 0.000008 WETH | 0.000000 WETH | 0.000007 WETH | 0.000001 WETH (0.0020 €) | — | 1.08 | 0.283 (n=1706) | REJECTED | below_safety_margin(1390062914990<2585091949628), p_lower_below_threshold(0.28<0.75) |
| 66085642 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→EURC→[pancakeswap_v3]→WETH | 0.012925 WETH | 0.000008 WETH | 0.000000 WETH | 0.000007 WETH | 0.000001 WETH (0.0020 €) | — | 1.08 | 0.283 (n=1706) | REJECTED | below_safety_margin(1390062914990<2585091949628), stale_data(4467ms>4000.0), p_lower_below_threshold(0.28<0.75) |
| 66085642 | USDC→[aerodrome_slipstream]→EURC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 18.888794 USDC | 0.011579 USDC | 0.000000 USDC | 0.010382 USDC | 0.001197 USDC (0.0011 €) | — | 0.63 | 0.283 (n=1706) | REJECTED | below_safety_margin(1197<3777), p_lower_below_threshold(0.28<0.75) |
| 66085642 | USDC→[aerodrome_slipstream]→EURC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 18.888794 USDC | 0.011579 USDC | 0.000000 USDC | 0.010382 USDC | 0.001197 USDC (0.0011 €) | — | 0.63 | 0.283 (n=1706) | REJECTED | below_safety_margin(1197<3777), stale_data(4478ms>4000.0), p_lower_below_threshold(0.28<0.75) |
| 66085642 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→EURC→[pancakeswap_v3]→WETH | 0.012336 WETH | 0.000008 WETH | 0.000000 WETH | 0.000007 WETH | 0.000001 WETH (0.0011 €) | — | 0.62 | 0.283 (n=1706) | REJECTED | below_safety_margin(759108645787<2467222114791), p_lower_below_threshold(0.28<0.75) |
| 66085642 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→EURC→[pancakeswap_v3]→WETH | 0.012336 WETH | 0.000008 WETH | 0.000000 WETH | 0.000007 WETH | 0.000001 WETH (0.0011 €) | — | 0.62 | 0.283 (n=1706) | REJECTED | below_safety_margin(759108645787<2467222114791), stale_data(4474ms>4000.0), p_lower_below_threshold(0.28<0.75) |
| 66085730 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.021744 WETH | 0.000007 WETH | 0.000000 WETH | 0.000007 WETH | 0.000001 WETH (0.0007 €) | — | 0.24 | 0.145 (n=53) | REJECTED | below_safety_margin(529941458893<4348795050289), p_lower_below_threshold(0.14<0.75) |
| 66085730 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.021744 WETH | 0.000007 WETH | 0.000000 WETH | 0.000007 WETH | 0.000001 WETH (0.0007 €) | — | 0.24 | 0.145 (n=53) | REJECTED | below_safety_margin(529941458893<4348795050289), p_lower_below_threshold(0.14<0.75) |
| 66085731 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.021744 WETH | 0.000007 WETH | 0.000000 WETH | 0.000007 WETH | 0.000001 WETH (0.0007 €) | — | 0.24 | 0.145 (n=53) | REJECTED | below_safety_margin(529630304015<4348795050289), p_lower_below_threshold(0.14<0.75) |
| 66085730 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 32.316453 USDC | 0.011166 USDC | 0.000000 USDC | 0.010540 USDC | 0.000626 USDC (0.0006 €) | — | 0.19 | 0.145 (n=53) | REJECTED | below_safety_margin(626<6463), p_lower_below_threshold(0.14<0.75) |
| 66085730 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 32.316453 USDC | 0.011166 USDC | 0.000000 USDC | 0.010540 USDC | 0.000626 USDC (0.0006 €) | — | 0.19 | 0.145 (n=53) | REJECTED | below_safety_margin(626<6463), p_lower_below_threshold(0.14<0.75) |
| 66085731 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 32.316453 USDC | 0.011166 USDC | 0.000000 USDC | 0.010540 USDC | 0.000626 USDC (0.0006 €) | — | 0.19 | 0.145 (n=53) | REJECTED | below_safety_margin(626<6463), p_lower_below_threshold(0.14<0.75) |
| 66085730 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.000649 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0005 €) | — | 0.15 | 0.145 (n=53) | REJECTED | below_safety_margin(1<12), p_lower_below_threshold(0.14<0.75) |
| 66085730 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.000649 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0005 €) | — | 0.15 | 0.145 (n=53) | REJECTED | below_safety_margin(1<12), p_lower_below_threshold(0.14<0.75) |
| 66085731 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.000649 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0005 €) | — | 0.15 | 0.145 (n=53) | REJECTED | below_safety_margin(1<12), p_lower_below_threshold(0.14<0.75) |

## Fiabilité et décision
- Observations ghost : 8866 ; taux observé 0.236 ; borne inférieure crédible (0.9) 0.231 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.1% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
