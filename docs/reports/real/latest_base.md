# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-21T23:51:01+00:00 ; durée 64.06 min ; blocs 73514179 → 73533389 (3469 vus)

## Connexion
- Requêtes RPC : 34218 ; erreurs : 0 ; latence p50/p95 : 456.5/1,664.6 ms
- Rafraîchissements d'état : 3469 ; âge des données au dernier bloc : 8.52 s ; changements de frais LP observés (pools à frais dynamiques) : 1108
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 3453 ; cycles déclenchés par événement : 1473 ; avance médiane sur le rafraîchissement multicall : 376 ms
- Gaz : base fee 0.005001 gwei ; prix ETH (pool le plus profond) : 1,482.72 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 378 pools, 220 jetons, 11678 routes
- Par DEX : uniswap_v3 115, aerodrome 146, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3477 (énumérés 225, par paires 0), mesurés 380, sous le plancher de 10000.0 $ : 2 → gardés 378 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1488.617742, 'cbBTC': 45085.555895, 'AERO': 0.386628}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,208,438 | 1,482.857180 | 73533415 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,760,381 | 0.033011 | 73533415 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,003,037 | 50.636517 | 73533415 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,273,388 | 0.032945 | 73533415 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,601,097 | 1,486.583273 | 73533415 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,535,674 | 0.000022 | 73533415 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,603,333 | 1,487.213573 | 73533415 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,537,819 | 0.033016 | 73533415 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,417,009 | 2.593654 | 73533415 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,360,114 | 1.000003 | 73533415 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,151,500 | 44,430.494412 | 73533415 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 231 | 1,755,935 | 1,486.972972 | 73533415 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,649,765 | 0.000022 | 73533415 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,320,551 | 1,276,667.634140 | 73533415 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,266,898 | 50.553691 | 73533415 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,247,913 | 0.032947 | 73533415 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,232,833 | 0.034398 | 73533415 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,092,108 | 0.868400 | 73533415 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | USDC/SEND | 3000 | 1,053,163 | 87.608988 | 73533415 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,051,883 | 1,482.815018 | 73533415 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,017,252 | 18.167983 | 73533415 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 978,993 | 0.000000 | 73533415 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 946,096 | 0.005673 | 73533415 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 532 | 907,745 | 0.000022 | 73533415 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 875,707 | 485.013761 | 73533415 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 819,634 | 3,841.966071 | 73533415 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 783,090 | 0.000000 | 73533415 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 768,666 | 32,256,359.242995 | 73533415 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 766,799 | 14,693.724619 | 73533415 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 753,957 | 24.808220 | 73533415 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | XDP/USDC | 100 | 690,803 | 0.013282 | 73533415 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 666,092 | 589,230.621936 | 73533415 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 655,570 | 0.000022 | 73533415 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | QUID/USDC | 100 | 645,192 | 0.037487 | 73533415 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 620,646 | 24,293,690.274060 | 73533415 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 613,290 | 0.097952 | 73533415 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/MORPHO | 3000 | 609,584 | 926.013970 | 73533415 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 596,104 | 0.001695 | 73533415 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 588,690 | 100.577270 | 73533415 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | CRV/cbBTC | 3000 | 565,508 | 0.000003 | 73533415 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 541,449 | 0.359640 | 73533415 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 522,749 | 1.001383 | 73533415 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 501,800 | 0.798532 | 73533415 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 491,239 | 4,397,505.733513 | 73533415 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 449,273 | 3,814.343486 | 73533415 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 446,984 | 0.024809 | 73533415 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 413,141 | 1,486.532940 | 73533415 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 410,770 | 589,231.421879 | 73533415 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 371,323 | 343.720364 | 73533415 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 8 | 370,144 | 1.001397 | 73533415 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 366,683 | 1,482.598101 | 73533415 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 342,818 | 0.000009 | 73533415 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 317,378 | 0.033012 | 73533415 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | AWE/USDC | 3000 | 315,317 | 0.041343 | 73533415 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,360 | 1.358980 | 73533415 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/MORPHO | 10000 | 294,834 | 0.626068 | 73533415 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | WETH/SPX | 10000 | 289,879 | 5,969.993598 | 73533415 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 281,821 | 3,106,917.400659 | 73533415 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | EURC/USDC | 500 | 274,214 | 1.070271 | 73533415 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| uniswap_v3 | WETH/AERO | 10000 | 267,275 | 3,824.423307 | 73533415 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 4941 ; routes examinées : 57700998 ; candidats optimisés : 21615 ; net attendu > 0 : 0 ; dernier cycle 208.1 ms
- Rejets (moteur) : {'spread_below_threshold': 56070990, 'liquidity_below_min': 1114801, 'unquotable': 108702, 'negative_expected_net': 21615, 'borrow_bound_too_small': 4977}
- Enregistrements de la session : 2589 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 2589} ; motifs de rejet : {'negative_expected_net': 2589}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 73526996 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.008662 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -1.72 |
| 73526996 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.008662 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -1.72 |
| 73526997 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.008662 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -1.72 |
| 73526993 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.008662 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -1.72 |
| 73526993 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.008662 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -1.72 |
| 73526994 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.008662 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -1.72 |
| 73526995 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.008662 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -1.72 |
| 73526993 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 12.488769 USDC | 0.000915 USDC | 0.000000 USDC | 0.003127 USDC | -0.0020 | -1.77 |
| 73526993 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 12.488769 USDC | 0.000915 USDC | 0.000000 USDC | 0.003127 USDC | -0.0020 | -1.77 |
| 73526994 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 12.488769 USDC | 0.000915 USDC | 0.000000 USDC | 0.003127 USDC | -0.0020 | -1.77 |

## Fiabilité et décision
- Observations ghost : 9372 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
