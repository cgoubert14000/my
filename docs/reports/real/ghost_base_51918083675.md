# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-26T13:12:51+00:00 ; durée 301.72 min ; blocs 75411431 → 75501940 (28406 vus)

## Connexion
- Requêtes RPC : 232550 ; erreurs : 111 ; latence p50/p95 : 214.3/1,095.6 ms
- Rafraîchissements d'état : 28405 ; âge des données au dernier bloc : 4.07 s ; changements de frais LP observés (pools à frais dynamiques) : 6144
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 25415 ; cycles déclenchés par événement : 9370 ; avance médiane sur le rafraîchissement multicall : 194 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,576.40 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 376 pools, 219 jetons, 11654 routes
- Par DEX : uniswap_v3 116, aerodrome 148, aerodrome_slipstream 77, pancakeswap_v3 25, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3467 (énumérés 223, par paires 0), mesurés 378, sous le plancher de 10000.0 $ : 2 → gardés 376 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1565.970967, 'cbBTC': 49260.597202, 'AERO': 0.412307}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,364,823 | 1,576.397882 | 75501960 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,464,560 | 0.031987 | 75501960 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,652,105 | 47.937234 | 75501960 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,614,614 | 0.031929 | 75501960 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,902,386 | 1,578.974018 | 75501960 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,589,285 | 0.000020 | 75501960 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,762,421 | 1,578.548407 | 75501960 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,667,071 | 0.031974 | 75501960 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,592,448 | 0.999578 | 75501960 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,481,414 | 2.423269 | 75501960 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,187,578 | 48,575.037290 | 75501960 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 146 | 1,872,312 | 1,578.609371 | 75501960 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,826,034 | 0.000020 | 75501960 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,350,954 | 0.030527 | 75501960 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,339,922 | 0.031935 | 75501960 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,311,714 | 1,462,583.151943 | 75501960 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,267,774 | 47.901374 | 75501960 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,097,219 | 0.863629 | 75501960 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v2 | WETH/USDC | 3000 | 1,085,390 | 1,575.964448 | 75501960 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,056,665 | 87.029185 | 75501960 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,052,913 | 16.545879 | 75501960 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,051,431 | 0.000000 | 75501960 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 556 | 998,046 | 0.000020 | 75501960 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 979,102 | 0.005468 | 75501960 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 929,712 | 479.946246 | 75501960 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 875,966 | 3,824.739845 | 75501960 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 865,578 | 0.000000 | 75501960 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 834,678 | 15,005.307647 | 75501960 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4510 | 831,226 | 21.699612 | 75501960 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 812,946 | 32,980,938.508097 | 75501960 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 725,841 | 0.000020 | 75501960 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 709,359 | 586,345.711072 | 75501960 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 679,325 | 23,248,676.163652 | 75501960 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 674,222 | 1,000.320952 | 75501960 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 653,782 | 0.038292 | 75501960 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 641,050 | 0.011512 | 75501960 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 636,431 | 0.001605 | 75501960 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 616,660 | 0.000003 | 75501960 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | USDC/NOCK | 3000 | 596,890 | 97.832569 | 75501960 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 580,660 | 0.417980 | 75501960 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | ELSA/USDC | 100 | 572,190 | 0.086213 | 75501960 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 533,560 | 0.798265 | 75501960 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 528,976 | 4,293,282.195502 | 75501960 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 510,308 | 1.000825 | 75501960 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 485,554 | 0.028033 | 75501960 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 468,699 | 3,798.221714 | 75501960 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 452,835 | 1,578.971892 | 75501960 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4067 | 438,179 | 589,984.587106 | 75501960 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 407,768 | 353.970104 | 75501960 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 396,318 | 1.948112 | 75501960 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 8 | 384,004 | 1.000756 | 75501960 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 373,684 | 0.000008 | 75501960 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | WETH/USDC | 3000 | 372,875 | 1,580.782270 | 75501960 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome | AWE/USDC | 3000 | 321,203 | 0.042900 | 75501960 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 318,114 | 0.321610 | 75501960 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| uniswap_v3 | WETH/USDC | 100 | 300,648 | 1,578.567086 | 75501960 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| uniswap_v3 | USDC/REPPO | 3000 | 296,454 | 50.752072 | 75501960 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome | WETH/SPX | 10000 | 294,615 | 5,916.961850 | 75501960 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,385 | 1.351522 | 75501960 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 288,131 | 0.031987 | 75501960 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 37773 ; routes examinées : 440206542 ; candidats optimisés : 217053 ; net attendu > 0 : 0 ; dernier cycle 1314.0 ms
- Rejets (moteur) : {'spread_below_threshold': 428565609, 'liquidity_below_min': 7028630, 'negative_expected_net': 217053, 'cycle_budget_exhausted': 22602, 'unquotable': 352, 'borrow_bound_too_small': 33}
- Enregistrements de la session : 3239 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 3239} ; motifs de rejet : {'negative_expected_net': 3239}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 75453880 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 2.295863 USDC | 0.000870 USDC | 0.000000 USDC | 0.003541 USDC | -0.0025 | -11.63 |
| 75453880 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 2.291966 USDC | 0.000868 USDC | 0.000000 USDC | 0.003541 USDC | -0.0025 | -11.66 |
| 75453880 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.001474 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0025 | -11.61 |
| 75453880 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.001473 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0025 | -11.63 |
| 75445225 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.004070 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0028 | -4.86 |
| 75445223 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.004070 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0028 | -4.86 |
| 75445225 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 5.892921 USDC | 0.000208 USDC | 0.000000 USDC | 0.003295 USDC | -0.0028 | -5.24 |
| 75445223 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 5.892921 USDC | 0.000208 USDC | 0.000000 USDC | 0.003295 USDC | -0.0028 | -5.24 |
| 75445225 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.000000 USDC | 0.000000 USDC | 0.003295 USDC | -0.0030 | -32.95 |
| 75445223 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.000000 USDC | 0.000000 USDC | 0.003295 USDC | -0.0030 | -32.95 |

## Fiabilité et décision
- Observations ghost : 9434 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
