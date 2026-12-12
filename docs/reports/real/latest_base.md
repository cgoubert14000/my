# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-12T15:17:58+00:00 ; durée 246.29 min ; blocs 69417593 → 69491497 (17606 vus)

## Connexion
- Requêtes RPC : 155744 ; erreurs : 45 ; latence p50/p95 : 432.9/1,221.9 ms
- Rafraîchissements d'état : 17606 ; âge des données au dernier bloc : 3.72 s ; changements de frais LP observés (pools à frais dynamiques) : 4974
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 16285 ; cycles déclenchés par événement : 7288 ; avance médiane sur le rafraîchissement multicall : 258 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,472.00 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 377 pools, 227 jetons, 10762 routes
- Par DEX : uniswap_v3 110, aerodrome 154, aerodrome_slipstream 77, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3504 (énumérés 229, par paires 0), mesurés 379, sous le plancher de 10000.0 $ : 2 → gardés 377 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1464.848664, 'cbBTC': 47728.939191, 'AERO': 0.338865}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,508,844 | 1,471.998312 | 69491497 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,879,840 | 0.030632 | 69491497 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,119,684 | 66.562777 | 69491497 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,082,028 | 0.030690 | 69491497 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,614,771 | 0.000021 | 69491497 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,278,120 | 1,473.062239 | 69491497 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,017,877 | 0.030637 | 69491497 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,553,720 | 1,472.472944 | 69491497 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,528,418 | 0.998758 | 69491497 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,369,671 | 2.944224 | 69491497 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,188,593 | 42,320.012576 | 69491497 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 162 | 1,760,698 | 1,472.528914 | 69491497 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,643,828 | 0.000021 | 69491497 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,354,227 | 1,196,468.373396 | 69491497 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,352,602 | 0.030675 | 69491497 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,105,017 | 14.577938 | 69491497 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,098,644 | 0.861081 | 69491497 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,097,951 | 66.116234 | 69491497 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,070,624 | 0.045237 | 69491497 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,067,353 | 0.000000 | 69491497 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,047,687 | 1,471.722995 | 69491497 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,041,326 | 89.611898 | 69491497 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 969,776 | 0.000021 | 69491497 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 903,646 | 0.005380 | 69491497 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 878,118 | 462.681483 | 69491497 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 821,216 | 4,335.966711 | 69491497 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 808,518 | 15,108.028785 | 69491497 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 759,701 | 32,575,940.452853 | 69491497 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 737,527 | 0.000000 | 69491497 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 705,959 | 0.000021 | 69491497 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 681,100 | 75.136256 | 69491497 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 673,995 | 556,277.206348 | 69491497 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 669,204 | 22,092,696.530693 | 69491497 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 663,779 | 0.114636 | 69491497 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4515 | 641,815 | 29.885228 | 69491497 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | QUID/USDC | 100 | 632,645 | 0.036308 | 69491497 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 616,773 | 0.001586 | 69491497 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 587,559 | 0.009744 | 69491497 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 521,038 | 1,151.243840 | 69491497 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 497,202 | 0.801661 | 69491497 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 494,888 | 4,263,650.509440 | 69491497 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 481,083 | 0.284077 | 69491497 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 480,955 | 0.000003 | 69491497 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome_slipstream | USDC/USDT | 11 | 465,140 | 1.001305 | 69491497 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 456,516 | 1,477.001814 | 69491497 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 443,071 | 0.024590 | 69491497 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 437,248 | 1,472.518723 | 69491497 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 428,000 | 4,318.368692 | 69491497 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4040 | 419,367 | 558,807.115845 | 69491497 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 372,220 | 1.989108 | 69491497 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 346,838 | 385.054941 | 69491497 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 344,427 | 0.000007 | 69491497 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 310,288 | 0.040034 | 69491497 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 301,150 | 1.360992 | 69491497 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 296,386 | 1.001365 | 69491497 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 291,673 | 6,229.976010 | 69491497 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 284,629 | 2,965,037.741350 | 69491497 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2706 | 264,748 | 66.589079 | 69491497 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,767 | 31.270471 | 69491497 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,893 | 0.701174 | 69491497 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 24893 ; routes examinées : 267898466 ; candidats optimisés : 137833 ; net attendu > 0 : 4 ; dernier cycle 1449.7 ms
- Rejets (moteur) : {'spread_below_threshold': 261544172, 'liquidity_below_min': 3773537, 'negative_expected_net': 137829, 'borrow_bound_too_small': 25495, 'unquotable': 13244, 'cycle_budget_exhausted': 2174}
- Enregistrements de la session : 27634 ; net attendu > 0 : 4 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 27634} ; motifs de rejet : {'below_safety_margin': 4, 'negative_expected_net': 27630, 'p_lower_below_threshold': 4}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 69427962 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.106284 WETH | 0.000008 WETH | 0.000000 WETH | 0.000002 WETH | 0.000005 WETH (0.0071 €) | — | 0.50 | 0.126 (n=407) | REJECTED | below_safety_margin(5276808967209<21256816511799), p_lower_below_threshold(0.13<0.75) |
| 69427962 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 155.595850 USDC | 0.011014 USDC | 0.000000 USDC | 0.003290 USDC | 0.007724 USDC (0.0071 €) | — | 0.50 | 0.126 (n=407) | REJECTED | below_safety_margin(7724<31119), p_lower_below_threshold(0.13<0.75) |
| 69427962 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.054490 WETH | 0.000006 WETH | 0.000000 WETH | 0.000002 WETH | 0.000004 WETH (0.0048 €) | — | 0.65 | 0.126 (n=407) | REJECTED | below_safety_margin(3534178842084<10897973126627), p_lower_below_threshold(0.13<0.75) |
| 69427962 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 79.804937 USDC | 0.008463 USDC | 0.000000 USDC | 0.003290 USDC | 0.005173 USDC (0.0048 €) | — | 0.65 | 0.126 (n=407) | REJECTED | below_safety_margin(5173<15960), p_lower_below_threshold(0.13<0.75) |

## Fiabilité et décision
- Observations ghost : 9250 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
