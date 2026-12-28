# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-28T00:48:15+00:00 ; durée 295.98 min ; blocs 76053778 → 76142549 (24787 vus)

## Connexion
- Requêtes RPC : 211781 ; erreurs : 0 ; latence p50/p95 : 291.4/1,416.4 ms
- Rafraîchissements d'état : 24787 ; âge des données au dernier bloc : 9.98 s ; changements de frais LP observés (pools à frais dynamiques) : 8443
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 26001 ; cycles déclenchés par événement : 9627 ; avance médiane sur le rafraîchissement multicall : 136 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,575.55 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 376 pools, 218 jetons, 11778 routes
- Par DEX : uniswap_v3 116, aerodrome 148, aerodrome_slipstream 77, pancakeswap_v3 25, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3473 (énumérés 223, par paires 0), mesurés 378, sous le plancher de 10000.0 $ : 2 → gardés 376 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1607.575579, 'cbBTC': 50187.120856, 'AERO': 0.417726}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,307,222 | 1,575.554489 | 76142583 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,788,892 | 0.032047 | 76142583 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,518,133 | 49.607817 | 76142583 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,645,590 | 0.031994 | 76142583 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,949,657 | 1,572.742861 | 76142583 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,610,700 | 0.000020 | 76142583 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,753,772 | 1,572.107640 | 76142583 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,663,252 | 0.032046 | 76142583 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,592,726 | 0.996845 | 76142583 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,446,238 | 2.481413 | 76142583 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,102,591 | 52,513.659999 | 76142583 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,867,931 | 1,572.414673 | 76142583 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,764,876 | 0.000020 | 76142583 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,396,656 | 1,288,710.926290 | 76142583 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,337,390 | 0.031353 | 76142583 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,336,533 | 0.032011 | 76142583 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,264,180 | 49.688553 | 76142583 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,150,445 | 0.000000 | 76142583 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,085,211 | 1,575.501338 | 76142583 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,052,968 | 16.544566 | 76142583 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,048,594 | 88.374064 | 76142583 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 412 | 995,825 | 0.000020 | 76142583 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 945,392 | 0.005283 | 76142583 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 926,106 | 486.567290 | 76142583 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 897,749 | 0.863460 | 76142583 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/AERO | 3000 | 861,708 | 3,907.225068 | 76142583 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 845,408 | 0.000000 | 76142583 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 845,135 | 29,450,257.805219 | 76142583 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 828,456 | 15,185.173015 | 76142583 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4545 | 773,111 | 24.057393 | 76142583 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 722,488 | 0.000020 | 76142583 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 697,567 | 615,894.955849 | 76142583 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 676,241 | 23,466,033.280471 | 76142583 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 662,267 | 1,025.307580 | 76142583 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 643,224 | 0.037132 | 76142583 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 633,747 | 0.001599 | 76142583 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 617,530 | 0.010723 | 76142583 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | USDC/NOCK | 3000 | 572,289 | 106.424494 | 76142583 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 569,174 | 0.401441 | 76142583 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | ELSA/USDC | 100 | 562,182 | 0.083719 | 76142583 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 533,031 | 0.798997 | 76142583 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 531,662 | 4,246,990.659542 | 76142583 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 510,185 | 1.000931 | 76142583 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | CRV/cbBTC | 3000 | 496,550 | 0.000003 | 76142583 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 468,075 | 0.026569 | 76142583 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 463,113 | 3,883.409161 | 76142583 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 447,310 | 1,572.982729 | 76142583 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4043 | 426,720 | 612,216.383455 | 76142583 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 413,824 | 346.048642 | 76142583 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 396,178 | 1.976966 | 76142583 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 8 | 383,427 | 1.000996 | 76142583 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 372,576 | 1,576.423891 | 76142583 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 369,882 | 0.000008 | 76142583 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 319,733 | 0.042509 | 76142583 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 310,192 | 0.313373 | 76142583 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,379 | 1.351535 | 76142583 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 287,525 | 0.032043 | 76142583 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | EURC/USDC | 500 | 285,656 | 1.070275 | 76142583 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | WETH/SPX | 10000 | 284,556 | 5,770.183528 | 76142583 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/AERO | 10000 | 279,848 | 3,890.008016 | 76142583 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 34413 ; routes examinées : 273567606 ; candidats optimisés : 105205 ; net attendu > 0 : 0 ; dernier cycle 2816.2 ms
- Rejets (moteur) : {'spread_below_threshold': 267000943, 'liquidity_below_min': 3675823, 'negative_expected_net': 105205, 'cycle_budget_exhausted': 22009, 'unquotable': 418, 'borrow_bound_too_small': 416}
- Enregistrements de la session : 3109 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 3109} ; motifs de rejet : {'negative_expected_net': 3109}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 76116648 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000635 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.85 |
| 76116648 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000635 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.85 |
| 76116649 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000635 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.85 |
| 76116650 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000635 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.85 |
| 76116650 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000635 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.85 |
| 76116651 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000635 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.85 |
| 76116674 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000635 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.85 |
| 76116676 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000635 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.85 |
| 76116675 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000635 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.85 |
| 76116678 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000635 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.85 |

## Fiabilité et décision
- Observations ghost : 9434 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
