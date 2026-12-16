# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-16T14:55:11+00:00 ; durée 42.81 min ; blocs 71199818 → 71212649 (4402 vus)

## Connexion
- Requêtes RPC : 36052 ; erreurs : 0 ; latence p50/p95 : 129.8/918.2 ms
- Rafraîchissements d'état : 4402 ; âge des données au dernier bloc : 6.71 s ; changements de frais LP observés (pools à frais dynamiques) : 3309
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 12964 ; cycles déclenchés par événement : 2700 ; avance médiane sur le rafraîchissement multicall : 113 ms
- Gaz : base fee 0.005004 gwei ; prix ETH (pool le plus profond) : 1,340.00 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 369 pools, 219 jetons, 10600 routes
- Par DEX : uniswap_v3 109, aerodrome 146, aerodrome_slipstream 79, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 123 (rejetés 2) → 528 jetons ; pools candidats 3483 (énumérés 224, par paires 0), mesurés 371, sous le plancher de 10000.0 $ : 2 → gardés 369 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1368.274188, 'cbBTC': 43644.360965, 'AERO': 0.31982}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 66,104,644 | 1,339.960841 | 71212659 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,451,764 | 0.030852 | 71212659 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 5,998,978 | 56.366242 | 71212659 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,668,592 | 0.030926 | 71212659 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,131,491 | 0.000023 | 71212659 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,831,960 | 1,338.360164 | 71212659 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,698,841 | 0.030850 | 71212659 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,266,138 | 1.000024 | 71212659 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,265,999 | 1,338.162579 | 71212659 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,262,677 | 3.133383 | 71212659 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,037,741 | 40,454.856598 | 71212659 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 162 | 1,648,067 | 1,338.231150 | 71212659 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,519,011 | 0.000023 | 71212659 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,929 | 0.870639 | 71212659 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,248,821 | 1,165,939.624828 | 71212659 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,185,641 | 0.030901 | 71212659 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,149,882 | 0.041829 | 71212659 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,131,440 | 56.448256 | 71212659 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,046,617 | 16.801950 | 71212659 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,043,371 | 89.261057 | 71212659 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,000,173 | 1,340.216339 | 71212659 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 940,322 | 0.000000 | 71212659 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 400 | 927,487 | 0.000023 | 71212659 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 922,263 | 0.006232 | 71212659 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 808,621 | 439.704259 | 71212659 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 749,744 | 14,253.293153 | 71212659 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 746,730 | 4,204.024014 | 71212659 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | USDC/SAPIEN | 4620 | 734,339 | 25.435381 | 71212659 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 691,843 | 32,577,392.918611 | 71212659 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 653,305 | 0.000000 | 71212659 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 645,526 | 0.000023 | 71212659 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 616,654 | 548,931.425760 | 71212659 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 613,855 | 0.010515 | 71212659 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | ELSA/USDC | 100 | 604,222 | 0.095421 | 71212659 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 599,395 | 0.033317 | 71212659 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 595,939 | 21,960,274.640542 | 71212659 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 593,371 | 98.996423 | 71212659 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 568,770 | 0.001651 | 71212659 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 534,226 | 1,015.595736 | 71212659 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 488,316 | 0.292449 | 71212659 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 484,848 | 0.000003 | 71212659 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 458,346 | 4,122,379.488301 | 71212659 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 453,236 | 0.799472 | 71212659 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | FLOCK/USDC | 3000 | 449,038 | 0.025017 | 71212659 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 390,475 | 4,234.340983 | 71212659 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 384,671 | 547,234.893003 | 71212659 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 383,777 | 1,338.535188 | 71212659 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/USDC | 3000 | 349,538 | 1,341.129173 | 71212659 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 332,808 | 358.470690 | 71212659 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | AWE/USDC | 3000 | 318,073 | 0.042068 | 71212659 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 316,359 | 0.000007 | 71212659 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 305,268 | 2.219741 | 71212659 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/USDT | 100 | 300,789 | 1.001963 | 71212659 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71212659 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 266,843 | 5,754.163314 | 71212659 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 260,387 | 2,941,535.718343 | 71212659 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 258,419 | 30.872111 | 71212659 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | WETH/VVV | 8424 | 256,963 | 56.354932 | 71212659 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | DOLA/USDC (stable) | 3000 | 250,919 | 0.691869 | 71212659 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/USDC | 100 | 246,690 | 1,338.149601 | 71212659 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |

## Recherche d'opportunités
- Cycles : 7101 ; routes examinées : 75270600 ; candidats optimisés : 30393 ; net attendu > 0 : 0 ; dernier cycle 1821.0 ms
- Rejets (moteur) : {'spread_below_threshold': 71559108, 'liquidity_below_min': 2472194, 'unquotable': 46910, 'negative_expected_net': 30393, 'borrow_bound_too_small': 8004, 'cycle_budget_exhausted': 7643}
- Enregistrements de la session : 4954 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 4954} ; motifs de rejet : {'negative_expected_net': 4954}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 71209634 | USDC→[uniswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.002912 USDC | 0.000000 USDC | 0.004165 USDC | -0.0012 | -12.53 |
| 71209634 | USDC→[uniswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.002912 USDC | 0.000000 USDC | 0.004165 USDC | -0.0012 | -12.53 |
| 71209634 | WETH→[aerodrome]→fBOMB→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.000745 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0012 | -12.54 |
| 71209634 | WETH→[aerodrome]→fBOMB→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.000745 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0012 | -12.54 |
| 71209620 | USDC→[uniswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.002836 USDC | 0.000000 USDC | 0.004148 USDC | -0.0012 | -13.12 |
| 71209620 | USDC→[uniswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.002836 USDC | 0.000000 USDC | 0.004148 USDC | -0.0012 | -13.12 |
| 71209620 | WETH→[aerodrome]→fBOMB→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.000745 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0012 | -13.13 |
| 71209620 | WETH→[aerodrome]→fBOMB→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.000745 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0012 | -13.13 |
| 71209619 | USDC→[uniswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.002836 USDC | 0.000000 USDC | 0.004150 USDC | -0.0012 | -13.14 |
| 71209619 | WETH→[aerodrome]→fBOMB→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.000745 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0012 | -13.15 |

## Fiabilité et décision
- Observations ghost : 9311 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
