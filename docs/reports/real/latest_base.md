# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-27T11:27:43+00:00 ; durée 234.09 min ; blocs 75832184 → 75902423 (21897 vus)

## Connexion
- Requêtes RPC : 179682 ; erreurs : 0 ; latence p50/p95 : 202.9/1,071.1 ms
- Rafraîchissements d'état : 21897 ; âge des données au dernier bloc : 3.48 s ; changements de frais LP observés (pools à frais dynamiques) : 4640
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 19590 ; cycles déclenchés par événement : 6367 ; avance médiane sur le rafraîchissement multicall : 192 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,593.29 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 374 pools, 217 jetons, 11654 routes
- Par DEX : uniswap_v3 115, aerodrome 147, aerodrome_slipstream 77, pancakeswap_v3 25, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 123 (rejetés 2) → 528 jetons ; pools candidats 3464 (énumérés 222, par paires 0), mesurés 376, sous le plancher de 10000.0 $ : 2 → gardés 374 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1584.241361, 'cbBTC': 49470.642549, 'AERO': 0.405466}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,600,084 | 1,593.293247 | 75902423 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,748,912 | 0.032016 | 75902423 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,695,924 | 48.414235 | 75902423 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,666,734 | 0.032077 | 75902423 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,991,348 | 1,592.228220 | 75902423 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,583,270 | 0.000020 | 75902423 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,776,099 | 1,591.583404 | 75902423 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,694,023 | 0.032008 | 75902423 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,623,034 | 0.997178 | 75902423 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,466,246 | 2.441758 | 75902423 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,177,218 | 50,084.384472 | 75902423 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 138 | 1,884,369 | 1,591.722034 | 75902423 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,771,563 | 0.000020 | 75902423 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,361,632 | 0.030582 | 75902423 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,039 | 0.863662 | 75902423 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,352,455 | 0.032058 | 75902423 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,342,630 | 1,426,087.245365 | 75902423 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,282,175 | 48.350747 | 75902423 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,143,263 | 0.000000 | 75902423 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,091,223 | 1,592.453879 | 75902423 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,050,656 | 16.641806 | 75902423 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,048,761 | 88.345958 | 75902423 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 412 | 1,006,120 | 0.000020 | 75902423 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 964,223 | 0.005338 | 75902423 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 937,750 | 483.993592 | 75902423 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 876,002 | 3,876.273823 | 75902423 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 860,650 | 0.000000 | 75902423 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 845,017 | 30,246,740.677309 | 75902423 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 840,166 | 15,093.967195 | 75902423 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4525 | 808,675 | 22.573036 | 75902423 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 730,619 | 0.000020 | 75902423 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 709,736 | 604,561.425448 | 75902423 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 684,361 | 23,403,386.496896 | 75902423 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 673,754 | 1,017.411432 | 75902423 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 645,689 | 0.037490 | 75902423 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 641,041 | 0.001597 | 75902423 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 626,525 | 0.011026 | 75902423 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | USDC/NOCK | 3000 | 572,658 | 106.287574 | 75902423 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 563,272 | 0.084022 | 75902423 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | TIG/USDC | 10000 | 561,906 | 0.391284 | 75902423 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 545,333 | 0.000003 | 75902423 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 539,281 | 0.798260 | 75902423 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 533,213 | 4,316,987.294038 | 75902423 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 515,449 | 1.000747 | 75902423 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 475,560 | 0.027197 | 75902423 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 469,417 | 3,869.928001 | 75902423 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 456,846 | 1,592.317472 | 75902423 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4046 | 435,876 | 608,489.471108 | 75902423 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 420,409 | 340.952619 | 75902423 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 400,891 | 1.961488 | 75902423 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 8 | 383,968 | 1.000722 | 75902423 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 375,051 | 0.000008 | 75902423 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | WETH/USDC | 3000 | 374,673 | 1,596.487500 | 75902424 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome | AWE/USDC | 3000 | 322,613 | 0.043278 | 75902423 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 317,041 | 0.320515 | 75902423 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,385 | 1.351521 | 75902423 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 290,978 | 0.032016 | 75902423 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | WETH/USDC | 100 | 290,780 | 1,591.726307 | 75902423 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| uniswap_v3 | USDC/REPPO | 3000 | 286,805 | 55.214420 | 75902423 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| uniswap_v3 | WETH/AERO | 10000 | 284,196 | 3,873.640969 | 75902423 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 28263 ; routes examinées : 329377002 ; candidats optimisés : 219620 ; net attendu > 0 : 0 ; dernier cycle 1201.9 ms
- Rejets (moteur) : {'spread_below_threshold': 320274232, 'liquidity_below_min': 5377053, 'negative_expected_net': 219620, 'cycle_budget_exhausted': 28347, 'unquotable': 3190, 'borrow_bound_too_small': 2978}
- Enregistrements de la session : 16654 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 16654} ; motifs de rejet : {'negative_expected_net': 16654}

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
