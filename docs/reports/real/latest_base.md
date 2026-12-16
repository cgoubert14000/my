# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-16T01:04:15+00:00 ; durée 248.92 min ; blocs 70888695 → 70963381 (19925 vus)

## Connexion
- Requêtes RPC : 160620 ; erreurs : 8 ; latence p50/p95 : 245.8/1,094.5 ms
- Rafraîchissements d'état : 19925 ; âge des données au dernier bloc : 4.95 s ; changements de frais LP observés (pools à frais dynamiques) : 7629
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 28673 ; cycles déclenchés par événement : 10369 ; avance médiane sur le rafraîchissement multicall : 228 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,387.40 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 377 pools, 224 jetons, 10874 routes
- Par DEX : uniswap_v3 112, aerodrome 150, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3497 (énumérés 229, par paires 0), mesurés 379, sous le plancher de 10000.0 $ : 2 → gardés 377 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1406.380214, 'cbBTC': 45396.654372, 'AERO': 0.323741}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,739,391 | 1,387.402002 | 70963381 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,860,493 | 0.031170 | 70963381 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,008,020 | 60.242961 | 70963381 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,840,595 | 0.031166 | 70963381 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,218,738 | 0.000022 | 70963381 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,952,335 | 1,386.043350 | 70963381 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,776,111 | 0.031162 | 70963381 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,338,867 | 1,386.151388 | 70963381 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,329,792 | 1.000014 | 70963381 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,285,227 | 3.128884 | 70963381 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,110,590 | 40,425.627374 | 70963381 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,699,408 | 1,386.001487 | 70963381 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,548,122 | 0.000023 | 70963381 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,290,676 | 1,170,139.839581 | 70963381 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,219,708 | 0.031182 | 70963381 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,104,922 | 60.206043 | 70963381 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,095,076 | 0.043696 | 70963381 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,055,781 | 16.413700 | 70963381 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,043,659 | 89.211850 | 70963381 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,017,590 | 1,387.375712 | 70963381 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 981,759 | 0.000000 | 70963381 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 947,909 | 0.000022 | 70963381 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 941,998 | 0.006131 | 70963381 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 865,773 | 0.867012 | 70963381 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 833,127 | 449.621587 | 70963381 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 773,680 | 4,334.994214 | 70963381 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 764,433 | 14,434.674154 | 70963381 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 715,243 | 26.397818 | 70963381 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 711,869 | 33,157,258.926083 | 70963381 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 686,645 | 0.000000 | 70963381 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 660,020 | 0.000022 | 70963381 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 636,835 | 552,995.345234 | 70963381 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 636,585 | 0.105368 | 70963381 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 607,139 | 22,575,396.575047 | 70963381 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 606,412 | 94.784298 | 70963381 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 602,235 | 0.033561 | 70963381 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 600,695 | 0.010147 | 70963381 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 578,426 | 0.001626 | 70963381 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 548,199 | 1,056.916230 | 70963381 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 487,194 | 0.291143 | 70963381 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 477,649 | 4,068,598.602465 | 70963381 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 469,273 | 0.799459 | 70963381 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | CRV/cbBTC | 3000 | 459,857 | 0.000003 | 70963381 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 453,070 | 0.025349 | 70963381 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 400,502 | 1,385.995561 | 70963381 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 397,605 | 4,315.325998 | 70963381 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4040 | 396,710 | 550,942.048148 | 70963381 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/USDC | 3000 | 355,852 | 1,388.153284 | 70963381 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 345,767 | 360.866942 | 70963381 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 318,437 | 2.233840 | 70963381 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 318,392 | 0.000007 | 70963381 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 313,959 | 0.040987 | 70963381 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,543 | 1.365429 | 70963381 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 293,130 | 1.002036 | 70963381 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 273,181 | 5,885.571423 | 70963381 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 262,306 | 3,100,406.669319 | 70963381 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8409 | 260,958 | 60.295638 | 70963381 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 258,061 | 30.957649 | 70963381 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 250,919 | 0.691869 | 70963381 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/USDC | 100 | 249,791 | 1,386.053150 | 70963381 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |

## Recherche d'opportunités
- Cycles : 30293 ; routes examinées : 177278822 ; candidats optimisés : 65519 ; net attendu > 0 : 0 ; dernier cycle 1324.3 ms
- Rejets (moteur) : {'spread_below_threshold': 172439156, 'liquidity_below_min': 2362721, 'unquotable': 358666, 'negative_expected_net': 65519, 'borrow_bound_too_small': 16325, 'cycle_budget_exhausted': 1554}
- Enregistrements de la session : 2586 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 2586} ; motifs de rejet : {'negative_expected_net': 2586}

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
