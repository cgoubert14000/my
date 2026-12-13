# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-13T22:12:51+00:00 ; durée 318.87 min ; blocs 69952287 → 70047957 (24958 vus)

## Connexion
- Requêtes RPC : 218482 ; erreurs : 0 ; latence p50/p95 : 222.2/1,174.0 ms
- Rafraîchissements d'état : 24958 ; âge des données au dernier bloc : 4.75 s ; changements de frais LP observés (pools à frais dynamiques) : 5559
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 23420 ; cycles déclenchés par événement : 10269 ; avance médiane sur le rafraîchissement multicall : 246 ms
- Gaz : base fee 0.005019 gwei ; prix ETH (pool le plus profond) : 1,471.61 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 377 pools, 226 jetons, 10634 routes
- Par DEX : uniswap_v3 111, aerodrome 154, aerodrome_slipstream 77, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3505 (énumérés 230, par paires 0), mesurés 379, sous le plancher de 10000.0 $ : 2 → gardés 377 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1466.502995, 'cbBTC': 47629.761914, 'AERO': 0.339859}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,134,280 | 1,471.608049 | 70047958 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,756,424 | 0.030792 | 70047958 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,289,607 | 62.981359 | 70047958 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,065,805 | 0.030817 | 70047958 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,643,945 | 0.000021 | 70047958 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,295,166 | 1,468.131078 | 70047958 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,946,876 | 0.030785 | 70047958 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,535,112 | 1,467.904916 | 70047958 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,514,610 | 0.998751 | 70047958 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,372,597 | 2.933048 | 70047958 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,223,578 | 40,977.079372 | 70047958 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 324 | 1,755,928 | 1,467.803804 | 70047958 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,678,457 | 0.000021 | 70047958 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,457 | 0.862382 | 70047958 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,356,914 | 1,191,102.663683 | 70047958 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,300,968 | 0.030798 | 70047958 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,154,046 | 63.336302 | 70047958 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,131,076 | 0.042748 | 70047958 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,085,642 | 15.253769 | 70047958 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,047,644 | 1,471.658912 | 70047958 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,041,020 | 89.664684 | 70047958 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,040,239 | 0.000000 | 70047958 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 580 | 967,185 | 0.000021 | 70047958 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 906,776 | 0.005471 | 70047958 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 878,084 | 461.422778 | 70047958 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 807,056 | 14,964.325627 | 70047958 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 801,825 | 4,308.027257 | 70047958 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 757,403 | 32,846,396.938808 | 70047958 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 737,854 | 0.000000 | 70047958 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 704,312 | 0.000021 | 70047958 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 669,374 | 567,768.737882 | 70047958 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| aerodrome | USDC/NOCK | 3000 | 667,269 | 78.283512 | 70047958 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 656,090 | 29.048600 | 70047958 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | ELSA/USDC | 100 | 654,840 | 0.111516 | 70047958 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 653,378 | 22,987,947.374986 | 70047958 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 627,940 | 0.035864 | 70047958 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 612,994 | 0.001584 | 70047958 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 600,327 | 0.010139 | 70047958 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 550,705 | 1,120.103560 | 70047958 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 497,760 | 0.799441 | 70047958 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 495,457 | 0.301107 | 70047958 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 489,753 | 4,352,794.972562 | 70047958 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 478,327 | 0.000003 | 70047958 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome_slipstream | USDC/USDT | 8 | 466,802 | 1.001366 | 70047958 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 448,284 | 1,472.819555 | 70047958 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 445,701 | 0.024791 | 70047958 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 435,152 | 1,468.136735 | 70047958 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 428,535 | 4,287.469273 | 70047958 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4052 | 414,836 | 571,289.143386 | 70047958 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 365,075 | 367.118535 | 70047958 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 362,561 | 2.034816 | 70047958 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 341,118 | 0.000007 | 70047958 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 311,686 | 0.040396 | 70047958 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 301,168 | 1.355646 | 70047958 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 300,535 | 0.030795 | 70047958 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | WETH/SPX | 10000 | 291,998 | 6,212.857722 | 70047958 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 283,202 | 2,991,958.089277 | 70047958 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2718 | 272,187 | 62.970374 | 70047958 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/USDC | 100 | 260,913 | 1,467.964758 | 70047958 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/TALNT | 3000 | 257,133 | 31.181701 | 70047958 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 35226 ; routes examinées : 374593284 ; candidats optimisés : 257532 ; net attendu > 0 : 0 ; dernier cycle 1337.5 ms
- Rejets (moteur) : {'spread_below_threshold': 363619754, 'liquidity_below_min': 7320643, 'negative_expected_net': 257532, 'borrow_bound_too_small': 35239, 'cycle_budget_exhausted': 515, 'unquotable': 286}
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
