# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-16T01:25:31+00:00 ; durée 270.17 min ; blocs 70888695 → 70969746 (21432 vus)

## Connexion
- Requêtes RPC : 174971 ; erreurs : 8 ; latence p50/p95 : 236.4/1,173.3 ms
- Rafraîchissements d'état : 21432 ; âge des données au dernier bloc : 7.18 s ; changements de frais LP observés (pools à frais dynamiques) : 8316
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 31348 ; cycles déclenchés par événement : 11196 ; avance médiane sur le rafraîchissement multicall : 229 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,388.59 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 377 pools, 224 jetons, 10874 routes
- Par DEX : uniswap_v3 112, aerodrome 150, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3497 (énumérés 229, par paires 0), mesurés 379, sous le plancher de 10000.0 $ : 2 → gardés 377 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1406.380214, 'cbBTC': 45396.654372, 'AERO': 0.323741}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,755,768 | 1,388.588973 | 70969764 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,871,839 | 0.031181 | 70969764 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,010,961 | 60.287055 | 70969764 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,842,604 | 0.031166 | 70969764 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,220,220 | 0.000022 | 70969764 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,952,393 | 1,388.547050 | 70969764 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,777,824 | 0.031189 | 70969764 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,345,739 | 1,388.472990 | 70969764 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,330,942 | 1.000014 | 70969764 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,285,792 | 3.125501 | 70969764 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,111,279 | 40,468.392162 | 70969764 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,700,724 | 1,388.411311 | 70969764 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,548,702 | 0.000022 | 70969764 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,348 | 0.867012 | 70969764 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,291,780 | 1,170,139.839581 | 70969764 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,220,491 | 0.031182 | 70969764 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,105,490 | 60.216057 | 70969764 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,095,052 | 0.043513 | 70969764 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,054,080 | 16.484492 | 70969764 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,043,659 | 89.211850 | 70969764 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,018,027 | 1,388.572299 | 70969764 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 982,594 | 0.000000 | 70969764 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 424 | 948,336 | 0.000022 | 70969764 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 938,675 | 0.006099 | 70969764 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 833,682 | 450.009985 | 70969764 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 774,471 | 4,334.994189 | 70969764 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 764,653 | 14,439.135883 | 70969764 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 712,889 | 33,102,689.721897 | 70969764 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4520 | 711,767 | 26.574561 | 70969764 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | DRB/WETH | 10000 | 687,346 | 0.000000 | 70969764 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 660,333 | 0.000022 | 70969764 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 637,380 | 552,995.345234 | 70969764 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 635,664 | 0.105072 | 70969764 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 607,658 | 22,575,396.575047 | 70969764 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 602,292 | 0.010199 | 70969764 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | USDC/NOCK | 3000 | 601,575 | 96.314549 | 70969764 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 599,779 | 0.033249 | 70969764 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 578,897 | 0.001627 | 70969764 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 548,974 | 1,055.147164 | 70969764 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 487,192 | 0.291143 | 70969764 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 477,338 | 4,080,892.069886 | 70969764 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 469,674 | 0.799459 | 70969764 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | CRV/cbBTC | 3000 | 464,308 | 0.000003 | 70969764 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 451,929 | 0.025260 | 70969764 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 400,822 | 1,388.415167 | 70969764 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 397,990 | 4,315.325998 | 70969764 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4064 | 397,050 | 550,408.115748 | 70969764 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/USDC | 3000 | 356,004 | 1,391.578786 | 70969764 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 345,909 | 361.076644 | 70969764 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 320,451 | 0.000007 | 70969764 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 318,707 | 2.233844 | 70969764 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 314,217 | 0.041055 | 70969764 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,543 | 1.365429 | 70969764 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 293,128 | 1.002046 | 70969764 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 273,476 | 5,882.936906 | 70969764 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 262,646 | 3,096,701.955937 | 70969764 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8409 | 261,119 | 60.306610 | 70969764 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 258,061 | 30.957649 | 70969764 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 250,919 | 0.691869 | 70969764 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/USDC | 100 | 249,905 | 1,388.509129 | 70969764 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |

## Recherche d'opportunités
- Cycles : 32627 ; routes examinées : 202658738 ; candidats optimisés : 70697 ; net attendu > 0 : 0 ; dernier cycle 1246.2 ms
- Rejets (moteur) : {'spread_below_threshold': 197196896, 'liquidity_below_min': 2716513, 'unquotable': 410014, 'negative_expected_net': 70697, 'borrow_bound_too_small': 18659, 'cycle_budget_exhausted': 1732}
- Enregistrements de la session : 2592 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 2592} ; motifs de rejet : {'negative_expected_net': 2592}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 70955537 | WETH→[pancakeswap_v3]→cbBTC→[aerodrome]→WETH | 0.000960 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0023 | -18.98 |
| 70955534 | WETH→[pancakeswap_v3]→cbBTC→[aerodrome]→WETH | 0.000960 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0023 | -18.98 |
| 70955535 | WETH→[pancakeswap_v3]→cbBTC→[aerodrome]→WETH | 0.000960 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0023 | -18.98 |
| 70955536 | WETH→[pancakeswap_v3]→cbBTC→[aerodrome]→WETH | 0.000960 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0023 | -18.98 |
| 70955537 | WETH→[pancakeswap_v3]→cbBTC→[aerodrome]→WETH | 0.000960 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0023 | -18.98 |
| 70955538 | WETH→[pancakeswap_v3]→cbBTC→[aerodrome]→WETH | 0.000960 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0023 | -18.98 |
| 70955554 | WETH→[pancakeswap_v3]→cbBTC→[aerodrome]→WETH | 0.000960 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0023 | -19.02 |
| 70955554 | WETH→[pancakeswap_v3]→cbBTC→[aerodrome]→WETH | 0.000960 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0023 | -19.02 |
| 70952937 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 3.672362 USDC | 0.000554 USDC | 0.000000 USDC | 0.003109 USDC | -0.0024 | -6.96 |
| 70952937 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 3.672362 USDC | 0.000554 USDC | 0.000000 USDC | 0.003109 USDC | -0.0024 | -6.96 |

## Fiabilité et décision
- Observations ghost : 9306 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
