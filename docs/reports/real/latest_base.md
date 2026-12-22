# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-22T14:36:04+00:00 ; durée 246.99 min ; blocs 73724819 → 73798894 (7663 vus)

## Connexion
- Requêtes RPC : 114493 ; erreurs : 100 ; latence p50/p95 : 419.4/1,556.5 ms
- Rafraîchissements d'état : 7663 ; âge des données au dernier bloc : 10.36 s ; changements de frais LP observés (pools à frais dynamiques) : 6464
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 59889 ; cycles déclenchés par événement : 17345 ; avance médiane sur le rafraîchissement multicall : 376 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,474.95 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 378 pools, 220 jetons, 11680 routes
- Par DEX : uniswap_v3 117, aerodrome 146, aerodrome_slipstream 81, pancakeswap_v3 25, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3477 (énumérés 225, par paires 0), mesurés 381, sous le plancher de 10000.0 $ : 3 → gardés 378 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1466.192701, 'cbBTC': 45389.675531, 'AERO': 0.378787}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 67,723,932 | 1,474.945775 | 73798922 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,225,452 | 0.032498 | 73798922 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,971,210 | 50.565253 | 73798922 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,318,116 | 0.032464 | 73798922 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,636,654 | 0.000022 | 73798922 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,581,395 | 1,476.459281 | 73798922 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,605,289 | 1,477.017928 | 73798922 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,605,095 | 0.032511 | 73798922 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,392,701 | 2.644986 | 73798922 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,384,884 | 1.000003 | 73798922 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,180,659 | 42,797.634870 | 73798922 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 208 | 1,761,743 | 1,476.741981 | 73798922 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,683,899 | 0.000022 | 73798922 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,355,103 | 0.866617 | 73798922 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,308,102 | 1,287,466.718497 | 73798922 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,264,108 | 50.532163 | 73798922 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,252,605 | 0.032480 | 73798922 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,237,863 | 0.034199 | 73798922 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,062,978 | 85.998502 | 73798922 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,049,307 | 1,474.558284 | 73798922 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,014,691 | 18.296931 | 73798922 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 972,469 | 0.000000 | 73798922 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 935,613 | 0.005623 | 73798922 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 580 | 930,444 | 0.000022 | 73798922 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 871,461 | 474.865053 | 73798922 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 809,914 | 3,894.557414 | 73798922 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 776,824 | 0.000000 | 73798922 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 776,722 | 14,622.474742 | 73798922 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 770,217 | 31,608,765.193961 | 73798922 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4575 | 738,921 | 25.519631 | 73798922 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | XDP/USDC | 100 | 676,573 | 0.012760 | 73798922 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 663,199 | 587,609.821717 | 73798922 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 662,124 | 0.000022 | 73798922 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | QUID/USDC | 100 | 657,395 | 0.038690 | 73798922 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 626,858 | 23,709,527.665843 | 73798922 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 618,378 | 972.994145 | 73798922 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 597,274 | 0.001667 | 73798922 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 594,746 | 98.539229 | 73798922 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 580,525 | 0.088520 | 73798922 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 572,641 | 0.000003 | 73798922 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 537,945 | 0.354936 | 73798922 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 522,456 | 1.001510 | 73798922 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 499,373 | 0.797874 | 73798922 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 491,464 | 4,347,963.093108 | 73798922 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 449,236 | 0.024979 | 73798922 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 443,722 | 3,873.940273 | 73798922 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 411,100 | 1,476.275384 | 73798922 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4043 | 409,241 | 584,667.735277 | 73798922 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 386,818 | 345.620525 | 73798922 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 8 | 370,143 | 1.001454 | 73798922 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 365,564 | 1,477.647477 | 73798922 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 342,929 | 0.000008 | 73798922 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 316,696 | 0.041705 | 73798922 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | WETH/cbZEC | 10000 | 303,721 | 2.404566 | 73798922 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,959 | 1.362143 | 73798922 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 280,510 | 3,105,349.463913 | 73798922 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | WETH/SPX | 10000 | 274,389 | 5,971.647463 | 73798922 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 266,158 | 0.032498 | 73798922 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | WETH/AERO | 10000 | 262,422 | 3,891.247341 | 73798922 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |
| uniswap_v3 | EURC/USDC | 500 | 261,778 | 1.070385 | 73798922 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |

## Recherche d'opportunités
- Cycles : 25007 ; routes examinées : 292081760 ; candidats optimisés : 175095 ; net attendu > 0 : 8 ; dernier cycle 297.3 ms
- Rejets (moteur) : {'spread_below_threshold': 284661760, 'liquidity_below_min': 4168773, 'unquotable': 512806, 'negative_expected_net': 175087, 'borrow_bound_too_small': 25326, 'cycle_budget_exhausted': 1058}
- Enregistrements de la session : 22862 ; net attendu > 0 : 8 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 22862} ; motifs de rejet : {'below_safety_margin': 8, 'negative_expected_net': 22854, 'p_lower_below_threshold': 6, 'reliability_not_demonstrated': 2, 'stale_data': 8}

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
