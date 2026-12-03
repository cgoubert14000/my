# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-03T20:14:54+00:00 ; durée 81.99 min ; blocs 65667969 → 65692559 (6767 vus)

## Connexion
- Requêtes RPC : 55855 ; erreurs : 233 ; latence p50/p95 : 285.7/1,155.4 ms
- Rafraîchissements d'état : 6767 ; âge des données au dernier bloc : 7.35 s ; changements de frais LP observés (pools à frais dynamiques) : 4943
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 0 ; cycles déclenchés par événement : 0 ; avance médiane sur le rafraîchissement multicall : — ms
- Gaz : base fee 0.011255 gwei ; prix ETH (pool le plus profond) : 1,612.96 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 396 pools, 238 jetons, 11394 routes
- Par DEX : uniswap_v3 116, aerodrome 161, aerodrome_slipstream 82, pancakeswap_v3 26, uniswap_v2 9, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 137 (rejetés 2) → 542 jetons ; pools candidats 3556 (énumérés 242, par paires 0), mesurés 398, sous le plancher de 10000.0 $ : 2 → gardés 396 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1579.171487, 'cbBTC': 51982.251141, 'AERO': 0.366397}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 99,829,165 | 1,613.372774 | 65692577 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 24,873,485 | 0.030421 | 65692577 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,814,824 | 0.030463 | 65692577 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,461,021 | 71.909942 | 65692577 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 5,571,790 | 1,617.558603 | 65692577 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,867,050 | 0.000019 | 65692577 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,844,971 | 0.030409 | 65692577 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,926,968 | 1,617.063078 | 65692577 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,919,196 | 2.725890 | 65692577 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,793,874 | 0.997307 | 65692577 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| uniswap_v3 | USDC/cbBTC | 3000 | 2,593,124 | 0.000019 | 65692577 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/KTA | 3000 | 2,204,884 | 50,078.129045 | 65692577 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 1440 | 2,063,004 | 1,616.102472 | 65692577 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2570 | 1,675,124 | 0.030469 | 65692577 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,461,422 | 0.850203 | 65692577 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,436,934 | 1,276,684.794184 | 65692577 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,183,495 | 0.000000 | 65692577 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,171,019 | 0.000019 | 65692577 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,169,927 | 12.644667 | 65692577 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,092,470 | 71.860304 | 65692577 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | CLANKER/WETH | 10000 | 1,056,589 | 0.005811 | 65692577 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome | USDC/SEND | 3000 | 1,049,306 | 88.254144 | 65692577 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/VVV | 3000 | 1,029,984 | 0.044594 | 65692577 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 985,992 | 0.000019 | 65692577 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 968,941 | 440.030572 | 65692577 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v2 | WETH/USDC | 3000 | 956,692 | 1,612.324581 | 65692577 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | WETH/AERO | 3000 | 904,583 | 4,381.115395 | 65692577 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 902,842 | 14,492.602546 | 65692577 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 844,240 | 31,280,851.871035 | 65692577 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 762,199 | 0.000000 | 65692577 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 760,500 | 512,222.050871 | 65692577 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 734,496 | 21,825,718.064545 | 65692577 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 721,255 | 82.371537 | 65692577 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/MORPHO | 3000 | 704,744 | 1,003.520802 | 65692577 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 701,128 | 0.001683 | 65692577 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 641,868 | 0.011733 | 65692577 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | WETH/USDC | 3000 | 634,072 | 1,612.327488 | 65692577 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| pancakeswap_v3 | QUID/USDC | 100 | 626,971 | 0.035801 | 65692577 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | WETH/USDC | 500 | 584,503 | 1,616.247671 | 65692577 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | USDC/SAPIEN | 4780 | 580,108 | 32.933671 | 65692577 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | ELSA/USDC | 100 | 576,146 | 0.088472 | 65692577 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 547,676 | 0.798256 | 65692577 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 523,443 | 4,537,726.407389 | 65692577 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 481,237 | 4,350.084684 | 65692577 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4145 | 477,971 | 514,938.312004 | 65692577 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | FLOCK/USDC | 3000 | 464,996 | 0.026393 | 65692577 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/USDC | 10000 | 456,236 | 1,601.002299 | 65692577 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| uniswap_v2 | WETH/NPC | 3000 | 444,713 | 168,948.629511 | 65692577 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| uniswap_v3 | TIG/USDC | 10000 | 422,702 | 0.228837 | 65692577 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | WETH/cbZEC | 10000 | 406,850 | 1.731294 | 65692577 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | WETH/MORPHO | 3271 | 382,426 | 1,003.533399 | 65692577 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 369,132 | 0.000007 | 65692577 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/UNI | 10000 | 362,750 | 358.831147 | 65692577 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/USDC | 100 | 349,071 | 1,616.954790 | 65692577 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/MAI (stable) | 3000 | 339,695 | 1.455537 | 65692577 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 324,415 | 0.043763 | 65692577 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 322,270 | 6,127.358208 | 65692577 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 321,182 | 2,652,076.219294 | 65692577 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 316,050 | 125.638744 | 65692577 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| uniswap_v3 | USDC/USDT | 100 | 302,528 | 1.002210 | 65692577 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |

## Recherche d'opportunités
- Cycles : 6766 ; routes examinées : 77091804 ; candidats optimisés : 33588 ; net attendu > 0 : 617 ; dernier cycle 1032.7 ms
- Rejets (moteur) : {'spread_below_threshold': 75236461, 'liquidity_below_min': 1120761, 'negative_expected_net': 32971, 'borrow_bound_too_small': 7350, 'cycle_budget_exhausted': 1285}
- Enregistrements de la session : 4784 ; net attendu > 0 : 434 ; simulés (eth_call de la vraie tx) : 6 (ok 6, échec 0) ; étiquettes ghost N+1 : 1/6 positives
- Décisions : {'REJECTED': 4784} ; motifs de rejet : {'below_safety_margin': 35, 'negative_expected_net': 4350, 'p_lower_below_threshold': 432, 'reliability_not_demonstrated': 2}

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
- Observations ghost : 8795 ; taux observé 0.233 ; borne inférieure crédible (0.9) 0.227 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 22.7% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
