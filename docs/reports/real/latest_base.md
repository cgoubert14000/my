# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-23T17:36:53+00:00 ; durée 97.66 min ; blocs 74255861 → 74285156 (4622 vus)

## Connexion
- Requêtes RPC : 55008 ; erreurs : 190 ; latence p50/p95 : 309.7/1,435.2 ms
- Rafraîchissements d'état : 4622 ; âge des données au dernier bloc : 7.11 s ; changements de frais LP observés (pools à frais dynamiques) : 2388
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 2779 ; cycles déclenchés par événement : 980 ; avance médiane sur le rafraîchissement multicall : 249 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,506.21 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 376 pools, 220 jetons, 11220 routes
- Par DEX : uniswap_v3 116, aerodrome 146, aerodrome_slipstream 78, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 123 (rejetés 2) → 528 jetons ; pools candidats 3462 (énumérés 223, par paires 0), mesurés 378, sous le plancher de 10000.0 $ : 2 → gardés 376 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1495.936562, 'cbBTC': 46577.593279, 'AERO': 0.373052}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,065,290 | 1,506.206950 | 74285175 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 23,052,174 | 0.032186 | 74285175 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,142,846 | 50.226088 | 74285175 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,332,016 | 0.032149 | 74285175 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,758,357 | 1,504.954981 | 74285175 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,726,483 | 0.000021 | 74285175 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,675,280 | 1,505.396798 | 74285175 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,590,256 | 0.032192 | 74285175 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,458,741 | 1.000003 | 74285175 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,367,794 | 2.674155 | 74285175 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,175,881 | 44,827.287609 | 74285175 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,799,523 | 1,505.324452 | 74285175 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,702,059 | 0.000021 | 74285175 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,934 | 0.866648 | 74285175 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,310,366 | 50.292648 | 74285175 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,294,671 | 0.033291 | 74285175 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,279,988 | 0.032136 | 74285175 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,265,397 | 1,434,773.383406 | 74285175 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome | USDC/SEND | 3000 | 1,062,411 | 86.090280 | 74285175 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,060,603 | 1,506.733167 | 74285175 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,048,599 | 16.723722 | 74285175 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 995,827 | 0.000000 | 74285175 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 592 | 956,803 | 0.000021 | 74285175 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 955,816 | 0.005652 | 74285175 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 893,848 | 467.116297 | 74285175 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | DRB/WETH | 10000 | 843,074 | 0.000000 | 74285175 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 827,764 | 27,734,984.700623 | 74285175 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | WETH/AERO | 3000 | 810,913 | 4,029.525586 | 74285175 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 803,585 | 14,516.251599 | 74285175 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4520 | 767,933 | 24.208436 | 74285175 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 680,147 | 0.000021 | 74285175 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 679,557 | 581,706.278224 | 74285175 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 669,318 | 0.012509 | 74285175 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 637,124 | 23,904,734.481876 | 74285175 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 634,048 | 0.036383 | 74285175 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/MORPHO | 3000 | 631,319 | 982.429017 | 74285175 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 613,257 | 0.001653 | 74285175 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 586,678 | 101.268030 | 74285175 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 571,978 | 0.086241 | 74285175 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | TIG/USDC | 10000 | 547,181 | 0.366888 | 74285175 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 525,060 | 0.000003 | 74285175 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 520,306 | 1.001469 | 74285175 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 513,555 | 4,156,003.012824 | 74285175 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 509,928 | 0.797874 | 74285175 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | FLOCK/USDC | 3000 | 455,917 | 0.025504 | 74285175 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 444,792 | 4,010.066399 | 74285175 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 420,185 | 583,155.084780 | 74285175 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 413,839 | 1,504.983392 | 74285175 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 390,168 | 353.980658 | 74285175 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 11 | 386,385 | 1.001416 | 74285175 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 365,471 | 1,509.626212 | 74285175 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/cbZEC | 10000 | 351,094 | 2.153395 | 74285175 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 347,909 | 0.000008 | 74285175 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | EURC/USDC | 500 | 318,918 | 1.067333 | 74285175 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | AWE/USDC | 3000 | 317,755 | 0.041985 | 74285175 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 297,461 | 1.356523 | 74285175 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 284,572 | 3,145,363.152421 | 74285175 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | WETH/SPX | 10000 | 278,463 | 6,046.578384 | 74285175 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/REPPO | 3000 | 276,600 | 59.914597 | 74285175 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 273,747 | 0.032184 | 74285175 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 5601 ; routes examinées : 62843220 ; candidats optimisés : 32137 ; net attendu > 0 : 0 ; dernier cycle 553.8 ms
- Rejets (moteur) : {'spread_below_threshold': 60756971, 'liquidity_below_min': 1248381, 'negative_expected_net': 32137, 'borrow_bound_too_small': 6848}
- Enregistrements de la session : 2769 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 2769} ; motifs de rejet : {'negative_expected_net': 2769}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 74270688 | USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 4.754528 USDC | 0.001605 USDC | 0.000000 USDC | 0.004355 USDC | -0.0025 | -5.78 |
| 74270688 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH | 0.003195 WETH | 0.000001 WETH | 0.000000 WETH | 0.000003 WETH | -0.0025 | -5.74 |
| 74270688 | USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 4.775975 USDC | 0.001560 USDC | 0.000000 USDC | 0.004355 USDC | -0.0026 | -5.85 |
| 74270688 | WETH→[uniswap_v3]→USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH | 0.003197 WETH | 0.000001 WETH | 0.000000 WETH | 0.000003 WETH | -0.0026 | -5.83 |
| 74270688 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000050 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0026 | -11.95 |
| 74270688 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 4.205712 USDC | 0.000607 USDC | 0.000000 USDC | 0.003411 USDC | -0.0026 | -6.67 |
| 74262543 | USDC→[uniswap_v3]→REPPO→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 7.140637 USDC | 0.001668 USDC | 0.000000 USDC | 0.004589 USDC | -0.0027 | -4.09 |
| 74262543 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→REPPO→[uniswap_v3]→WETH | 0.004808 WETH | 0.000001 WETH | 0.000000 WETH | 0.000003 WETH | -0.0027 | -4.06 |
| 74270638 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 2.821689 USDC | 0.000424 USDC | 0.000000 USDC | 0.003396 USDC | -0.0027 | -10.53 |
| 74270638 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.001900 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0027 | -10.43 |

## Fiabilité et décision
- Observations ghost : 9424 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
