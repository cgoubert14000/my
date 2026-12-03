# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-03T20:45:11+00:00 ; durée 112.28 min ; blocs 65667969 → 65701657 (9113 vus)

## Connexion
- Requêtes RPC : 76166 ; erreurs : 293 ; latence p50/p95 : 281.9/1,093.8 ms
- Rafraîchissements d'état : 9113 ; âge des données au dernier bloc : 4.51 s ; changements de frais LP observés (pools à frais dynamiques) : 7239
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 0 ; cycles déclenchés par événement : 0 ; avance médiane sur le rafraîchissement multicall : — ms
- Gaz : base fee 0.005203 gwei ; prix ETH (pool le plus profond) : 1,600.91 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 396 pools, 238 jetons, 11394 routes
- Par DEX : uniswap_v3 116, aerodrome 161, aerodrome_slipstream 82, pancakeswap_v3 26, uniswap_v2 9, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 137 (rejetés 2) → 542 jetons ; pools candidats 3556 (énumérés 242, par paires 0), mesurés 398, sous le plancher de 10000.0 $ : 2 → gardés 396 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1579.171487, 'cbBTC': 51982.251141, 'AERO': 0.366397}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 100,653,150 | 1,600.911896 | 65701658 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 24,434,747 | 0.030840 | 65701658 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,705,770 | 0.030792 | 65701658 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,425,145 | 71.633075 | 65701658 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 5,507,671 | 1,600.924973 | 65701658 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,376,481 | 0.000019 | 65701658 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,780,239 | 0.030844 | 65701658 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,910,750 | 2.742632 | 65701658 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,907,862 | 1,600.986982 | 65701658 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,735,318 | 0.997315 | 65701658 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| uniswap_v3 | USDC/cbBTC | 3000 | 2,552,402 | 0.000019 | 65701658 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/KTA | 3000 | 2,186,508 | 50,156.517625 | 65701658 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 154 | 2,050,907 | 1,601.209147 | 65701658 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2665 | 1,650,019 | 0.030800 | 65701658 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,461,458 | 0.850164 | 65701658 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,425,251 | 1,277,678.226270 | 65701658 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,174,655 | 0.000000 | 65701658 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,171,073 | 12.622882 | 65701658 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,149,122 | 0.000019 | 65701658 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | WETH/VVV | 10000 | 1,119,368 | 71.836705 | 65701658 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | CLANKER/WETH | 10000 | 1,049,463 | 0.005816 | 65701658 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome | USDC/SEND | 3000 | 1,049,306 | 88.254144 | 65701658 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/VVV | 3000 | 1,027,856 | 0.044689 | 65701658 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 962,357 | 0.000019 | 65701658 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 961,449 | 440.599052 | 65701658 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v2 | WETH/USDC | 3000 | 953,167 | 1,601.227889 | 65701658 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | WETH/AERO | 3000 | 899,071 | 4,373.022999 | 65701658 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 888,440 | 14,300.458373 | 65701658 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 841,926 | 30,815,204.254985 | 65701658 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | WETH/BRETT | 10000 | 754,349 | 513,109.777164 | 65701658 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 754,239 | 0.000000 | 65701658 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 724,584 | 22,046,293.757814 | 65701658 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 719,910 | 82.679514 | 65701658 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/MORPHO | 3000 | 698,885 | 1,005.954266 | 65701658 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 690,671 | 0.001705 | 65701658 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 638,413 | 0.011613 | 65701658 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | WETH/USDC | 3000 | 631,699 | 1,601.293789 | 65701658 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| pancakeswap_v3 | QUID/USDC | 100 | 628,007 | 0.035897 | 65701658 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | WETH/USDC | 500 | 580,793 | 1,600.997859 | 65701658 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 579,337 | 32.989245 | 65701658 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | ELSA/USDC | 100 | 573,624 | 0.087746 | 65701658 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 543,586 | 0.798256 | 65701658 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 519,525 | 4,537,894.571162 | 65701658 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 478,060 | 4,354.106214 | 65701658 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 473,975 | 516,377.308906 | 65701658 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | FLOCK/USDC | 3000 | 463,010 | 0.026230 | 65701658 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/USDC | 10000 | 454,118 | 1,604.164211 | 65701658 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| uniswap_v2 | WETH/NPC | 3000 | 442,157 | 168,365.670958 | 65701658 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| uniswap_v3 | TIG/USDC | 10000 | 424,975 | 0.231295 | 65701658 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | WETH/cbZEC | 10000 | 388,249 | 1.755435 | 65701658 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | WETH/MORPHO | 3178 | 379,177 | 1,005.788377 | 65701658 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 364,739 | 0.000007 | 65701658 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/UNI | 10000 | 358,494 | 361.200508 | 65701658 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/USDC | 100 | 341,136 | 1,600.907851 | 65701658 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/MAI (stable) | 3000 | 339,695 | 1.455537 | 65701658 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 323,531 | 0.043525 | 65701658 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 319,506 | 6,141.037187 | 65701658 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 319,374 | 2,642,892.754545 | 65701658 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 316,088 | 125.626534 | 65701658 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| uniswap_v3 | USDC/USDT | 100 | 302,723 | 1.002398 | 65701658 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |

## Recherche d'opportunités
- Cycles : 9111 ; routes examinées : 103810734 ; candidats optimisés : 70599 ; net attendu > 0 : 1040 ; dernier cycle 276.8 ms
- Rejets (moteur) : {'spread_below_threshold': 101192875, 'liquidity_below_min': 1526684, 'negative_expected_net': 69559, 'borrow_bound_too_small': 13657, 'cycle_budget_exhausted': 1378}
- Enregistrements de la session : 22469 ; net attendu > 0 : 737 ; simulés (eth_call de la vraie tx) : 12 (ok 12, échec 0) ; étiquettes ghost N+1 : 6/12 positives
- Décisions : {'REJECTED': 22469} ; motifs de rejet : {'below_safety_margin': 317, 'negative_expected_net': 21732, 'p_lower_below_threshold': 729, 'reliability_not_demonstrated': 8}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 65691379 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 4,732.626627 USDC | 4.347590 USDC | 0.000000 USDC | 0.007207 USDC | 4.340383 USDC (3.9932 €) | — | 9.17 | 0.012 (n=123) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 65691379 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 2.967574 WETH | 0.002725 WETH | 0.000000 WETH | 0.000005 WETH | 0.002720 WETH (3.9877 €) | 0.002720 WETH | 9.17 | 0.012 (n=123) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 65691379 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 1,655.610775 USDC | 1.620071 USDC | 0.000000 USDC | 0.005462 USDC | 1.614609 USDC (1.4854 €) | — | 9.75 | 0.039 (n=37) | REJECTED | p_lower_below_threshold(0.04<0.75) |
| 65691379 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 1.037875 WETH | 0.001015 WETH | 0.000000 WETH | 0.000003 WETH | 0.001012 WETH (1.4829 €) | 0.001012 WETH | 9.75 | 0.039 (n=37) | REJECTED | p_lower_below_threshold(0.04<0.75) |
| 65691379 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 773.802708 USDC | 1.243580 USDC | 0.000000 USDC | 0.006109 USDC | 1.237471 USDC (1.1385 €) | — | 15.99 | 0.152 (n=248) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 65691379 | cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.014546 cbBTC | 0.000024 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000024 cbBTC (1.1368 €) | — | 16.22 | 0.152 (n=248) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 65691379 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.485012 WETH | 0.000779 WETH | 0.000000 WETH | 0.000004 WETH | 0.000775 WETH (1.1364 €) | 0.000775 WETH | 15.98 | 0.152 (n=248) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 65691379 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 641.620887 USDC | 0.966846 USDC | 0.000000 USDC | 0.006400 USDC | 0.960446 USDC (0.8836 €) | — | 14.97 | 0.117 (n=167) | REJECTED | p_lower_below_threshold(0.12<0.75) |
| 65691379 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.402454 WETH | 0.000606 WETH | 0.000000 WETH | 0.000004 WETH | 0.000602 WETH (0.8820 €) | — | 14.95 | 0.117 (n=167) | REJECTED | p_lower_below_threshold(0.12<0.75) |
| 65691379 | USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 636.768444 USDC | 0.943489 USDC | 0.000000 USDC | 0.006109 USDC | 0.937380 USDC (0.8624 €) | — | 14.72 | 0.117 (n=167) | REJECTED | p_lower_below_threshold(0.12<0.75) |
| 65691379 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH | 0.399207 WETH | 0.000591 WETH | 0.000000 WETH | 0.000004 WETH | 0.000587 WETH (0.8608 €) | — | 14.71 | 0.117 (n=167) | REJECTED | p_lower_below_threshold(0.12<0.75) |
| 65691379 | USDC→[pancakeswap_v3]→cbBTC→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 650.128726 USDC | 0.860842 USDC | 0.000000 USDC | 0.006109 USDC | 0.854733 USDC (0.7864 €) | — | 13.15 | 0.152 (n=248) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 65691379 | cbBTC→[uniswap_v3]→WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.011968 cbBTC | 0.000016 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000016 cbBTC (0.7855 €) | — | 13.62 | 0.152 (n=248) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 65691379 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[uniswap_v3]→WETH | 0.400133 WETH | 0.000539 WETH | 0.000000 WETH | 0.000004 WETH | 0.000536 WETH (0.7852 €) | — | 13.39 | 0.152 (n=248) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 65691379 | USDC→[pancakeswap_v3]→USDT→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 596.591248 USDC | 0.858027 USDC | 0.000000 USDC | 0.006400 USDC | 0.851627 USDC (0.7835 €) | — | 14.27 | 0.152 (n=248) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 65691379 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→USDT→[uniswap_v3]→WETH | 0.373608 WETH | 0.000538 WETH | 0.000000 WETH | 0.000004 WETH | 0.000534 WETH (0.7821 €) | — | 14.28 | 0.152 (n=248) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 65691379 | USDC→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 521.518365 USDC | 0.570387 USDC | 0.000000 USDC | 0.004589 USDC | 0.565798 USDC (0.5205 €) | — | 10.85 | 0.012 (n=123) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 65691379 | cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.009899 cbBTC | 0.000011 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000011 cbBTC (0.5204 €) | — | 10.91 | 0.012 (n=123) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 65691379 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 471.065383 USDC | 0.516898 USDC | 0.000000 USDC | 0.006109 USDC | 0.510789 USDC (0.4699 €) | — | 10.84 | 0.152 (n=248) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 65691379 | cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.009109 cbBTC | 0.000010 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000010 cbBTC (0.4698 €) | — | 10.70 | 0.152 (n=248) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 65691379 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.300306 WETH | 0.000324 WETH | 0.000000 WETH | 0.000004 WETH | 0.000320 WETH (0.4691 €) | — | 10.66 | 0.152 (n=248) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 65691379 | cbBTC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.005359 cbBTC | 0.000008 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000008 cbBTC (0.3923 €) | — | 15.19 | 0.152 (n=248) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 65691379 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 281.884802 USDC | 0.432211 USDC | 0.000000 USDC | 0.006109 USDC | 0.426102 USDC (0.3920 €) | — | 15.12 | 0.152 (n=248) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 65691379 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.176662 WETH | 0.000271 WETH | 0.000000 WETH | 0.000004 WETH | 0.000267 WETH (0.3913 €) | — | 15.11 | 0.152 (n=248) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 65691379 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 397.549878 USDC | 0.409958 USDC | 0.000000 USDC | 0.004589 USDC | 0.405369 USDC (0.3729 €) | — | 10.20 | 0.003 (n=2) | REJECTED | reliability_not_demonstrated |

## Fiabilité et décision
- Observations ghost : 8801 ; taux observé 0.233 ; borne inférieure crédible (0.9) 0.227 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 22.7% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
