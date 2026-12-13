# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-13T22:03:45+00:00 ; durée 309.77 min ; blocs 69952287 → 70045217 (24234 vus)

## Connexion
- Requêtes RPC : 212016 ; erreurs : 0 ; latence p50/p95 : 266.5/1,190.3 ms
- Rafraîchissements d'état : 24234 ; âge des données au dernier bloc : 6.49 s ; changements de frais LP observés (pools à frais dynamiques) : 5330
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 22770 ; cycles déclenchés par événement : 10015 ; avance médiane sur le rafraîchissement multicall : 282 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,475.96 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 377 pools, 226 jetons, 10634 routes
- Par DEX : uniswap_v3 111, aerodrome 154, aerodrome_slipstream 77, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3505 (énumérés 230, par paires 0), mesurés 379, sous le plancher de 10000.0 $ : 2 → gardés 377 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1466.502995, 'cbBTC': 47629.761914, 'AERO': 0.339859}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,279,863 | 1,475.963053 | 70045236 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,804,239 | 0.030825 | 70045236 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,306,891 | 63.007922 | 70045236 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,079,570 | 0.030817 | 70045236 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,649,260 | 0.000021 | 70045236 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,305,742 | 1,474.977804 | 70045236 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,953,674 | 0.030820 | 70045236 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,541,647 | 1,475.065161 | 70045236 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,519,344 | 0.998751 | 70045236 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,377,966 | 2.919817 | 70045236 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,230,158 | 40,977.079372 | 70045236 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 123 | 1,760,639 | 1,475.020981 | 70045236 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,680,560 | 0.000021 | 70045236 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,360,929 | 1,191,102.663683 | 70045236 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,360,523 | 0.862382 | 70045236 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,304,089 | 0.030798 | 70045236 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,157,243 | 63.336302 | 70045236 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,133,005 | 0.042746 | 70045236 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,086,136 | 15.235847 | 70045236 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,049,191 | 1,475.561962 | 70045236 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,043,320 | 0.000000 | 70045236 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,041,020 | 89.664684 | 70045236 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 968,811 | 0.000021 | 70045236 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 909,460 | 0.005471 | 70045236 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 880,684 | 461.419390 | 70045236 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 808,954 | 14,954.598685 | 70045236 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 805,104 | 4,304.448649 | 70045236 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 759,645 | 32,846,396.938808 | 70045236 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 740,036 | 0.000000 | 70045236 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 705,519 | 0.000021 | 70045236 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 671,355 | 567,768.737882 | 70045236 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| aerodrome | USDC/NOCK | 3000 | 667,269 | 78.283512 | 70045236 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| aerodrome_slipstream | USDC/SAPIEN | 4510 | 656,090 | 29.048600 | 70045236 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/TOSHI | 10000 | 655,294 | 22,988,985.706124 | 70045236 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 655,124 | 0.111612 | 70045236 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 627,940 | 0.035864 | 70045236 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 614,363 | 0.001585 | 70045236 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 602,969 | 0.010196 | 70045236 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 552,338 | 1,120.092662 | 70045236 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 499,233 | 0.799441 | 70045236 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 495,457 | 0.301107 | 70045236 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 491,013 | 4,356,146.392708 | 70045236 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 479,228 | 0.000003 | 70045236 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome_slipstream | USDC/USDT | 8 | 466,801 | 1.001371 | 70045236 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 448,947 | 1,479.644737 | 70045236 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 448,116 | 0.024985 | 70045236 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 436,294 | 1,475.512891 | 70045236 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 430,139 | 4,287.469273 | 70045236 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4040 | 416,062 | 570,674.271529 | 70045236 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 365,875 | 367.118535 | 70045236 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 363,634 | 2.034816 | 70045236 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 342,249 | 0.000007 | 70045236 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 311,686 | 0.040396 | 70045236 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 301,202 | 0.030825 | 70045236 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/MAI (stable) | 3000 | 301,168 | 1.355646 | 70045236 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 293,073 | 6,203.890283 | 70045236 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 284,030 | 2,992,155.765711 | 70045236 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2700 | 272,943 | 63.046593 | 70045236 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/USDC | 100 | 261,477 | 1,475.121174 | 70045236 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/TALNT | 3000 | 257,133 | 31.181701 | 70045236 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 34248 ; routes examinées : 364193232 ; candidats optimisés : 249512 ; net attendu > 0 : 0 ; dernier cycle 1337.5 ms
- Rejets (moteur) : {'spread_below_threshold': 353498917, 'liquidity_below_min': 7133491, 'negative_expected_net': 249512, 'borrow_bound_too_small': 34261, 'cycle_budget_exhausted': 515, 'unquotable': 286}
- Enregistrements de la session : 495 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 495} ; motifs de rejet : {'negative_expected_net': 495}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 70040099 | WETH→[uniswap_v3]→MEY→[aerodrome]→WETH | 0.002066 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0024 | -8.62 |
| 70040119 | WETH→[uniswap_v3]→MEY→[aerodrome]→WETH | 0.002066 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0024 | -8.62 |
| 70040119 | WETH→[uniswap_v3]→MEY→[aerodrome]→WETH | 0.002066 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0024 | -8.62 |
| 70040120 | WETH→[uniswap_v3]→MEY→[aerodrome]→WETH | 0.002066 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0024 | -8.62 |
| 70040122 | WETH→[uniswap_v3]→MEY→[aerodrome]→WETH | 0.002066 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0024 | -8.62 |
| 70040121 | WETH→[uniswap_v3]→MEY→[aerodrome]→WETH | 0.002066 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0024 | -8.63 |
| 70040096 | USDC→[uniswap_v3]→OWB→[aerodrome]→USDC | 0.999999 USDC | -0.000111 USDC | 0.000000 USDC | 0.003112 USDC | -0.0030 | -32.23 |
| 70040097 | USDC→[uniswap_v3]→OWB→[aerodrome]→USDC | 0.999999 USDC | -0.000111 USDC | 0.000000 USDC | 0.003112 USDC | -0.0030 | -32.23 |
| 70040097 | USDC→[uniswap_v3]→OWB→[aerodrome]→USDC | 0.999999 USDC | -0.000111 USDC | 0.000000 USDC | 0.003112 USDC | -0.0030 | -32.23 |
| 70040098 | USDC→[uniswap_v3]→OWB→[aerodrome]→USDC | 0.999999 USDC | -0.000111 USDC | 0.000000 USDC | 0.003112 USDC | -0.0030 | -32.23 |

## Fiabilité et décision
- Observations ghost : 9252 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
