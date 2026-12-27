# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-27T17:03:05+00:00 ; durée 185.93 min ; blocs 75947250 → 76003009 (15279 vus)

## Connexion
- Requêtes RPC : 140339 ; erreurs : 0 ; latence p50/p95 : 280.2/1,433.9 ms
- Rafraîchissements d'état : 15279 ; âge des données au dernier bloc : 8.67 s ; changements de frais LP observés (pools à frais dynamiques) : 3800
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 13252 ; cycles déclenchés par événement : 4473 ; avance médiane sur le rafraîchissement multicall : 130 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,596.58 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 374 pools, 217 jetons, 11654 routes
- Par DEX : uniswap_v3 115, aerodrome 147, aerodrome_slipstream 77, pancakeswap_v3 25, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 123 (rejetés 2) → 528 jetons ; pools candidats 3464 (énumérés 222, par paires 0), mesurés 376, sous le plancher de 10000.0 $ : 2 → gardés 374 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1584.126665, 'cbBTC': 49599.996884, 'AERO': 0.412475}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,914,208 | 1,596.583960 | 76003025 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,854,677 | 0.031973 | 76003025 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,620,469 | 49.581927 | 76003025 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,687,501 | 0.031984 | 76003025 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,999,595 | 1,594.107961 | 76003025 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,974,881 | 0.000020 | 76003025 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,783,447 | 1,594.366446 | 76003025 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,701,875 | 0.031963 | 76003025 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,631,839 | 0.997218 | 76003025 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,483,722 | 2.407516 | 76003025 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,156,825 | 51,247.025372 | 76003025 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,887,884 | 1,594.300906 | 76003025 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,775,253 | 0.000020 | 76003025 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,470,866 | 1,193,176.920325 | 76003025 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,208 | 0.862337 | 76003025 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,356,556 | 0.031998 | 76003025 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,349,592 | 0.031068 | 76003025 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,277,312 | 49.563303 | 76003025 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,150,494 | 0.000000 | 76003025 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,092,389 | 1,598.000832 | 76003025 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,059,559 | 16.274763 | 76003025 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,048,565 | 88.379009 | 76003025 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 424 | 1,009,099 | 0.000020 | 76003025 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 970,371 | 0.005365 | 76003025 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 939,588 | 484.224666 | 76003025 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 881,768 | 3,840.017835 | 76003025 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 853,565 | 29,677,654.097110 | 76003025 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 851,698 | 0.000000 | 76003025 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 842,381 | 15,139.940145 | 76003025 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4540 | 808,457 | 22.584141 | 76003025 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 733,015 | 0.000020 | 76003025 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 710,854 | 605,465.990590 | 76003025 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 684,197 | 23,496,617.193031 | 76003025 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 673,738 | 1,018.040361 | 76003025 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 649,011 | 0.037817 | 76003025 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 643,885 | 0.001600 | 76003025 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 614,451 | 0.010622 | 76003025 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | USDC/NOCK | 3000 | 575,534 | 105.227841 | 76003025 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 573,872 | 0.086634 | 76003025 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | TIG/USDC | 10000 | 564,574 | 0.395008 | 76003025 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 543,909 | 4,166,343.410457 | 76003025 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 540,396 | 0.798255 | 76003025 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | USDC/USDT | 100 | 514,554 | 1.000697 | 76003025 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | CRV/cbBTC | 3000 | 513,815 | 0.000003 | 76003025 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 475,179 | 0.027163 | 76003025 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 473,231 | 3,826.254779 | 76003025 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 457,045 | 1,594.056318 | 76003025 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 436,227 | 608,592.639534 | 76003025 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 419,340 | 344.475558 | 76003025 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 401,517 | 1.963145 | 76003025 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 8 | 383,487 | 1.000735 | 76003025 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 377,693 | 0.000008 | 76003025 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | WETH/USDC | 3000 | 375,054 | 1,598.249131 | 76003025 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome | AWE/USDC | 3000 | 322,453 | 0.043235 | 76003025 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 317,551 | 0.320877 | 76003025 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,384 | 1.351532 | 76003025 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 291,907 | 0.031977 | 76003025 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | USDC/MORPHO | 10000 | 290,871 | 0.638473 | 76003025 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| uniswap_v3 | WETH/USDC | 100 | 289,636 | 1,594.404747 | 76003025 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| uniswap_v3 | WETH/AERO | 10000 | 287,919 | 3,826.168294 | 76003025 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 19751 ; routes examinées : 230178154 ; candidats optimisés : 132303 ; net attendu > 0 : 0 ; dernier cycle 2249.8 ms
- Rejets (moteur) : {'spread_below_threshold': 223685120, 'liquidity_below_min': 3848927, 'negative_expected_net': 132303, 'cycle_budget_exhausted': 69850, 'unquotable': 3300, 'borrow_bound_too_small': 786}
- Enregistrements de la session : 21288 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 21288} ; motifs de rejet : {'negative_expected_net': 21288}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 75980750 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 5.086297 USDC | 0.002984 USDC | 0.000000 USDC | 0.004800 USDC | -0.0017 | -3.57 |
| 75980751 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 5.086297 USDC | 0.002984 USDC | 0.000000 USDC | 0.004800 USDC | -0.0017 | -3.57 |
| 75980752 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 5.086297 USDC | 0.002984 USDC | 0.000000 USDC | 0.004800 USDC | -0.0017 | -3.57 |
| 75980753 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 5.086297 USDC | 0.002984 USDC | 0.000000 USDC | 0.004800 USDC | -0.0017 | -3.57 |
| 75980754 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 5.086297 USDC | 0.002984 USDC | 0.000000 USDC | 0.004800 USDC | -0.0017 | -3.57 |
| 75980754 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 5.086297 USDC | 0.002984 USDC | 0.000000 USDC | 0.004800 USDC | -0.0017 | -3.57 |
| 75980716 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 5.086297 USDC | 0.002984 USDC | 0.000000 USDC | 0.004801 USDC | -0.0017 | -3.57 |
| 75980717 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 5.086297 USDC | 0.002984 USDC | 0.000000 USDC | 0.004801 USDC | -0.0017 | -3.57 |
| 75980750 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.003207 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0017 | -3.55 |
| 75980751 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.003207 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0017 | -3.55 |

## Fiabilité et décision
- Observations ghost : 9434 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
