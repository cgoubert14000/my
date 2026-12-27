# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-27T23:22:46+00:00 ; durée 210.51 min ; blocs 76053778 → 76116923 (17683 vus)

## Connexion
- Requêtes RPC : 148803 ; erreurs : 0 ; latence p50/p95 : 107.2/1,420.7 ms
- Rafraîchissements d'état : 17683 ; âge des données au dernier bloc : 6.37 s ; changements de frais LP observés (pools à frais dynamiques) : 5824
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 17455 ; cycles déclenchés par événement : 6778 ; avance médiane sur le rafraîchissement multicall : 141 ms
- Gaz : base fee 0.005012 gwei ; prix ETH (pool le plus profond) : 1,574.53 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 376 pools, 218 jetons, 11778 routes
- Par DEX : uniswap_v3 116, aerodrome 148, aerodrome_slipstream 77, pancakeswap_v3 25, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3473 (énumérés 223, par paires 0), mesurés 378, sous le plancher de 10000.0 $ : 2 → gardés 376 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1607.575579, 'cbBTC': 50187.120856, 'AERO': 0.417726}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,060,973 | 1,574.525113 | 76116924 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,801,211 | 0.031998 | 76116924 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,567,861 | 48.894065 | 76116924 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,647,617 | 0.031962 | 76116924 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,946,895 | 1,570.556261 | 76116924 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,922,297 | 0.000020 | 76116924 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,752,126 | 1,570.470351 | 76116924 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,663,603 | 0.031990 | 76116924 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,596,772 | 0.996424 | 76116924 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,449,719 | 2.474812 | 76116924 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,100,620 | 52,543.500459 | 76116924 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 224 | 1,870,148 | 1,570.257182 | 76116924 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,776,540 | 0.000020 | 76116924 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,397,119 | 1,286,174.071561 | 76116924 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,348,636 | 0.030982 | 76116924 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,337,041 | 0.031968 | 76116924 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,267,696 | 49.086491 | 76116924 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,131,373 | 0.000000 | 76116924 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,084,853 | 1,574.834889 | 76116924 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,048,594 | 88.374064 | 76116924 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,048,467 | 16.735613 | 76116924 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 496 | 996,562 | 0.000020 | 76116924 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 944,507 | 0.005281 | 76116924 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 925,836 | 485.862989 | 76116924 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 897,749 | 0.863460 | 76116924 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/AERO | 3000 | 862,722 | 3,886.186924 | 76116924 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 844,872 | 0.000000 | 76116924 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 840,928 | 29,784,308.177652 | 76116924 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 829,151 | 15,199.581136 | 76116924 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4540 | 778,687 | 23.815548 | 76116924 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 723,040 | 0.000020 | 76116924 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 699,299 | 610,017.789298 | 76116924 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 675,256 | 23,466,033.280471 | 76116924 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 663,883 | 1,020.692250 | 76116924 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 647,559 | 0.037673 | 76116924 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 634,122 | 0.001598 | 76116924 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 619,182 | 0.010779 | 76116924 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | USDC/NOCK | 3000 | 575,075 | 105.396015 | 76116924 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 568,706 | 0.400784 | 76116924 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | ELSA/USDC | 100 | 566,578 | 0.084802 | 76116924 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 532,683 | 0.798997 | 76116924 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 532,193 | 4,232,902.717476 | 76116924 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 510,175 | 1.000955 | 76116924 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | CRV/cbBTC | 3000 | 498,346 | 0.000003 | 76116924 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 467,998 | 0.026563 | 76116924 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 463,520 | 3,862.649772 | 76116924 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 447,052 | 1,570.796580 | 76116924 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4058 | 428,574 | 613,662.551215 | 76116924 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 413,621 | 346.048642 | 76116924 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 397,202 | 1.962451 | 76116924 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 11 | 383,418 | 1.001031 | 76116924 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 372,454 | 1,574.953367 | 76116924 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 370,417 | 0.000008 | 76116924 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 321,328 | 0.042934 | 76116924 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 309,908 | 0.313173 | 76116924 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,379 | 1.351535 | 76116924 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 287,684 | 0.032000 | 76116924 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | EURC/USDC | 500 | 285,575 | 1.069783 | 76116924 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | WETH/SPX | 10000 | 284,370 | 5,770.183528 | 76116924 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/REPPO | 3000 | 282,283 | 57.113613 | 76116924 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |

## Recherche d'opportunités
- Cycles : 24460 ; routes examinées : 156341172 ; candidats optimisés : 38575 ; net attendu > 0 : 0 ; dernier cycle 2703.3 ms
- Rejets (moteur) : {'spread_below_threshold': 152457435, 'liquidity_below_min': 2274914, 'negative_expected_net': 38575, 'cycle_budget_exhausted': 9650, 'unquotable': 418, 'borrow_bound_too_small': 416}
- Enregistrements de la session : 2159 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 2159} ; motifs de rejet : {'negative_expected_net': 2159}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 76116648 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000635 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.85 |
| 76116648 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000635 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.85 |
| 76116649 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000635 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.85 |
| 76116650 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000635 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.85 |
| 76116650 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000635 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.85 |
| 76116651 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000635 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.85 |
| 76116674 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000635 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.85 |
| 76116676 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000635 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.85 |
| 76116675 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000635 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.85 |
| 76116678 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000635 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.85 |

## Fiabilité et décision
- Observations ghost : 9434 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
