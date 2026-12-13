# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-13T08:34:52+00:00 ; durée 246.59 min ; blocs 69728591 → 69802554 (27389 vus)

## Connexion
- Requêtes RPC : 237110 ; erreurs : 65 ; latence p50/p95 : 59.9/688.9 ms
- Rafraîchissements d'état : 27389 ; âge des données au dernier bloc : 6.85 s ; changements de frais LP observés (pools à frais dynamiques) : 6642
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 12210 ; cycles déclenchés par événement : 2706 ; avance médiane sur le rafraîchissement multicall : 127 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,490.60 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 377 pools, 226 jetons, 10814 routes
- Par DEX : uniswap_v3 111, aerodrome 153, aerodrome_slipstream 78, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 130 (rejetés 2) → 535 jetons ; pools candidats 3495 (énumérés 230, par paires 0), mesurés 379, sous le plancher de 10000.0 $ : 2 → gardés 377 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1471.40447, 'cbBTC': 47913.092801, 'AERO': 0.345131}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,198,626 | 1,490.601777 | 69802574 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,108,070 | 0.030715 | 69802574 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,381,158 | 62.776787 | 69802574 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,154,690 | 0.030676 | 69802574 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,669,594 | 0.000021 | 69802574 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,337,324 | 1,486.986382 | 69802574 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,047,667 | 0.030718 | 69802574 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,568,468 | 1,487.459347 | 69802574 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,553,405 | 0.998793 | 69802574 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,386,620 | 2.898948 | 69802574 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,295,693 | 39,441.816278 | 69802574 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 123 | 1,787,385 | 1,487.481058 | 69802574 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,689,941 | 0.000021 | 69802574 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,373,969 | 1,191,897.570459 | 69802574 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,367,909 | 0.030690 | 69802574 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,150,836 | 62.908125 | 69802574 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,138,112 | 0.042189 | 69802574 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,084,941 | 15.279325 | 69802574 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,057,739 | 0.000000 | 69802574 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,054,345 | 1,490.612741 | 69802574 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,041,275 | 89.620697 | 69802574 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 993,644 | 0.861974 | 69802574 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | USDC/cbBTC | 424 | 977,665 | 0.000021 | 69802574 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 902,371 | 0.005324 | 69802574 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 891,337 | 457.037799 | 69802574 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 821,958 | 14,882.701364 | 69802574 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 810,191 | 4,315.784875 | 69802574 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 768,670 | 32,650,139.921584 | 69802574 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 745,340 | 0.000000 | 69802574 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 713,155 | 0.000021 | 69802574 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 678,627 | 566,263.903009 | 69802574 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 670,377 | 22,501,981.284971 | 69802574 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 653,684 | 81.571030 | 69802574 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 650,461 | 0.110080 | 69802574 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4540 | 649,349 | 29.435999 | 69802574 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | XDP/USDC | 100 | 648,049 | 0.010511 | 69802574 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 633,175 | 0.036356 | 69802574 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 620,774 | 0.001575 | 69802574 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 539,604 | 1,118.895602 | 69802574 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 504,166 | 0.799500 | 69802574 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 498,496 | 4,310,507.092523 | 69802574 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 493,544 | 0.298848 | 69802574 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 485,711 | 0.000003 | 69802574 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome_slipstream | USDC/USDT | 8 | 465,389 | 1.001273 | 69802574 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 451,728 | 1,491.028553 | 69802574 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 446,242 | 0.024836 | 69802574 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 442,391 | 1,486.938745 | 69802574 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 434,050 | 4,285.502450 | 69802574 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 420,770 | 564,488.534182 | 69802574 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 367,272 | 2.032388 | 69802574 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 362,026 | 369.741201 | 69802574 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 348,233 | 0.000007 | 69802574 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 314,920 | 0.041239 | 69802574 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 301,559 | 1.354265 | 69802574 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 297,728 | 1.001282 | 69802574 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 297,535 | 6,139.211485 | 69802574 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 289,145 | 2,948,673.442961 | 69802574 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2703 | 275,925 | 62.766247 | 69802574 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/USDC | 100 | 265,478 | 1,487.486341 | 69802574 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/TALNT | 3000 | 257,026 | 31.207464 | 69802574 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 30094 ; routes examinées : 325436516 ; candidats optimisés : 181424 ; net attendu > 0 : 0 ; dernier cycle 1546.1 ms
- Rejets (moteur) : {'spread_below_threshold': 317139469, 'liquidity_below_min': 4996900, 'negative_expected_net': 181424, 'borrow_bound_too_small': 30247, 'cycle_budget_exhausted': 29696, 'unquotable': 2627}
- Enregistrements de la session : 2715 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 2715} ; motifs de rejet : {'negative_expected_net': 2715}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 69735625 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000032 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0026 | -18.79 |
| 69735625 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000032 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0026 | -18.79 |
| 69735625 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 2.623956 USDC | 0.000239 USDC | 0.000000 USDC | 0.003305 USDC | -0.0028 | -11.68 |
| 69735625 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 2.623956 USDC | 0.000239 USDC | 0.000000 USDC | 0.003305 USDC | -0.0028 | -11.68 |
| 69735620 | WETH→[aerodrome]→TEVA→[uniswap_v3]→WETH | 0.000680 WETH | -0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0030 | -32.76 |
| 69735621 | WETH→[aerodrome]→TEVA→[uniswap_v3]→WETH | 0.000680 WETH | -0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0030 | -32.76 |
| 69735621 | WETH→[aerodrome]→TEVA→[uniswap_v3]→WETH | 0.000680 WETH | -0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0030 | -32.76 |
| 69735622 | WETH→[aerodrome]→TEVA→[uniswap_v3]→WETH | 0.000680 WETH | -0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0030 | -32.76 |
| 69735622 | WETH→[aerodrome]→TEVA→[uniswap_v3]→WETH | 0.000680 WETH | -0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0030 | -32.76 |
| 69735623 | WETH→[aerodrome]→TEVA→[uniswap_v3]→WETH | 0.000680 WETH | -0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0030 | -32.76 |

## Fiabilité et décision
- Observations ghost : 9252 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
