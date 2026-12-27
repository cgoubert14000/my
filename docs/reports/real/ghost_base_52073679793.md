# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-27T09:34:57+00:00 ; durée 121.33 min ; blocs 75832184 → 75868592 (11440 vus)

## Connexion
- Requêtes RPC : 90878 ; erreurs : 0 ; latence p50/p95 : 170.9/964.7 ms
- Rafraîchissements d'état : 11440 ; âge des données au dernier bloc : 3.48 s ; changements de frais LP observés (pools à frais dynamiques) : 2492
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 10889 ; cycles déclenchés par événement : 3547 ; avance médiane sur le rafraîchissement multicall : 193 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,597.27 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 374 pools, 217 jetons, 11654 routes
- Par DEX : uniswap_v3 115, aerodrome 147, aerodrome_slipstream 77, pancakeswap_v3 25, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 123 (rejetés 2) → 528 jetons ; pools candidats 3464 (énumérés 222, par paires 0), mesurés 376, sous le plancher de 10000.0 $ : 2 → gardés 374 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1584.241361, 'cbBTC': 49470.642549, 'AERO': 0.405466}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,494,548 | 1,597.271761 | 75868594 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,791,116 | 0.032061 | 75868594 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,744,830 | 48.043763 | 75868594 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,680,681 | 0.032092 | 75868594 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 5,000,565 | 1,593.331924 | 75868594 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,583,157 | 0.000020 | 75868594 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,782,623 | 1,592.644594 | 75868594 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,697,927 | 0.032059 | 75868594 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,623,221 | 0.997696 | 75868594 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,470,615 | 2.434502 | 75868594 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,186,447 | 49,921.572854 | 75868594 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 286 | 1,888,464 | 1,593.039613 | 75868594 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,779,026 | 0.000020 | 75868594 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,366,778 | 0.030083 | 75868594 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,354,552 | 0.032069 | 75868594 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,330,211 | 1,460,103.955329 | 75868594 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,287,283 | 48.149285 | 75868594 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,098,937 | 0.000000 | 75868594 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,096,907 | 0.863662 | 75868594 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v2 | WETH/USDC | 3000 | 1,092,582 | 1,596.824052 | 75868594 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,052,866 | 16.548358 | 75868594 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,048,699 | 88.356373 | 75868594 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,007,037 | 0.000020 | 75868594 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 968,770 | 0.005352 | 75868594 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 940,158 | 483.851792 | 75868594 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 878,378 | 3,887.937046 | 75868594 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 863,953 | 0.000000 | 75868594 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 846,375 | 30,318,815.571497 | 75868594 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 841,702 | 15,064.103882 | 75868594 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4505 | 805,556 | 22.696276 | 75868594 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 732,187 | 0.000020 | 75868594 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 711,812 | 603,776.815809 | 75868594 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 686,070 | 23,403,386.496896 | 75868594 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 674,663 | 1,019.166064 | 75868594 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 642,370 | 0.037166 | 75868594 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 642,324 | 0.001600 | 75868594 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 626,007 | 0.011009 | 75868594 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | USDC/NOCK | 3000 | 577,060 | 104.671829 | 75868594 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 569,435 | 0.401894 | 75868594 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | ELSA/USDC | 100 | 563,104 | 0.083983 | 75868594 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 555,550 | 0.000003 | 75868594 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 540,626 | 0.798265 | 75868594 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 534,533 | 4,317,161.580977 | 75868594 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 512,890 | 1.000744 | 75868594 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 475,755 | 0.027214 | 75868594 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 470,701 | 3,877.159586 | 75868594 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 457,790 | 1,593.293374 | 75868594 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 437,234 | 607,408.016038 | 75868594 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 421,476 | 340.918196 | 75868594 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 402,497 | 1.953783 | 75868594 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 11 | 383,964 | 1.000711 | 75868594 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 375,684 | 0.000008 | 75868594 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | WETH/USDC | 3000 | 375,140 | 1,597.714772 | 75868594 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome | AWE/USDC | 3000 | 323,597 | 0.043542 | 75868594 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 318,400 | 0.322514 | 75868594 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,385 | 1.351521 | 75868594 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 291,376 | 0.032061 | 75868594 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | WETH/USDC | 100 | 289,373 | 1,592.606152 | 75868594 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| uniswap_v3 | WETH/DEGEN | 3000 | 286,238 | 3,481,886.580208 | 75868594 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 285,815 | 55.630456 | 75868594 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |

## Recherche d'opportunités
- Cycles : 14984 ; routes examinées : 174623536 ; candidats optimisés : 89008 ; net attendu > 0 : 0 ; dernier cycle 1632.2 ms
- Rejets (moteur) : {'spread_below_threshold': 170257917, 'liquidity_below_min': 2257974, 'negative_expected_net': 89008, 'cycle_budget_exhausted': 13963, 'unquotable': 286, 'borrow_bound_too_small': 26}
- Enregistrements de la session : 2274 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 2274} ; motifs de rejet : {'negative_expected_net': 2274}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 75832803 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→USDC | 13.429105 USDC | 0.000938 USDC | 0.000000 USDC | 0.003558 USDC | -0.0024 | -1.95 |
| 75832804 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→USDC | 13.429105 USDC | 0.000938 USDC | 0.000000 USDC | 0.003558 USDC | -0.0024 | -1.95 |
| 75832805 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→USDC | 13.429105 USDC | 0.000938 USDC | 0.000000 USDC | 0.003558 USDC | -0.0024 | -1.95 |
| 75832803 | WETH→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH | 0.008647 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0024 | -1.91 |
| 75832804 | WETH→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH | 0.008647 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0024 | -1.91 |
| 75832805 | WETH→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH | 0.008647 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0024 | -1.91 |
| 75832806 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→USDC | 13.429105 USDC | 0.000938 USDC | 0.000000 USDC | 0.003561 USDC | -0.0024 | -1.95 |
| 75832807 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→USDC | 13.429105 USDC | 0.000938 USDC | 0.000000 USDC | 0.003561 USDC | -0.0024 | -1.95 |
| 75832807 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→USDC | 13.429105 USDC | 0.000938 USDC | 0.000000 USDC | 0.003561 USDC | -0.0024 | -1.95 |
| 75832806 | WETH→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH | 0.008647 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0024 | -1.92 |

## Fiabilité et décision
- Observations ghost : 9434 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
