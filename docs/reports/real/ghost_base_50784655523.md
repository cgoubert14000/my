# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-21T14:25:13+00:00 ; durée 197.29 min ; blocs 73304477 → 73363670 (14000 vus)

## Connexion
- Requêtes RPC : 133560 ; erreurs : 0 ; latence p50/p95 : 398.4/1,042.4 ms
- Rafraîchissements d'état : 14001 ; âge des données au dernier bloc : 4.08 s ; changements de frais LP observés (pools à frais dynamiques) : 6346
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 16103 ; cycles déclenchés par événement : 6439 ; avance médiane sur le rafraîchissement multicall : 304 ms
- Gaz : base fee 0.005367 gwei ; prix ETH (pool le plus profond) : 1,484.22 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 220 jetons, 11762 routes
- Par DEX : uniswap_v3 117, aerodrome 146, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3476 (énumérés 225, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1487.459317, 'cbBTC': 45127.548934, 'AERO': 0.395591}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,233,805 | 1,484.219562 | 73363670 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,767,100 | 0.032909 | 73363670 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,069,974 | 49.783105 | 73363670 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,298,620 | 0.032967 | 73363670 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,613,008 | 1,481.716433 | 73363670 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,451,041 | 0.000022 | 73363670 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,614,097 | 1,482.398005 | 73363670 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,544,672 | 0.032919 | 73363670 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,461,505 | 2.534827 | 73363670 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,369,716 | 1.000003 | 73363670 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,149,338 | 44,609.798678 | 73363670 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 425 | 1,756,839 | 1,481.805688 | 73363670 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,607,999 | 0.000022 | 73363670 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,356,849 | 0.868905 | 73363670 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,320,330 | 1,279,671.162473 | 73363670 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,268,060 | 49.732777 | 73363670 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2510 | 1,250,602 | 0.032974 | 73363670 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,244,400 | 0.033498 | 73363670 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,053,216 | 87.600126 | 73363670 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,052,357 | 1,484.915731 | 73363670 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,007,247 | 18.680134 | 73363670 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 987,795 | 0.000000 | 73363670 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 924,181 | 0.005492 | 73363670 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 919,185 | 0.000022 | 73363670 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 877,485 | 483.006246 | 73363670 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 830,370 | 3,758.220781 | 73363670 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 790,925 | 0.000000 | 73363670 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 771,663 | 32,018,580.530351 | 73363670 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 770,259 | 14,653.174504 | 73363670 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4545 | 762,902 | 24.381651 | 73363670 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | XDP/USDC | 100 | 674,038 | 0.012668 | 73363670 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 666,679 | 589,423.845187 | 73363670 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 658,863 | 0.000022 | 73363670 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | QUID/USDC | 100 | 646,636 | 0.037631 | 73363670 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 620,307 | 24,357,796.583310 | 73363670 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 616,388 | 0.098890 | 73363670 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/MORPHO | 3000 | 611,506 | 920.950274 | 73363670 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 596,887 | 97.833754 | 73363670 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 596,475 | 0.001683 | 73363670 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 560,111 | 0.000003 | 73363670 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 553,341 | 0.375719 | 73363670 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 543,114 | 1.001267 | 73363670 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 502,322 | 0.798482 | 73363670 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 490,558 | 4,418,545.164431 | 73363670 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 454,682 | 3,757.429803 | 73363670 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 450,222 | 0.025072 | 73363670 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 413,724 | 1,481.719408 | 73363670 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 411,110 | 588,745.221175 | 73363670 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 372,814 | 341.667663 | 73363670 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 11 | 370,479 | 1.001331 | 73363670 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 366,868 | 1,484.597639 | 73363670 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 346,185 | 0.000009 | 73363670 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 319,409 | 0.032911 | 73363670 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | AWE/USDC | 3000 | 313,169 | 0.040781 | 73363670 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,438 | 1.358363 | 73363670 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/MORPHO | 10000 | 296,562 | 0.619676 | 73363670 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| uniswap_v3 | WETH/cbZEC | 10000 | 296,530 | 2.314692 | 73363670 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | WETH/SPX | 10000 | 288,955 | 6,020.342452 | 73363670 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 283,965 | 3,065,973.331773 | 73363670 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/AERO | 10000 | 272,935 | 3,763.279937 | 73363670 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 20439 ; routes examinées : 240403518 ; candidats optimisés : 111510 ; net attendu > 0 : 0 ; dernier cycle 400.2 ms
- Rejets (moteur) : {'spread_below_threshold': 233907257, 'liquidity_below_min': 3188445, 'unquotable': 258434, 'borrow_bound_too_small': 211994, 'negative_expected_net': 111510, 'cycle_budget_exhausted': 92}
- Enregistrements de la session : 45474 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 45474} ; motifs de rejet : {'negative_expected_net': 45474}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 73341359 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341360 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341360 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341356 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341357 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341359 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341358 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341325 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341326 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341327 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |

## Fiabilité et décision
- Observations ghost : 9369 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
