# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-17T08:58:20+00:00 ; durée 73.29 min ; blocs 71515614 → 71537581 (6549 vus)

## Connexion
- Requêtes RPC : 57437 ; erreurs : 60 ; latence p50/p95 : 138.3/1,383.9 ms
- Rafraîchissements d'état : 6549 ; âge des données au dernier bloc : 9.31 s ; changements de frais LP observés (pools à frais dynamiques) : 1818
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 6086 ; cycles déclenchés par événement : 2033 ; avance médiane sur le rafraîchissement multicall : 151 ms
- Gaz : base fee 0.005008 gwei ; prix ETH (pool le plus profond) : 1,406.12 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 222 jetons, 11466 routes
- Par DEX : uniswap_v3 117, aerodrome 147, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 126 (rejetés 2) → 531 jetons ; pools candidats 3497 (énumérés 227, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1404.532098, 'cbBTC': 45210.35625, 'AERO': 0.333424}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,643,011 | 1,406.114551 | 71537611 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,113,317 | 0.031163 | 71537611 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,384,672 | 54.793592 | 71537611 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,910,643 | 0.031117 | 71537611 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,115,520 | 1,402.549405 | 71537611 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,930,991 | 0.000022 | 71537611 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,816,501 | 0.031177 | 71537611 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,455,697 | 1,402.390607 | 71537611 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,374,227 | 0.998532 | 71537611 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,310,717 | 2.999154 | 71537611 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,100,325 | 41,930.419558 | 71537611 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 216 | 1,719,804 | 1,402.515600 | 71537611 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,571,060 | 0.000022 | 71537611 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,355,455 | 0.873452 | 71537611 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,313,702 | 1,160,155.173141 | 71537611 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,237,591 | 0.031132 | 71537611 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,208,681 | 54.948077 | 71537611 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,207,255 | 0.039029 | 71537611 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,073,470 | 84.325578 | 71537611 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,051,490 | 16.594313 | 71537611 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,024,691 | 1,406.032703 | 71537611 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 993,159 | 0.000000 | 71537611 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 968,945 | 0.006243 | 71537611 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 967,358 | 0.000022 | 71537611 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 850,098 | 436.401647 | 71537611 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 784,664 | 14,008.169499 | 71537611 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4670 | 764,729 | 24.144878 | 71537611 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/AERO | 3000 | 731,731 | 4,219.212213 | 71537611 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 730,411 | 32,041,616.654544 | 71537611 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 715,097 | 0.000000 | 71537611 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 668,113 | 0.000022 | 71537611 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 642,160 | 561,269.005507 | 71537611 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 638,393 | 0.105851 | 71537611 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 624,496 | 22,014,370.174477 | 71537611 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 611,041 | 93.353624 | 71537611 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | XDP/USDC | 100 | 605,284 | 0.010271 | 71537611 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 601,261 | 0.033476 | 71537611 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 589,417 | 0.001642 | 71537611 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 582,628 | 1,004.841299 | 71537611 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | CRV/cbBTC | 3000 | 563,580 | 0.000003 | 71537611 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 497,588 | 1.000950 | 71537611 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | TIG/USDC | 10000 | 480,580 | 0.283250 | 71537611 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 476,151 | 4,206,690.855985 | 71537611 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 475,705 | 0.799116 | 71537611 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | FLOCK/USDC | 3000 | 473,672 | 0.027018 | 71537611 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 408,699 | 4,200.248964 | 71537611 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 401,028 | 1,402.315233 | 71537611 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4073 | 399,251 | 557,821.434954 | 71537611 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 11 | 371,207 | 1.001028 | 71537611 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 358,003 | 1,406.658862 | 71537611 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 353,068 | 355.618418 | 71537611 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 334,997 | 2.124696 | 71537611 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 329,704 | 0.000007 | 71537611 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 323,062 | 0.043399 | 71537611 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71537611 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 274,322 | 5,995.256183 | 71537611 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 8409 | 271,098 | 54.870047 | 71537611 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 258,512 | 30.849865 | 71537611 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| uniswap_v3 | WETH/USDC | 100 | 257,595 | 1,402.444072 | 71537611 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| uniswap_v3 | WETH/DEGEN | 3000 | 252,103 | 3,024,845.272037 | 71537611 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |

## Recherche d'opportunités
- Cycles : 8581 ; routes examinées : 98389746 ; candidats optimisés : 80214 ; net attendu > 0 : 0 ; dernier cycle 412.4 ms
- Rejets (moteur) : {'spread_below_threshold': 95682244, 'liquidity_below_min': 1408788, 'negative_expected_net': 80214, 'cycle_budget_exhausted': 22402, 'unquotable': 11397, 'borrow_bound_too_small': 8770}
- Enregistrements de la session : 23960 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 23960} ; motifs de rejet : {'negative_expected_net': 23960}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 71521213 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.003225 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0021 | -5.07 |
| 71521214 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.003225 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0021 | -5.07 |
| 71521215 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.003225 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0021 | -5.07 |
| 71521215 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.003225 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0021 | -5.07 |
| 71521216 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.003225 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0021 | -5.07 |
| 71521217 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.003225 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0021 | -5.07 |
| 71521217 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.003225 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0021 | -5.07 |
| 71521213 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 4.458733 USDC | 0.000857 USDC | 0.000000 USDC | 0.003156 USDC | -0.0021 | -5.16 |
| 71521214 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 4.458733 USDC | 0.000857 USDC | 0.000000 USDC | 0.003156 USDC | -0.0021 | -5.16 |
| 71521215 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 4.458733 USDC | 0.000857 USDC | 0.000000 USDC | 0.003156 USDC | -0.0021 | -5.16 |

## Fiabilité et décision
- Observations ghost : 9328 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
