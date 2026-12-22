# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-22T15:49:32+00:00 ; durée 320.45 min ; blocs 73724819 → 73820931 (11610 vus)

## Connexion
- Requêtes RPC : 153264 ; erreurs : 130 ; latence p50/p95 : 385.5/1,606.1 ms
- Rafraîchissements d'état : 11610 ; âge des données au dernier bloc : 10.76 s ; changements de frais LP observés (pools à frais dynamiques) : 9072
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 63358 ; cycles déclenchés par événement : 18369 ; avance médiane sur le rafraîchissement multicall : 371 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,473.92 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 378 pools, 220 jetons, 11680 routes
- Par DEX : uniswap_v3 117, aerodrome 146, aerodrome_slipstream 81, pancakeswap_v3 25, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3477 (énumérés 225, par paires 0), mesurés 381, sous le plancher de 10000.0 $ : 3 → gardés 378 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1466.192701, 'cbBTC': 45389.675531, 'AERO': 0.378787}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 67,716,807 | 1,473.924467 | 73820962 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,263,395 | 0.032418 | 73820962 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,981,440 | 50.346657 | 73820962 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,275,880 | 0.032381 | 73820962 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,663,644 | 0.000022 | 73820962 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,578,858 | 1,476.399383 | 73820962 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,606,719 | 0.032429 | 73820962 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,603,754 | 1,476.569243 | 73820962 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,400,141 | 2.610643 | 73820962 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,388,910 | 1.000003 | 73820962 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,175,822 | 42,928.632440 | 73820962 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 169 | 1,760,690 | 1,476.608402 | 73820962 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,685,930 | 0.000022 | 73820962 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,355,678 | 0.866584 | 73820962 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,306,345 | 1,289,145.381810 | 73820962 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,265,257 | 50.438861 | 73820962 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2510 | 1,253,733 | 0.032363 | 73820962 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,240,206 | 0.034354 | 73820962 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,062,978 | 85.998502 | 73820962 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,048,954 | 1,473.821244 | 73820962 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,018,287 | 18.125438 | 73820962 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 972,891 | 0.000000 | 73820962 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 934,514 | 0.005620 | 73820962 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 412 | 931,771 | 0.000022 | 73820962 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 870,232 | 476.280692 | 73820962 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 816,261 | 3,863.161877 | 73820962 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 776,336 | 14,715.920801 | 73820962 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | DRB/WETH | 10000 | 775,195 | 0.000000 | 73820962 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 769,916 | 31,577,536.292837 | 73820962 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4550 | 738,967 | 25.517892 | 73820962 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | XDP/USDC | 100 | 678,904 | 0.012842 | 73820962 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 663,059 | 0.000022 | 73820962 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 662,740 | 587,609.821717 | 73820962 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | QUID/USDC | 100 | 656,174 | 0.038564 | 73820962 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 624,685 | 23,823,396.735425 | 73820962 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 616,886 | 976.346694 | 73820962 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 598,305 | 0.001667 | 73820962 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 594,602 | 98.587107 | 73820962 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 584,000 | 0.089460 | 73820962 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 573,338 | 0.000003 | 73820962 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 538,585 | 0.355765 | 73820962 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 522,535 | 1.001612 | 73820962 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 499,028 | 0.797874 | 73820962 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 491,104 | 4,348,322.604811 | 73820962 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 447,056 | 0.024804 | 73820962 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 446,477 | 3,873.940273 | 73820962 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 410,861 | 1,476.586789 | 73820962 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 408,997 | 588,882.190684 | 73820962 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 386,327 | 346.074295 | 73820962 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 11 | 370,111 | 1.001525 | 73820962 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 365,438 | 1,479.929503 | 73820962 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 345,003 | 0.000008 | 73820962 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 316,441 | 0.041638 | 73820962 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | WETH/cbZEC | 10000 | 302,824 | 2.409007 | 73820962 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,959 | 1.362143 | 73820962 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 279,911 | 3,113,659.518834 | 73820962 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | WETH/SPX | 10000 | 273,940 | 5,982.958650 | 73820962 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | EURC/USDC | 500 | 272,050 | 1.070977 | 73820962 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 266,516 | 0.032417 | 73820962 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | WETH/AERO | 10000 | 265,539 | 3,891.247341 | 73820962 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 29978 ; routes examinées : 350143040 ; candidats optimisés : 224874 ; net attendu > 0 : 35 ; dernier cycle 1245.3 ms
- Rejets (moteur) : {'spread_below_threshold': 341483405, 'liquidity_below_min': 4886884, 'unquotable': 534102, 'negative_expected_net': 224839, 'borrow_bound_too_small': 31195, 'cycle_budget_exhausted': 1601}
- Enregistrements de la session : 57463 ; net attendu > 0 : 35 ; simulés (eth_call de la vraie tx) : 10 (ok 6, échec 4) ; étiquettes ghost N+1 : 3/6 positives
- Décisions : {'REJECTED': 57463} ; motifs de rejet : {'below_safety_margin': 22, 'negative_expected_net': 57428, 'p_lower_below_threshold': 33, 'reliability_not_demonstrated': 2, 'sim_below_estimate': 3, 'simulated_net_nonpositive': 3, 'simulation_failed': 4, 'stale_data': 12}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 73814132 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 357.526732 USDC | 0.073467 USDC | 0.000000 USDC | 0.003328 USDC | 0.070139 USDC (0.0645 €) | — | 1.96 | 0.129 (n=413) | REJECTED | below_safety_margin(70139<71505), p_lower_below_threshold(0.13<0.75) |
| 73814132 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 357.526732 USDC | 0.073467 USDC | 0.000000 USDC | 0.003328 USDC | 0.070139 USDC (0.0645 €) | — | 1.96 | 0.129 (n=413) | REJECTED | below_safety_margin(70139<71505), p_lower_below_threshold(0.13<0.75) |
| 73814132 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.244571 WETH | 0.000050 WETH | 0.000000 WETH | 0.000002 WETH | 0.000048 WETH (0.0644 €) | — | 1.95 | 0.129 (n=413) | REJECTED | below_safety_margin(47803840584070<48914131374953), p_lower_below_threshold(0.13<0.75) |
| 73814132 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.244571 WETH | 0.000050 WETH | 0.000000 WETH | 0.000002 WETH | 0.000048 WETH (0.0644 €) | — | 1.95 | 0.129 (n=413) | REJECTED | below_safety_margin(47803840584070<48914131374953), p_lower_below_threshold(0.13<0.75) |
| 73814132 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 199.955780 USDC | 0.038147 USDC | 0.000000 USDC | 0.003328 USDC | 0.034819 USDC (0.0320 €) | — | 1.74 | 0.103 (n=139) | REJECTED | below_safety_margin(34819<39991), p_lower_below_threshold(0.10<0.75) |
| 73814132 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 199.955780 USDC | 0.038147 USDC | 0.000000 USDC | 0.003328 USDC | 0.034819 USDC (0.0320 €) | — | 1.74 | 0.103 (n=139) | REJECTED | below_safety_margin(34819<39991), p_lower_below_threshold(0.10<0.75) |
| 73814132 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.136916 WETH | 0.000026 WETH | 0.000000 WETH | 0.000002 WETH | 0.000024 WETH (0.0320 €) | — | 1.73 | 0.103 (n=139) | REJECTED | below_safety_margin(23733923703027<27383254014642), p_lower_below_threshold(0.10<0.75) |
| 73814132 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.136916 WETH | 0.000026 WETH | 0.000000 WETH | 0.000002 WETH | 0.000024 WETH (0.0320 €) | — | 1.73 | 0.103 (n=139) | REJECTED | below_safety_margin(23733923703027<27383254014642), p_lower_below_threshold(0.10<0.75) |
| 73814132 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.003457 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0263 €) | — | 1.82 | 0.296 (n=1784) | REJECTED | below_safety_margin(63<69), p_lower_below_threshold(0.30<0.75) |
| 73814132 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.003457 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0263 €) | — | 1.82 | 0.296 (n=1784) | REJECTED | below_safety_margin(63<69), p_lower_below_threshold(0.30<0.75) |
| 73814132 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 158.665814 USDC | 0.032891 USDC | 0.000000 USDC | 0.004450 USDC | 0.028441 USDC (0.0262 €) | — | 1.79 | 0.296 (n=1784) | REJECTED | below_safety_margin(28441<31733), p_lower_below_threshold(0.30<0.75) |
| 73814132 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 158.665814 USDC | 0.032891 USDC | 0.000000 USDC | 0.004450 USDC | 0.028441 USDC (0.0262 €) | — | 1.79 | 0.296 (n=1784) | REJECTED | below_safety_margin(28441<31733), p_lower_below_threshold(0.30<0.75) |
| 73814132 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.126222 WETH | 0.000022 WETH | 0.000000 WETH | 0.000003 WETH | 0.000019 WETH (0.0260 €) | — | 1.53 | 0.296 (n=1784) | REJECTED | below_safety_margin(19253643144653<25244476835706), p_lower_below_threshold(0.30<0.75) |
| 73814132 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.126222 WETH | 0.000022 WETH | 0.000000 WETH | 0.000003 WETH | 0.000019 WETH (0.0260 €) | — | 1.53 | 0.296 (n=1784) | REJECTED | below_safety_margin(19253643144653<25244476835706), p_lower_below_threshold(0.30<0.75) |
| 73815930 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.005171 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0019 €) | — | 2.71 | 0.295 (n=1785) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.30<0.75) |
| 73815929 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 7.480300 USDC | 0.006362 USDC | 0.000000 USDC | 0.004446 USDC | 0.001916 USDC (0.0018 €) | 0.001916 USDC | 2.56 | 0.373 (n=694) | REJECTED | stale_data(4620ms>4000.0), p_lower_below_threshold(0.37<0.75) |
| 73815897 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 7.508991 USDC | 0.006362 USDC | 0.000000 USDC | 0.004451 USDC | 0.001911 USDC (0.0018 €) | — | 2.54 | 0.374 (n=692) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.37<0.75) |
| 73815898 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 7.480300 USDC | 0.006362 USDC | 0.000000 USDC | 0.004451 USDC | 0.001911 USDC (0.0018 €) | -0.002712 USDC | 2.55 | 0.373 (n=694) | REJECTED | sim_below_estimate(1739<6362), simulated_net_nonpositive, p_lower_below_threshold(0.37<0.75) |
| 73815929 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.005088 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0017 €) | 0.000001 WETH | 2.54 | 0.373 (n=694) | REJECTED | stale_data(4614ms>4000.0), p_lower_below_threshold(0.37<0.75) |
| 73815898 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.005109 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0017 €) | -0.000002 WETH | 2.52 | 0.373 (n=694) | REJECTED | sim_below_estimate(1170671145155<4326631984020), simulated_net_nonpositive, p_lower_below_threshold(0.37<0.75) |
| 73815897 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.005102 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0017 €) | — | 2.53 | 0.374 (n=692) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.37<0.75) |
| 73815929 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 7.344977 USDC | 0.006213 USDC | 0.000000 USDC | 0.004446 USDC | 0.001767 USDC (0.0016 €) | — | 2.41 | 0.295 (n=1785) | REJECTED | stale_data(4630ms>4000.0), p_lower_below_threshold(0.30<0.75) |
| 73815897 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 7.343325 USDC | 0.006213 USDC | 0.000000 USDC | 0.004451 USDC | 0.001762 USDC (0.0016 €) | — | 2.40 | 0.296 (n=1784) | REJECTED | p_lower_below_threshold(0.30<0.75) |
| 73815898 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 7.344977 USDC | 0.006213 USDC | 0.000000 USDC | 0.004451 USDC | 0.001762 USDC (0.0016 €) | — | 2.40 | 0.295 (n=1785) | REJECTED | p_lower_below_threshold(0.30<0.75) |
| 73815929 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.005044 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0016 €) | 0.000001 WETH | 2.37 | 0.295 (n=1785) | REJECTED | stale_data(4625ms>4000.0), p_lower_below_threshold(0.30<0.75) |

## Fiabilité et décision
- Observations ghost : 9381 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
