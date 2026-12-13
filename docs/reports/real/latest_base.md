# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-13T22:21:55+00:00 ; durée 327.94 min ; blocs 69952287 → 70050666 (25572 vus)

## Connexion
- Requêtes RPC : 224029 ; erreurs : 0 ; latence p50/p95 : 373.7/1,202.5 ms
- Rafraîchissements d'état : 25572 ; âge des données au dernier bloc : 7.67 s ; changements de frais LP observés (pools à frais dynamiques) : 5830
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 24082 ; cycles déclenchés par événement : 10544 ; avance médiane sur le rafraîchissement multicall : 300 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,470.21 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 377 pools, 226 jetons, 10634 routes
- Par DEX : uniswap_v3 111, aerodrome 154, aerodrome_slipstream 77, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3505 (énumérés 230, par paires 0), mesurés 379, sous le plancher de 10000.0 $ : 2 → gardés 377 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1466.502995, 'cbBTC': 47629.761914, 'AERO': 0.339859}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,075,913 | 1,470.214391 | 70050688 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,736,002 | 0.030792 | 70050688 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,284,077 | 62.972817 | 70050688 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,060,107 | 0.030817 | 70050688 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,639,708 | 0.000021 | 70050688 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,291,686 | 1,466.637555 | 70050688 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,944,117 | 0.030780 | 70050688 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,533,015 | 1,467.223627 | 70050688 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,512,258 | 0.998751 | 70050688 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,371,231 | 2.936427 | 70050688 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,221,472 | 40,977.079372 | 70050688 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 138 | 1,754,420 | 1,467.166785 | 70050688 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,676,420 | 0.000021 | 70050688 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,457 | 0.862382 | 70050688 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,355,629 | 1,191,102.663683 | 70050688 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,299,744 | 0.030798 | 70050688 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,153,023 | 63.336302 | 70050688 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,130,470 | 0.042872 | 70050688 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,085,151 | 15.271601 | 70050688 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,047,148 | 1,469.989943 | 70050688 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,041,020 | 89.664684 | 70050688 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,039,254 | 0.000000 | 70050688 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 966,376 | 0.000021 | 70050688 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 905,918 | 0.005471 | 70050688 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 877,150 | 461.655982 | 70050688 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 806,122 | 14,984.895035 | 70050688 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 800,951 | 4,312.949700 | 70050688 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 756,686 | 32,846,396.938808 | 70050688 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 737,155 | 0.000000 | 70050688 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 703,712 | 0.000021 | 70050688 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 668,554 | 568,234.569682 | 70050688 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| aerodrome | USDC/NOCK | 3000 | 667,269 | 78.283512 | 70050688 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 656,079 | 29.049273 | 70050688 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | ELSA/USDC | 100 | 654,873 | 0.111527 | 70050688 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 652,760 | 22,987,947.374986 | 70050688 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 627,940 | 0.035864 | 70050688 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 612,286 | 0.001583 | 70050688 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 599,287 | 0.010106 | 70050688 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 549,870 | 1,121.119828 | 70050688 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 497,289 | 0.799441 | 70050688 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 495,457 | 0.301107 | 70050688 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 489,289 | 4,352,794.972562 | 70050688 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 477,880 | 0.000003 | 70050688 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome_slipstream | USDC/USDT | 8 | 466,802 | 1.001368 | 70050688 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 448,072 | 1,470.884137 | 70050688 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 445,701 | 0.024791 | 70050688 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 434,786 | 1,466.548443 | 70050688 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 428,086 | 4,287.469273 | 70050688 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 414,265 | 571,829.301739 | 70050688 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 364,734 | 367.118535 | 70050688 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 362,218 | 2.034816 | 70050688 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 340,761 | 0.000007 | 70050688 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 311,686 | 0.040396 | 70050688 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 301,168 | 1.355646 | 70050688 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 300,253 | 0.030792 | 70050688 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | WETH/SPX | 10000 | 291,721 | 6,212.857722 | 70050688 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 282,944 | 2,992,000.392219 | 70050688 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2703 | 271,945 | 62.978493 | 70050688 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/USDC | 100 | 261,658 | 1,467.427611 | 70050688 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/TALNT | 3000 | 257,133 | 31.181701 | 70050688 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 36115 ; routes examinées : 384046910 ; candidats optimisés : 261658 ; net attendu > 0 : 0 ; dernier cycle 1337.5 ms
- Rejets (moteur) : {'spread_below_threshold': 372807265, 'liquidity_below_min': 7491941, 'negative_expected_net': 261658, 'borrow_bound_too_small': 36128, 'cycle_budget_exhausted': 515, 'unquotable': 286}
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
