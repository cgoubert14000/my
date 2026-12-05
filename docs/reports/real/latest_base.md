# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T00:03:00+00:00 ; durée 24.52 min ; blocs 66185642 → 66193007 (2492 vus)

## Connexion
- Requêtes RPC : 18619 ; erreurs : 0 ; latence p50/p95 : 229.7/953.4 ms
- Rafraîchissements d'état : 2492 ; âge des données au dernier bloc : 4.34 s ; changements de frais LP observés (pools à frais dynamiques) : 2713
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 9979 ; cycles déclenchés par événement : 1792 ; avance médiane sur le rafraîchissement multicall : 204 ms
- Gaz : base fee 0.027671 gwei ; prix ETH (pool le plus profond) : 1,411.73 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 369 pools, 227 jetons, 10514 routes
- Par DEX : uniswap_v3 107, aerodrome 156, aerodrome_slipstream 73, pancakeswap_v3 23, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3529 (énumérés 230, par paires 0), mesurés 374, sous le plancher de 10000.0 $ : 5 → gardés 369 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1403.510066, 'cbBTC': 44439.295172, 'AERO': 0.308198}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,399,905 | 1,411.734449 | 66193007 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,240,506 | 0.031211 | 66193007 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 5,930,130 | 65.395567 | 66193007 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,783,115 | 0.031165 | 66193007 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,786,645 | 1,410.561522 | 66193007 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,139,058 | 0.000022 | 66193007 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,905,246 | 0.031222 | 66193007 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,576,525 | 1,410.169622 | 66193007 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,453,221 | 3.221128 | 66193007 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,332,383 | 1.000058 | 66193007 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,025,585 | 45,446.443636 | 66193007 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 107 | 1,810,030 | 1,410.576595 | 66193007 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,462,890 | 0.853448 | 66193007 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2650 | 1,458,288 | 0.031155 | 66193007 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,272,955 | 1,245,515.646856 | 66193007 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,080,590 | 15.426257 | 66193007 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,071,574 | 0.000000 | 66193007 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,056,418 | 65.065616 | 66193007 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,041,090 | 89.652571 | 66193007 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 448 | 997,512 | 0.000022 | 66193007 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/VVV | 3000 | 993,573 | 0.046285 | 66193007 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | USDC/cbBTC | 3000 | 901,815 | 0.000022 | 66193007 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v2 | WETH/USDC | 3000 | 900,280 | 1,413.157749 | 66193007 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | CLANKER/WETH | 10000 | 858,885 | 0.005377 | 66193007 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 846,199 | 447.779353 | 66193007 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 839,802 | 0.000022 | 66193007 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/AERO | 3000 | 781,972 | 4,525.115877 | 66193007 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 774,487 | 14,307.334664 | 66193007 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 737,013 | 31,581,456.947382 | 66193007 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 659,817 | 98.425582 | 66193007 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 657,557 | 0.000000 | 66193007 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 645,089 | 559,698.826873 | 66193007 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 631,759 | 0.011364 | 66193007 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 629,127 | 22,669,276.435154 | 66193007 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 623,931 | 965.712460 | 66193007 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 610,950 | 0.034345 | 66193007 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 592,657 | 1,413.320438 | 66193007 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 590,894 | 0.001643 | 66193007 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 549,789 | 0.081733 | 66193007 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4515 | 503,068 | 39.361988 | 66193007 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 477,272 | 0.805241 | 66193007 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| pancakeswap_v3 | WETH/USDC | 500 | 475,736 | 1,411.247924 | 66193007 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 454,672 | 4,611,601.943308 | 66193007 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 425,001 | 0.225617 | 66193007 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | WETH/USDC | 10000 | 414,642 | 1,410.335613 | 66193007 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| aerodrome | WETH/AERO | 10000 | 413,881 | 4,514.175832 | 66193007 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4055 | 399,858 | 563,695.040955 | 66193007 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | FLOCK/USDC | 3000 | 395,042 | 0.020914 | 66193007 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v2 | WETH/NPC | 3000 | 388,765 | 169,546.602817 | 66193007 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| aerodrome | USDC/MAI (stable) | 3000 | 348,843 | 1.361359 | 66193007 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | WETH/MORPHO | 3232 | 339,592 | 965.494279 | 66193007 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| uniswap_v3 | WETH/cbZEC | 10000 | 332,547 | 1.548257 | 66193007 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 315,316 | 0.000007 | 66193007 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/UNI | 10000 | 309,967 | 379.763761 | 66193007 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | AWE/USDC | 3000 | 295,150 | 0.036223 | 66193007 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | WETH/DEGEN | 3000 | 283,504 | 2,614,153.416607 | 66193007 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 279,835 | 147.959508 | 66193007 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| uniswap_v3 | USDC/USDT | 100 | 278,595 | 1.002484 | 66193007 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/USDC | 100 | 277,743 | 1,410.660066 | 66193007 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | WETH/SPX | 10000 | 276,185 | 6,391.018654 | 66193007 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |

## Recherche d'opportunités
- Cycles : 4283 ; routes examinées : 44905294 ; candidats optimisés : 20726 ; net attendu > 0 : 0 ; dernier cycle 612.0 ms
- Rejets (moteur) : {'spread_below_threshold': 41358407, 'liquidity_below_min': 1599158, 'negative_expected_net': 20726, 'borrow_bound_too_small': 17760, 'cycle_budget_exhausted': 780}
- Enregistrements de la session : 3810 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 3810} ; motifs de rejet : {'negative_expected_net': 3810}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 66191325 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.001423 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | -0.0021 | -0.35 |
| 66191325 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.001423 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | -0.0021 | -0.35 |
| 66191325 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.047985 WETH | 0.000015 WETH | 0.000000 WETH | 0.000017 WETH | -0.0021 | -0.34 |
| 66191325 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.047985 WETH | 0.000015 WETH | 0.000000 WETH | 0.000017 WETH | -0.0021 | -0.34 |
| 66191325 | WETH→[uniswap_v3]→TEVA→[aerodrome]→WETH | 0.005692 WETH | 0.000008 WETH | 0.000000 WETH | 0.000016 WETH | -0.0103 | -13.87 |
| 66191325 | WETH→[uniswap_v3]→TEVA→[aerodrome]→WETH | 0.005692 WETH | 0.000008 WETH | 0.000000 WETH | 0.000016 WETH | -0.0103 | -13.87 |
| 66191326 | WETH→[uniswap_v3]→TEVA→[aerodrome]→WETH | 0.005692 WETH | 0.000008 WETH | 0.000000 WETH | 0.000016 WETH | -0.0103 | -13.90 |
| 66191327 | WETH→[uniswap_v3]→TEVA→[aerodrome]→WETH | 0.005692 WETH | 0.000008 WETH | 0.000000 WETH | 0.000016 WETH | -0.0103 | -13.90 |
| 66191325 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001373 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | -0.0108 | -1.89 |
| 66191325 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001373 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | -0.0108 | -1.89 |

## Fiabilité et décision
- Observations ghost : 8989 ; taux observé 0.242 ; borne inférieure crédible (0.9) 0.236 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
