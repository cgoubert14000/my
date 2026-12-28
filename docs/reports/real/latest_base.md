# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-28T00:11:43+00:00 ; durée 259.46 min ; blocs 76053778 → 76131623 (21650 vus)

## Connexion
- Requêtes RPC : 185092 ; erreurs : 0 ; latence p50/p95 : 116.3/1,374.9 ms
- Rafraîchissements d'état : 21650 ; âge des données au dernier bloc : 4.31 s ; changements de frais LP observés (pools à frais dynamiques) : 7340
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 22038 ; cycles déclenchés par événement : 8212 ; avance médiane sur le rafraîchissement multicall : 119 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,574.63 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 376 pools, 218 jetons, 11778 routes
- Par DEX : uniswap_v3 116, aerodrome 148, aerodrome_slipstream 77, pancakeswap_v3 25, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3473 (énumérés 223, par paires 0), mesurés 378, sous le plancher de 10000.0 $ : 2 → gardés 376 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1607.575579, 'cbBTC': 50187.120856, 'AERO': 0.417726}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,286,137 | 1,574.625863 | 76131621 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,762,521 | 0.032065 | 76131621 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,560,305 | 48.998114 | 76131621 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,639,403 | 0.031994 | 76131621 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,947,363 | 1,573.911177 | 76131621 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,651,602 | 0.000020 | 76131621 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,752,411 | 1,573.459985 | 76131621 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,660,860 | 0.032055 | 76131621 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 225 | 2,589,753 | 0.996845 | 76131621 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,449,589 | 2.475075 | 76131621 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,101,351 | 52,513.659999 | 76131621 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 208 | 1,866,955 | 1,573.396028 | 76131621 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,763,621 | 0.000020 | 76131621 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,398,183 | 1,284,381.161764 | 76131621 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,347,577 | 0.031264 | 76131621 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,335,252 | 0.032009 | 76131621 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,267,085 | 49.086491 | 76131621 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,151,119 | 0.000000 | 76131621 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,084,890 | 1,574.512728 | 76131621 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,051,437 | 16.609145 | 76131621 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,048,594 | 88.374064 | 76131621 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 472 | 994,837 | 0.000020 | 76131621 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 941,853 | 0.005263 | 76131621 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 925,795 | 486.084245 | 76131621 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 897,749 | 0.863460 | 76131621 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/AERO | 3000 | 862,719 | 3,897.606152 | 76131621 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 844,926 | 0.000000 | 76131621 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 844,849 | 29,430,632.660946 | 76131621 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 828,076 | 15,185.173015 | 76131621 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4545 | 772,795 | 24.071023 | 76131621 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 721,790 | 0.000020 | 76131621 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 696,688 | 617,170.725723 | 76131621 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 675,843 | 23,466,033.280471 | 76131621 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 662,358 | 1,024.180807 | 76131621 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 645,920 | 0.037511 | 76131621 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 632,677 | 0.001597 | 76131621 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 620,054 | 0.010808 | 76131621 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | TIG/USDC | 10000 | 569,174 | 0.401441 | 76131621 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | USDC/NOCK | 3000 | 566,759 | 108.511636 | 76131621 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 564,101 | 0.084198 | 76131621 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 532,717 | 0.798997 | 76131621 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 532,128 | 4,234,536.773638 | 76131621 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 510,185 | 1.000931 | 76131621 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | CRV/cbBTC | 3000 | 497,335 | 0.000003 | 76131621 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 467,152 | 0.026492 | 76131621 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 463,506 | 3,883.409161 | 76131621 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 447,082 | 1,573.868283 | 76131621 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4049 | 426,003 | 616,308.637090 | 76131621 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 413,638 | 346.048642 | 76131621 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 395,978 | 1.976966 | 76131621 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 11 | 383,426 | 1.000940 | 76131621 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 372,466 | 1,578.246639 | 76131621 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 369,972 | 0.000008 | 76131621 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 320,669 | 0.042758 | 76131621 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 310,250 | 0.313094 | 76131621 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,379 | 1.351535 | 76131621 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 287,228 | 0.032065 | 76131621 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | EURC/USDC | 500 | 285,574 | 1.069775 | 76131621 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | WETH/SPX | 10000 | 284,388 | 5,770.183528 | 76131621 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/REPPO | 3000 | 281,178 | 57.552309 | 76131621 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |

## Recherche d'opportunités
- Cycles : 29861 ; routes examinées : 219954150 ; candidats optimisés : 94973 ; net attendu > 0 : 0 ; dernier cycle 2125.7 ms
- Rejets (moteur) : {'spread_below_threshold': 214555879, 'liquidity_below_min': 3115721, 'negative_expected_net': 94973, 'cycle_budget_exhausted': 20482, 'unquotable': 418, 'borrow_bound_too_small': 416}
- Enregistrements de la session : 3019 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 3019} ; motifs de rejet : {'negative_expected_net': 3019}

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
