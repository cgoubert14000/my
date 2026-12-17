# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-17T14:28:38+00:00 ; durée 54.53 min ; blocs 71620327 → 71636678 (4350 vus)

## Connexion
- Requêtes RPC : 37977 ; erreurs : 0 ; latence p50/p95 : 303.5/1,174.4 ms
- Rafraîchissements d'état : 4350 ; âge des données au dernier bloc : 7.54 s ; changements de frais LP observés (pools à frais dynamiques) : 1959
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 6485 ; cycles déclenchés par événement : 2245 ; avance médiane sur le rafraîchissement multicall : 234 ms
- Gaz : base fee 0.005001 gwei ; prix ETH (pool le plus profond) : 1,441.85 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 223 jetons, 11460 routes
- Par DEX : uniswap_v3 116, aerodrome 148, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3498 (énumérés 228, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1438.526518, 'cbBTC': 45471.041111, 'AERO': 0.3339}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,840,322 | 1,441.849009 | 71636696 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,755,576 | 0.031833 | 71636696 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,540,361 | 54.903605 | 71636696 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,966,746 | 0.031847 | 71636696 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,318,587 | 0.000022 | 71636696 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,218,313 | 1,439.493938 | 71636696 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,843,908 | 0.031837 | 71636696 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,468,318 | 1,439.074493 | 71636696 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,382,744 | 0.999440 | 71636696 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,313,049 | 2.989342 | 71636696 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,150,186 | 42,067.567817 | 71636696 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 185 | 1,756,747 | 1,438.923691 | 71636696 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,583,878 | 0.000022 | 71636696 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,983 | 0.869784 | 71636696 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,342,288 | 1,168,464.958053 | 71636696 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2510 | 1,252,420 | 0.031863 | 71636696 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,239,396 | 54.828479 | 71636696 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,221,385 | 0.038378 | 71636696 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,073,329 | 84.347737 | 71636696 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,047,133 | 16.780518 | 71636696 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,037,666 | 1,441.695146 | 71636696 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,017,300 | 0.000000 | 71636696 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 979,112 | 0.006133 | 71636696 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 970,608 | 0.000022 | 71636696 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 867,224 | 447.364678 | 71636696 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 786,639 | 14,042.681128 | 71636696 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4625 | 766,501 | 24.105643 | 71636696 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 747,512 | 32,225,118.690293 | 71636696 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | WETH/AERO | 3000 | 739,079 | 4,310.530839 | 71636696 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 716,992 | 0.000000 | 71636696 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 673,369 | 0.000022 | 71636696 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 655,314 | 569,257.797142 | 71636696 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 654,001 | 0.111051 | 71636696 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 634,463 | 22,370,123.453814 | 71636696 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 617,957 | 91.275866 | 71636696 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 604,467 | 0.033751 | 71636696 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/MORPHO | 3000 | 600,576 | 998.675433 | 71636696 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | XDP/USDC | 100 | 600,446 | 0.010126 | 71636696 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 592,872 | 0.001649 | 71636696 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 559,423 | 0.000003 | 71636696 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 497,611 | 1.000925 | 71636696 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 490,010 | 4,176,612.702954 | 71636696 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 487,793 | 0.799116 | 71636696 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 483,149 | 0.286251 | 71636696 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 471,819 | 0.026863 | 71636696 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 414,540 | 4,280.267400 | 71636696 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4040 | 406,463 | 572,633.169051 | 71636696 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 406,433 | 1,439.511068 | 71636696 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | USDC/USDT | 11 | 371,226 | 1.001013 | 71636696 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 362,443 | 1,442.683354 | 71636696 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 360,558 | 359.120798 | 71636696 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 339,500 | 2.158786 | 71636696 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 330,945 | 0.000007 | 71636696 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 322,355 | 0.043209 | 71636696 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71636696 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | WETH/VVV | 8433 | 280,857 | 54.909541 | 71636696 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | WETH/SPX | 10000 | 280,199 | 6,042.153474 | 71636696 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/TALNT | 3000 | 258,561 | 30.838094 | 71636696 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| uniswap_v3 | WETH/DEGEN | 3000 | 257,826 | 3,041,095.502884 | 71636696 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/USDC | 100 | 255,097 | 1,439.151980 | 71636696 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |

## Recherche d'opportunités
- Cycles : 6594 ; routes examinées : 75567240 ; candidats optimisés : 35443 ; net attendu > 0 : 5 ; dernier cycle 1476.5 ms
- Rejets (moteur) : {'spread_below_threshold': 73332615, 'liquidity_below_min': 1044070, 'pool_quarantined': 326592, 'negative_expected_net': 35438, 'borrow_bound_too_small': 6612, 'cycle_budget_exhausted': 1033, 'unquotable': 396}
- Enregistrements de la session : 1035 ; net attendu > 0 : 5 ; simulés (eth_call de la vraie tx) : 5 (ok 0, échec 5) ; étiquettes ghost N+1 : 0/3 positives
- Décisions : {'REJECTED': 1035} ; motifs de rejet : {'negative_expected_net': 1030, 'p_lower_below_threshold': 5, 'price_impact': 5, 'simulation_failed': 5}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 71628256 | cbBTC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome_slipstream]→cbBTC | 0.000022 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 4.55 | 0.192 (n=357) | REJECTED | price_impact(200bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.19<0.75) |
| 71628256 | cbBTC→[aerodrome]→fBOMB→[aerodrome]→WETH→[pancakeswap_v3]→cbBTC | 0.000022 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 4.55 | 0.221 (n=151) | REJECTED | price_impact(200bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.22<0.75) |
| 71628256 | cbBTC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome_slipstream]→cbBTC | 0.000022 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 4.55 | 0.192 (n=357) | REJECTED | price_impact(200bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.19<0.75) |
| 71628256 | cbBTC→[aerodrome]→fBOMB→[aerodrome]→WETH→[pancakeswap_v3]→cbBTC | 0.000022 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 4.55 | 0.221 (n=151) | REJECTED | price_impact(200bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.22<0.75) |
| 71628460 | cbBTC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome_slipstream]→cbBTC | 0.000022 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 4.55 | 0.191 (n=358) | REJECTED | price_impact(198bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.19<0.75) |

## Fiabilité et décision
- Observations ghost : 9334 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
