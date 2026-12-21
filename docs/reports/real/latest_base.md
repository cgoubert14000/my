# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-21T03:37:00+00:00 ; durée 271.24 min ; blocs 73087821 → 73169184 (18344 vus)

## Connexion
- Requêtes RPC : 172466 ; erreurs : 10 ; latence p50/p95 : 411.4/1,585.1 ms
- Rafraîchissements d'état : 18344 ; âge des données au dernier bloc : 7.96 s ; changements de frais LP observés (pools à frais dynamiques) : 7814
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 30514 ; cycles déclenchés par événement : 10154 ; avance médiane sur le rafraîchissement multicall : 289 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,506.91 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 224 jetons, 12064 routes
- Par DEX : uniswap_v3 116, aerodrome 150, aerodrome_slipstream 83, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3479 (énumérés 230, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1527.910853, 'cbBTC': 46122.955867, 'AERO': 0.406696}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,948,280 | 1,506.911745 | 73169205 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,967,235 | 0.032987 | 73169205 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,197,648 | 49.512596 | 73169205 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,413,663 | 0.032920 | 73169205 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,650,354 | 1,505.047296 | 73169205 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,483,289 | 0.000022 | 73169205 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,675,267 | 0.033000 | 73169205 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,635,823 | 1,504.974650 | 73169205 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,473,524 | 2.512365 | 73169205 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,400,256 | 1.000003 | 73169205 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,178,283 | 44,770.329893 | 73169205 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 107 | 1,784,529 | 1,504.947734 | 73169205 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,619,928 | 0.000022 | 73169205 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,282 | 0.868329 | 73169205 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,338,382 | 1,283,757.419336 | 73169205 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,290,667 | 49.534117 | 73169205 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,267,387 | 0.032936 | 73169205 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,253,780 | 0.032708 | 73169205 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,060,371 | 1,506.788066 | 73169205 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,053,586 | 87.538555 | 73169205 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,020,830 | 17.990800 | 73169205 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 996,966 | 0.000000 | 73169205 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 934,059 | 0.005448 | 73169205 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 929,868 | 0.000022 | 73169205 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 894,114 | 476.044359 | 73169205 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 839,207 | 3,778.826229 | 73169205 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 809,256 | 0.000000 | 73169205 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 785,774 | 31,730,191.955591 | 73169205 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 785,651 | 14,437.783006 | 73169205 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4525 | 704,458 | 27.143136 | 73169205 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/BRETT | 10000 | 675,668 | 592,584.754422 | 73169205 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 667,342 | 0.000022 | 73169205 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 661,305 | 0.012212 | 73169205 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | ELSA/USDC | 100 | 630,176 | 0.103150 | 73169205 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 629,393 | 24,384,108.869056 | 73169205 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 622,891 | 896.945238 | 73169205 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 616,601 | 91.677707 | 73169205 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 612,515 | 0.034449 | 73169205 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 608,034 | 0.001705 | 73169205 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 601,428 | 0.000003 | 73169205 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 560,504 | 0.386197 | 73169205 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 541,784 | 1.001150 | 73169205 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 510,002 | 0.798482 | 73169205 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 500,014 | 4,383,914.465633 | 73169205 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 460,181 | 3,752.293295 | 73169205 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 453,840 | 0.025367 | 73169205 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 419,347 | 1,505.038456 | 73169205 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 416,215 | 588,868.852465 | 73169205 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 374,736 | 347.046309 | 73169205 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 11 | 372,614 | 1.001130 | 73169205 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 369,691 | 1,508.566054 | 73169205 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 350,112 | 0.000009 | 73169205 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 315,529 | 2.288279 | 73169205 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 312,103 | 0.040504 | 73169205 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/MORPHO | 10000 | 307,251 | 0.597578 | 73169205 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,493 | 1.357931 | 73169205 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 289,489 | 6,182.952931 | 73169205 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 285,356 | 3,125,682.359928 | 73169205 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/AERO | 10000 | 275,531 | 3,756.949702 | 73169205 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |
| uniswap_v3 | EURC/USDC | 500 | 267,780 | 1.068527 | 73169205 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |

## Recherche d'opportunités
- Cycles : 28497 ; routes examinées : 343787808 ; candidats optimisés : 165790 ; net attendu > 0 : 12 ; dernier cycle 358.6 ms
- Rejets (moteur) : {'spread_below_threshold': 334171085, 'liquidity_below_min': 5257029, 'borrow_bound_too_small': 657539, 'negative_expected_net': 165778, 'cycle_budget_exhausted': 519}
- Enregistrements de la session : 15230 ; net attendu > 0 : 12 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 15230} ; motifs de rejet : {'below_safety_margin': 12, 'negative_expected_net': 15218, 'p_lower_below_threshold': 12}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 73152967 | cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→cbBTC | 0.001073 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0021 €) | — | 0.47 | 0.129 (n=413) | REJECTED | below_safety_margin(5<21), p_lower_below_threshold(0.13<0.75) |
| 73152967 | cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→cbBTC | 0.001073 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0021 €) | — | 0.47 | 0.129 (n=413) | REJECTED | below_safety_margin(5<21), p_lower_below_threshold(0.13<0.75) |
| 73152967 | WETH→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.036083 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0020 €) | — | 0.39 | 0.129 (n=413) | REJECTED | below_safety_margin(1409061150520<7216556421162), p_lower_below_threshold(0.13<0.75) |
| 73152967 | WETH→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.036083 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0020 €) | — | 0.39 | 0.129 (n=413) | REJECTED | below_safety_margin(1409061150520<7216556421162), p_lower_below_threshold(0.13<0.75) |
| 73152967 | WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.010326 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0003 €) | — | 0.24 | 0.374 (n=692) | REJECTED | below_safety_margin(251121086481<2065127055693), p_lower_below_threshold(0.37<0.75) |
| 73152967 | WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.010326 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0003 €) | — | 0.24 | 0.374 (n=692) | REJECTED | below_safety_margin(251121086481<2065127055693), p_lower_below_threshold(0.37<0.75) |
| 73152967 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC | 15.536268 USDC | 0.005260 USDC | 0.000000 USDC | 0.004895 USDC | 0.000365 USDC (0.0003 €) | — | 0.23 | 0.374 (n=692) | REJECTED | below_safety_margin(365<3107), p_lower_below_threshold(0.37<0.75) |
| 73152967 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC | 15.536268 USDC | 0.005260 USDC | 0.000000 USDC | 0.004895 USDC | 0.000365 USDC (0.0003 €) | — | 0.23 | 0.374 (n=692) | REJECTED | below_safety_margin(365<3107), p_lower_below_threshold(0.37<0.75) |
| 73152967 | WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.010192 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0001 €) | — | 0.08 | 0.296 (n=1784) | REJECTED | below_safety_margin(85854949075<2038499419089), p_lower_below_threshold(0.30<0.75) |
| 73152967 | WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.010192 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0001 €) | — | 0.08 | 0.296 (n=1784) | REJECTED | below_safety_margin(85854949075<2038499419089), p_lower_below_threshold(0.30<0.75) |
| 73152967 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC | 15.269703 USDC | 0.005012 USDC | 0.000000 USDC | 0.004895 USDC | 0.000117 USDC (0.0001 €) | — | 0.08 | 0.296 (n=1784) | REJECTED | below_safety_margin(117<3053), p_lower_below_threshold(0.30<0.75) |
| 73152967 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC | 15.269703 USDC | 0.005012 USDC | 0.000000 USDC | 0.004895 USDC | 0.000117 USDC (0.0001 €) | — | 0.08 | 0.296 (n=1784) | REJECTED | below_safety_margin(117<3053), p_lower_below_threshold(0.30<0.75) |

## Fiabilité et décision
- Observations ghost : 9369 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
