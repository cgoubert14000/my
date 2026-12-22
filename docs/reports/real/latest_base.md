# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-22T15:18:52+00:00 ; durée 289.79 min ; blocs 73724819 → 73811743 (10124 vus)

## Connexion
- Requêtes RPC : 137859 ; erreurs : 130 ; latence p50/p95 : 387.6/1,508.2 ms
- Rafraîchissements d'état : 10124 ; âge des données au dernier bloc : 8.15 s ; changements de frais LP observés (pools à frais dynamiques) : 7976
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 60472 ; cycles déclenchés par événement : 17581 ; avance médiane sur le rafraîchissement multicall : 378 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,471.52 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 378 pools, 220 jetons, 11680 routes
- Par DEX : uniswap_v3 117, aerodrome 146, aerodrome_slipstream 81, pancakeswap_v3 25, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3477 (énumérés 225, par paires 0), mesurés 381, sous le plancher de 10000.0 $ : 3 → gardés 378 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1466.192701, 'cbBTC': 45389.675531, 'AERO': 0.378787}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 67,609,487 | 1,471.519197 | 73811765 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,254,198 | 0.032350 | 73811765 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,968,985 | 50.362718 | 73811765 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,274,051 | 0.032418 | 73811765 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,634,574 | 0.000022 | 73811765 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,572,353 | 1,469.177648 | 73811765 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,606,427 | 0.032352 | 73811765 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,600,021 | 1,468.561628 | 73811765 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,390,012 | 1.000003 | 73811765 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,388,547 | 2.643161 | 73811765 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,173,750 | 42,870.229594 | 73811765 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 208 | 1,758,047 | 1,468.639582 | 73811765 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,686,490 | 0.000022 | 73811765 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,355,103 | 0.866617 | 73811765 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,304,666 | 1,288,251.938138 | 73811765 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,262,045 | 50.438861 | 73811765 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,253,494 | 0.032403 | 73811765 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,238,920 | 0.034066 | 73811765 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,062,978 | 85.998502 | 73811765 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,048,090 | 1,471.699080 | 73811765 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,013,189 | 18.373147 | 73811765 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 972,511 | 0.000000 | 73811765 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 933,398 | 0.005623 | 73811765 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 520 | 932,144 | 0.000022 | 73811765 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 868,774 | 476.355828 | 73811765 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 809,560 | 3,888.559670 | 73811765 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 775,950 | 14,706.565700 | 73811765 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | DRB/WETH | 10000 | 774,988 | 0.000000 | 73811765 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 768,706 | 31,576,935.286017 | 73811765 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 737,400 | 25.592573 | 73811765 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | XDP/USDC | 100 | 677,660 | 0.012799 | 73811765 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 663,330 | 0.000022 | 73811765 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 661,658 | 587,609.821717 | 73811765 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | QUID/USDC | 100 | 656,005 | 0.038547 | 73811765 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 623,665 | 23,823,396.735425 | 73811765 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 615,725 | 976.818833 | 73811765 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 598,286 | 0.001665 | 73811765 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 594,864 | 98.500238 | 73811765 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 582,855 | 0.089148 | 73811765 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 573,798 | 0.000003 | 73811765 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 538,161 | 0.355211 | 73811765 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 522,514 | 1.001511 | 73811765 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 498,213 | 0.797874 | 73811765 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 490,302 | 4,348,321.818099 | 73811765 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 447,489 | 0.024839 | 73811765 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 443,358 | 3,873.940273 | 73811765 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 410,256 | 1,469.328901 | 73811765 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 408,278 | 585,049.921503 | 73811765 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 385,916 | 345.627284 | 73811765 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 11 | 370,143 | 1.001524 | 73811765 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 365,139 | 1,473.073162 | 73811765 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 343,497 | 0.000008 | 73811765 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 316,019 | 0.041527 | 73811765 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | WETH/cbZEC | 10000 | 302,923 | 2.405423 | 73811765 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,959 | 1.362143 | 73811765 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 279,787 | 3,106,866.501333 | 73811765 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | WETH/SPX | 10000 | 273,493 | 5,982.958650 | 73811765 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | EURC/USDC | 500 | 272,050 | 1.070977 | 73811765 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 266,536 | 0.032348 | 73811765 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | WETH/AERO | 10000 | 262,531 | 3,891.247341 | 73811765 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 27704 ; routes examinées : 323582720 ; candidats optimisés : 183597 ; net attendu > 0 : 8 ; dernier cycle 2283.0 ms
- Rejets (moteur) : {'spread_below_threshold': 315568157, 'liquidity_below_min': 4472423, 'unquotable': 514962, 'negative_expected_net': 183589, 'borrow_bound_too_small': 28023, 'cycle_budget_exhausted': 1328}
- Enregistrements de la session : 22868 ; net attendu > 0 : 8 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 22868} ; motifs de rejet : {'below_safety_margin': 8, 'negative_expected_net': 22860, 'p_lower_below_threshold': 6, 'reliability_not_demonstrated': 2, 'stale_data': 8}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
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
