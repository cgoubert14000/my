# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-21T10:23:03+00:00 ; durée 327.2 min ; blocs 73192851 → 73290999 (18205 vus)

## Connexion
- Requêtes RPC : 211553 ; erreurs : 40 ; latence p50/p95 : 223.3/1,117.0 ms
- Rafraîchissements d'état : 18205 ; âge des données au dernier bloc : 8.71 s ; changements de frais LP observés (pools à frais dynamiques) : 8909
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 6452 ; cycles déclenchés par événement : 2559 ; avance médiane sur le rafraîchissement multicall : 181 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,492.90 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 384 pools, 222 jetons, 12068 routes
- Par DEX : uniswap_v3 117, aerodrome 148, aerodrome_slipstream 83, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 125 (rejetés 2) → 530 jetons ; pools candidats 3477 (énumérés 228, par paires 0), mesurés 386, sous le plancher de 10000.0 $ : 2 → gardés 384 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1505.810805, 'cbBTC': 45604.934683, 'AERO': 0.39972}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,407,905 | 1,492.899476 | 73291029 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,765,142 | 0.033025 | 73291029 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,119,159 | 49.673539 | 73291029 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,336,037 | 0.032985 | 73291029 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,620,187 | 1,492.080552 | 73291029 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,447,974 | 0.000022 | 73291029 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,606,852 | 1,492.404384 | 73291029 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,552,230 | 0.033012 | 73291029 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,469,475 | 2.520611 | 73291029 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,375,172 | 1.000003 | 73291029 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,163,032 | 44,563.413137 | 73291029 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,769,361 | 1,492.400851 | 73291029 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,608,736 | 0.000022 | 73291029 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,360,444 | 0.867625 | 73291029 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,327,479 | 1,280,776.619985 | 73291029 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,278,404 | 49.706494 | 73291029 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,254,586 | 0.032981 | 73291029 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,249,671 | 0.033114 | 73291029 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,055,411 | 1,492.926507 | 73291029 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,053,577 | 87.540120 | 73291029 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,015,840 | 18.238353 | 73291029 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 995,037 | 0.000000 | 73291029 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 448 | 921,094 | 0.000022 | 73291029 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 913,819 | 0.005402 | 73291029 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 883,662 | 480.718444 | 73291029 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 834,436 | 3,758.507839 | 73291029 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 798,519 | 0.000000 | 73291029 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | USDC/SAPIEN | 4830 | 783,111 | 23.497929 | 73291029 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 776,407 | 31,977,619.588665 | 73291029 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 774,700 | 14,550.379269 | 73291029 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | XDP/USDC | 100 | 671,149 | 0.012565 | 73291029 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 670,013 | 590,916.601015 | 73291029 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 660,301 | 0.000022 | 73291029 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/TOSHI | 10000 | 623,540 | 24,384,087.181248 | 73291029 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 619,985 | 0.099986 | 73291029 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | USDC/NOCK | 3000 | 618,279 | 91.180905 | 73291029 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 617,258 | 0.034871 | 73291029 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/MORPHO | 3000 | 616,235 | 909.709782 | 73291029 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 598,801 | 0.001689 | 73291029 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 564,321 | 0.000003 | 73291029 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 558,717 | 0.383015 | 73291029 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 543,337 | 1.001143 | 73291029 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 505,260 | 0.798482 | 73291029 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 494,466 | 4,399,924.691027 | 73291029 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 457,293 | 3,759.595720 | 73291029 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 450,862 | 0.025125 | 73291029 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 415,845 | 1,492.080600 | 73291029 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4040 | 412,963 | 587,391.333832 | 73291029 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 374,661 | 339.509676 | 73291029 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 8 | 370,517 | 1.001173 | 73291029 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 367,971 | 1,494.924648 | 73291029 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 347,237 | 0.000009 | 73291029 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 310,616 | 0.040119 | 73291029 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | WETH/cbZEC | 10000 | 307,434 | 2.324070 | 73291029 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/MORPHO | 10000 | 301,224 | 0.610679 | 73291029 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,493 | 1.357931 | 73291029 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 288,329 | 6,117.440778 | 73291029 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 284,726 | 3,084,739.573687 | 73291029 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 276,387 | 0.033026 | 73291029 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | WETH/AERO | 10000 | 274,480 | 3,763.279937 | 73291029 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 20763 ; routes examinées : 250567884 ; candidats optimisés : 133075 ; net attendu > 0 : 0 ; dernier cycle 272.3 ms
- Rejets (moteur) : {'spread_below_threshold': 244624734, 'liquidity_below_min': 3274607, 'borrow_bound_too_small': 478759, 'negative_expected_net': 133075, 'cycle_budget_exhausted': 380}
- Enregistrements de la session : 35467 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 35467} ; motifs de rejet : {'negative_expected_net': 35467}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 73261802 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.000149 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0013 | -2.01 |
| 73261802 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.005831 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0013 | -1.57 |
| 73287072 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 16.350664 USDC | 0.001727 USDC | 0.000000 USDC | 0.003392 USDC | -0.0015 | -1.02 |
| 73287072 | WETH→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.011182 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0015 | -1.00 |
| 73287197 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 16.077072 USDC | 0.001442 USDC | 0.000000 USDC | 0.003164 USDC | -0.0016 | -1.07 |
| 73287198 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 16.077072 USDC | 0.001442 USDC | 0.000000 USDC | 0.003164 USDC | -0.0016 | -1.07 |
| 73287197 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.010978 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0016 | -1.05 |
| 73287198 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.010978 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0016 | -1.05 |
| 73287200 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 15.507607 USDC | 0.001405 USDC | 0.000000 USDC | 0.003164 USDC | -0.0016 | -1.13 |
| 73287200 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.010570 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0016 | -1.11 |

## Fiabilité et décision
- Observations ghost : 9369 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
