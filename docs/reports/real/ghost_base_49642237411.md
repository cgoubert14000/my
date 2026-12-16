# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-16T01:52:50+00:00 ; durée 297.5 min ; blocs 70888695 → 70977878 (22295 vus)

## Connexion
- Requêtes RPC : 184195 ; erreurs : 620 ; latence p50/p95 : 286.9/1,085.1 ms
- Rafraîchissements d'état : 22295 ; âge des données au dernier bloc : 19.79 s ; changements de frais LP observés (pools à frais dynamiques) : 8803
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 32565 ; cycles déclenchés par événement : 11588 ; avance médiane sur le rafraîchissement multicall : 229 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,385.63 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 377 pools, 224 jetons, 10874 routes
- Par DEX : uniswap_v3 112, aerodrome 150, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3497 (énumérés 229, par paires 0), mesurés 379, sous le plancher de 10000.0 $ : 2 → gardés 377 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1406.380214, 'cbBTC': 45396.654372, 'AERO': 0.323741}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,640,518 | 1,385.632798 | 70977893 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,853,881 | 0.031129 | 70977893 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 5,999,775 | 60.254275 | 70977893 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,836,762 | 0.031166 | 70977893 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,218,962 | 0.000022 | 70977893 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,947,770 | 1,385.987453 | 70977893 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,775,078 | 0.031133 | 70977893 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,336,147 | 1,386.243805 | 70977893 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,329,868 | 1.000014 | 70977893 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,284,235 | 3.129764 | 70977893 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,106,784 | 40,468.392162 | 70977893 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 231 | 1,697,439 | 1,386.228945 | 70977893 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,548,140 | 0.000022 | 70977893 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,348 | 0.867012 | 70977893 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,289,030 | 1,170,139.839581 | 70977893 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,219,090 | 0.031182 | 70977893 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,104,317 | 60.216057 | 70977893 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,093,858 | 0.043450 | 70977893 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,054,600 | 16.462814 | 70977893 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,043,659 | 89.211850 | 70977893 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,016,944 | 1,385.850116 | 70977893 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 980,085 | 0.000000 | 70977893 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 592 | 947,957 | 0.000022 | 70977893 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 936,676 | 0.006099 | 70977893 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 832,751 | 447.936554 | 70977893 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 773,260 | 4,334.994189 | 70977893 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 765,225 | 14,407.596293 | 70977893 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4540 | 712,202 | 26.552462 | 70977893 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 711,372 | 33,102,689.721897 | 70977893 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 686,495 | 0.000000 | 70977893 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 660,048 | 0.000022 | 70977893 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 636,023 | 552,995.345234 | 70977893 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 633,968 | 0.104480 | 70977893 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | XDP/USDC | 100 | 606,534 | 0.010338 | 70977893 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 606,364 | 22,575,396.575047 | 70977893 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 599,907 | 96.851105 | 70977893 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 598,022 | 0.033202 | 70977893 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 578,468 | 0.001626 | 70977893 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 547,738 | 1,055.423297 | 70977893 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 487,317 | 0.291291 | 70977893 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 476,258 | 4,082,000.884399 | 70977893 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 468,674 | 0.799459 | 70977893 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | CRV/cbBTC | 3000 | 464,095 | 0.000003 | 70977893 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 452,213 | 0.025282 | 70977893 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 400,036 | 1,385.835171 | 70977893 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 397,295 | 4,315.325998 | 70977893 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 396,206 | 549,543.450112 | 70977893 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/USDC | 3000 | 355,625 | 1,387.776009 | 70977893 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 345,120 | 361.186454 | 70977893 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 320,151 | 0.000007 | 70977893 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 318,028 | 2.233844 | 70977893 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 314,862 | 0.041223 | 70977893 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,543 | 1.365429 | 70977893 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 293,131 | 1.002031 | 70977893 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 274,385 | 5,819.193098 | 70977893 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 263,134 | 3,073,840.392552 | 70977893 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8409 | 260,609 | 60.306610 | 70977893 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 258,061 | 30.957649 | 70977893 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 250,919 | 0.691869 | 70977893 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/USDC | 100 | 249,457 | 1,386.374791 | 70977893 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |

## Recherche d'opportunités
- Cycles : 33882 ; routes examinées : 216305608 ; candidats optimisés : 73708 ; net attendu > 0 : 0 ; dernier cycle 1202.5 ms
- Rejets (moteur) : {'spread_below_threshold': 210529980, 'liquidity_below_min': 2910161, 'unquotable': 437624, 'negative_expected_net': 73708, 'borrow_bound_too_small': 19914, 'cycle_budget_exhausted': 3184}
- Enregistrements de la session : 2656 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 2656} ; motifs de rejet : {'negative_expected_net': 2656}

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
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ❌ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
