# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-16T13:52:29+00:00 ; durée 325.92 min ; blocs 71096067 → 71193854 (16565 vus)

## Connexion
- Requêtes RPC : 195685 ; erreurs : 748 ; latence p50/p95 : 262.6/1,056.2 ms
- Rafraîchissements d'état : 16565 ; âge des données au dernier bloc : 3.81 s ; changements de frais LP observés (pools à frais dynamiques) : 11370
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 79783 ; cycles déclenchés par événement : 8380 ; avance médiane sur le rafraîchissement multicall : 225 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,368.75 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 375 pools, 223 jetons, 10746 routes
- Par DEX : uniswap_v3 112, aerodrome 148, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3477 (énumérés 226, par paires 0), mesurés 376, sous le plancher de 10000.0 $ : 1 → gardés 375 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1388.348262, 'cbBTC': 44483.530702, 'AERO': 0.321776}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 67,878,895 | 1,368.745241 | 71193854 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,477,986 | 0.031238 | 71193854 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,067,576 | 57.488275 | 71193854 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,741,493 | 0.031226 | 71193854 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,156,066 | 0.000023 | 71193854 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,906,733 | 1,366.750453 | 71193854 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,734,295 | 0.031242 | 71193854 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,310,064 | 1,367.394238 | 71193854 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,286,160 | 1.000024 | 71193854 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,266,981 | 3.121497 | 71193854 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,085,164 | 40,311.108960 | 71193854 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 115 | 1,679,662 | 1,367.312520 | 71193854 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,530,148 | 0.000023 | 71193854 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,361,833 | 0.869202 | 71193854 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,275,288 | 1,166,530.488918 | 71193854 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,202,382 | 0.031241 | 71193854 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,151,863 | 57.409996 | 71193854 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,149,812 | 0.042249 | 71193854 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,053,854 | 16.494290 | 71193854 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,043,450 | 89.247459 | 71193854 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,010,816 | 1,368.808808 | 71193854 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 960,091 | 0.000000 | 71193854 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 484 | 934,871 | 0.000023 | 71193854 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 927,381 | 0.006115 | 71193854 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 823,205 | 446.666938 | 71193854 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 772,414 | 4,273.760045 | 71193854 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 755,356 | 14,303.817900 | 71193854 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4540 | 729,814 | 25.698071 | 71193854 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 703,826 | 32,954,113.251988 | 71193854 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 666,038 | 0.000000 | 71193854 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 650,976 | 0.000023 | 71193854 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 629,883 | 548,931.727147 | 71193854 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 620,804 | 0.010765 | 71193854 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | ELSA/USDC | 100 | 607,802 | 0.096477 | 71193854 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 606,211 | 22,116,417.891401 | 71193854 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 600,160 | 0.033383 | 71193854 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | USDC/NOCK | 3000 | 597,000 | 97.796415 | 71193854 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 574,291 | 0.001654 | 71193854 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 543,567 | 1,027.864546 | 71193854 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 489,052 | 0.293328 | 71193854 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 483,144 | 0.000003 | 71193854 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 465,760 | 4,165,243.300879 | 71193854 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 462,959 | 0.799472 | 71193854 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | FLOCK/USDC | 3000 | 449,830 | 0.025081 | 71193854 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 395,390 | 4,297.264798 | 71193854 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 392,920 | 550,703.578523 | 71193854 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 392,862 | 1,366.746432 | 71193854 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/USDC | 3000 | 353,267 | 1,370.137595 | 71193854 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 340,181 | 361.827374 | 71193854 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | AWE/USDC | 3000 | 319,581 | 0.042468 | 71193854 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 318,334 | 0.000007 | 71193854 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 310,485 | 2.230689 | 71193854 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/USDT | 100 | 300,799 | 1.001896 | 71193854 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71193854 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 270,883 | 5,825.955619 | 71193854 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 264,664 | 2,969,296.299847 | 71193854 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8424 | 261,200 | 57.496250 | 71193854 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 258,419 | 30.872111 | 71193854 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| uniswap_v3 | WETH/USDC | 100 | 251,152 | 1,367.297502 | 71193854 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | DOLA/USDC (stable) | 3000 | 250,919 | 0.691869 | 71193854 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 24944 ; routes examinées : 268048224 ; candidats optimisés : 152843 ; net attendu > 0 : 0 ; dernier cycle 1490.8 ms
- Rejets (moteur) : {'spread_below_threshold': 259931559, 'liquidity_below_min': 5203916, 'unquotable': 511104, 'negative_expected_net': 152843, 'borrow_bound_too_small': 24955, 'cycle_budget_exhausted': 6387}
- Enregistrements de la session : 1833 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 1833} ; motifs de rejet : {'negative_expected_net': 1833}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 71183246 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.003634 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0019 | -4.17 |
| 71183245 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.003634 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0019 | -4.17 |
| 71183246 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 4.866976 USDC | 0.001014 USDC | 0.000000 USDC | 0.003098 USDC | -0.0019 | -4.28 |
| 71183245 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 4.866976 USDC | 0.001014 USDC | 0.000000 USDC | 0.003098 USDC | -0.0019 | -4.28 |
| 71183246 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.003471 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -4.49 |
| 71183245 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.003471 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -4.49 |
| 71183246 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 4.731791 USDC | 0.000953 USDC | 0.000000 USDC | 0.003098 USDC | -0.0020 | -4.53 |
| 71183245 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 4.731791 USDC | 0.000953 USDC | 0.000000 USDC | 0.003098 USDC | -0.0020 | -4.53 |
| 71183246 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.003534 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -4.45 |
| 71183245 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.003534 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -4.45 |

## Fiabilité et décision
- Observations ghost : 9311 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
