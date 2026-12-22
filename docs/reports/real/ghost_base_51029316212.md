# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-22T15:28:01+00:00 ; durée 298.93 min ; blocs 73724819 → 73814489 (10526 vus)

## Connexion
- Requêtes RPC : 142183 ; erreurs : 130 ; latence p50/p95 : 395.8/1,482.2 ms
- Rafraîchissements d'état : 10526 ; âge des données au dernier bloc : 7.62 s ; changements de frais LP observés (pools à frais dynamiques) : 8327
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 61237 ; cycles déclenchés par événement : 17787 ; avance médiane sur le rafraîchissement multicall : 373 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,465.36 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 378 pools, 220 jetons, 11680 routes
- Par DEX : uniswap_v3 117, aerodrome 146, aerodrome_slipstream 81, pancakeswap_v3 25, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3477 (énumérés 225, par paires 0), mesurés 381, sous le plancher de 10000.0 $ : 3 → gardés 378 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1466.192701, 'cbBTC': 45389.675531, 'AERO': 0.378787}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 67,392,208 | 1,465.363810 | 73814511 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,162,551 | 0.032351 | 73814511 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,940,727 | 50.349792 | 73814511 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,247,776 | 0.032381 | 73814511 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,624,889 | 0.000022 | 73814511 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,556,485 | 1,468.282877 | 73814511 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,595,517 | 0.032347 | 73814511 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,590,358 | 1,467.768285 | 73814511 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,387,547 | 2.645217 | 73814511 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,379,956 | 1.000003 | 73814511 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,165,518 | 42,836.202338 | 73814511 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 193 | 1,751,349 | 1,467.786046 | 73814511 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,681,222 | 0.000022 | 73814511 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,355,103 | 0.866617 | 73814511 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,299,209 | 1,288,251.938138 | 73814511 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,256,821 | 50.438861 | 73814511 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,248,234 | 0.032367 | 73814511 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,236,458 | 0.034219 | 73814511 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,062,978 | 85.998502 | 73814511 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,045,899 | 1,465.274886 | 73814511 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,014,863 | 18.288228 | 73814511 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 968,443 | 0.000000 | 73814511 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 929,036 | 0.005620 | 73814511 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 544 | 928,655 | 0.000022 | 73814511 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 864,994 | 476.685166 | 73814511 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 807,879 | 3,881.064228 | 73814511 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 772,469 | 14,726.941368 | 73814511 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | DRB/WETH | 10000 | 771,648 | 0.000000 | 73814511 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 765,604 | 31,563,976.053719 | 73814511 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 737,400 | 25.592573 | 73814511 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | XDP/USDC | 100 | 678,816 | 0.012842 | 73814511 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 660,776 | 0.000022 | 73814511 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 658,891 | 587,609.821717 | 73814511 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | QUID/USDC | 100 | 655,806 | 0.038527 | 73814511 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 621,057 | 23,823,396.735425 | 73814511 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 613,198 | 976.669956 | 73814511 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 595,449 | 0.001663 | 73814511 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 594,676 | 98.562640 | 73814511 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 582,985 | 0.089183 | 73814511 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 571,384 | 0.000003 | 73814511 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 538,161 | 0.355211 | 73814511 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 522,474 | 1.001633 | 73814511 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 496,129 | 0.797874 | 73814511 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 488,252 | 4,348,321.818099 | 73814511 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 446,885 | 0.024790 | 73814511 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 442,257 | 3,873.940273 | 73814511 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 408,722 | 1,468.084666 | 73814511 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 406,571 | 585,049.921503 | 73814511 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 384,302 | 345.627284 | 73814511 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 8 | 370,103 | 1.001576 | 73814511 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 364,375 | 1,470.233252 | 73814511 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 342,503 | 0.000008 | 73814511 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 315,971 | 0.041514 | 73814511 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | WETH/cbZEC | 10000 | 301,344 | 2.408340 | 73814511 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,959 | 1.362143 | 73814511 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 278,646 | 3,105,929.393432 | 73814511 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | WETH/SPX | 10000 | 272,349 | 5,982.958650 | 73814511 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | EURC/USDC | 500 | 272,050 | 1.070977 | 73814511 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 265,417 | 0.032356 | 73814511 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | WETH/AERO | 10000 | 262,244 | 3,891.247341 | 73814511 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 28312 ; routes examinées : 330684160 ; candidats optimisés : 206404 ; net attendu > 0 : 22 ; dernier cycle 85.3 ms
- Rejets (moteur) : {'spread_below_threshold': 322458072, 'liquidity_below_min': 4633456, 'unquotable': 526226, 'negative_expected_net': 206382, 'borrow_bound_too_small': 29171, 'cycle_budget_exhausted': 1467}
- Enregistrements de la session : 45658 ; net attendu > 0 : 22 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 45658} ; motifs de rejet : {'below_safety_margin': 22, 'negative_expected_net': 45636, 'p_lower_below_threshold': 20, 'reliability_not_demonstrated': 2, 'stale_data': 8}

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
| 73797351 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 36.442395 USDC | 0.006493 USDC | 0.000000 USDC | 0.005142 USDC | 0.001351 USDC (0.0012 €) | — | 0.37 | 0.296 (n=1784) | REJECTED | below_safety_margin(1351<7288), stale_data(6219ms>4000.0), p_lower_below_threshold(0.30<0.75) |
| 73797351 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.024584 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0012 €) | — | 0.37 | 0.296 (n=1784) | REJECTED | below_safety_margin(902926430526<4916753716415), stale_data(6213ms>4000.0), p_lower_below_threshold(0.30<0.75) |
| 73797351 | USDC→[pancakeswap_v3]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 33.877209 USDC | 0.005873 USDC | 0.000000 USDC | 0.005142 USDC | 0.000731 USDC (0.0007 €) | — | 0.22 | 0.296 (n=1784) | REJECTED | below_safety_margin(731<6775), stale_data(6230ms>4000.0), p_lower_below_threshold(0.30<0.75) |
| 73797351 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→USDT→[uniswap_v3]→WETH | 0.023290 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0007 €) | — | 0.21 | 0.296 (n=1784) | REJECTED | below_safety_margin(485284129927<4657910835019), stale_data(6224ms>4000.0), p_lower_below_threshold(0.30<0.75) |
| 73797351 | USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 34.026533 USDC | 0.005734 USDC | 0.000000 USDC | 0.005142 USDC | 0.000592 USDC (0.0005 €) | — | 0.17 | 0.296 (n=1784) | REJECTED | below_safety_margin(592<6805), stale_data(6242ms>4000.0), p_lower_below_threshold(0.30<0.75) |
| 73797351 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH | 0.023058 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0005 €) | — | 0.17 | 0.296 (n=1784) | REJECTED | below_safety_margin(389743541311<4611636071406), stale_data(6236ms>4000.0), p_lower_below_threshold(0.30<0.75) |
| 73797351 | USDC→[uniswap_v2]→WETH→[pancakeswap_v3]→USDC | 41.507030 USDC | 0.003604 USDC | 0.000000 USDC | 0.003316 USDC | 0.000288 USDC (0.0003 €) | — | 0.07 | 0.156 (n=2) | REJECTED | below_safety_margin(288<8301), stale_data(6335ms>4000.0), reliability_not_demonstrated |
| 73797351 | WETH→[pancakeswap_v3]→USDC→[uniswap_v2]→WETH | 0.028462 WETH | 0.000002 WETH | 0.000000 WETH | 0.000002 WETH | 0.000000 WETH (0.0003 €) | — | 0.07 | 0.156 (n=2) | REJECTED | below_safety_margin(188024733817<5692330004391), stale_data(6332ms>4000.0), reliability_not_demonstrated |

## Fiabilité et décision
- Observations ghost : 9375 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
