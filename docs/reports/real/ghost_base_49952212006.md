# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-17T07:19:01+00:00 ; durée 323.22 min ; blocs 71410840 → 71507805 (31402 vus)

## Connexion
- Requêtes RPC : 265078 ; erreurs : 88 ; latence p50/p95 : 140.1/1,163.0 ms
- Rafraîchissements d'état : 31402 ; âge des données au dernier bloc : 4.69 s ; changements de frais LP observés (pools à frais dynamiques) : 8825
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 30940 ; cycles déclenchés par événement : 10464 ; avance médiane sur le rafraîchissement multicall : 140 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,404.02 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 223 jetons, 11322 routes
- Par DEX : uniswap_v3 116, aerodrome 148, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 125 (rejetés 2) → 530 jetons ; pools candidats 3487 (énumérés 228, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1391.398328, 'cbBTC': 44976.70433, 'AERO': 0.332822}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,594,121 | 1,404.018532 | 71507806 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,070,415 | 0.031162 | 71507806 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,370,958 | 54.865700 | 71507806 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,922,620 | 0.031091 | 71507806 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,116,104 | 1,405.695823 | 71507806 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,922,792 | 0.000022 | 71507806 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,812,062 | 0.031163 | 71507806 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,449,589 | 1,406.096199 | 71507806 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,370,739 | 0.998518 | 71507806 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,308,155 | 3.005816 | 71507806 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,096,739 | 41,948.547381 | 71507806 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,717,491 | 1,405.822287 | 71507806 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,566,039 | 0.000022 | 71507806 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,313,481 | 1,157,085.488234 | 71507806 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,235,786 | 0.031105 | 71507806 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,206,735 | 54.948077 | 71507806 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,205,573 | 0.039005 | 71507806 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,073,465 | 84.326409 | 71507806 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,046,301 | 16.816249 | 71507806 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,023,925 | 1,404.368555 | 71507806 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 991,701 | 0.000000 | 71507806 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 967,986 | 0.006245 | 71507806 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 448 | 966,119 | 0.000022 | 71507806 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 848,812 | 436.350107 | 71507806 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 783,496 | 13,991.407907 | 71507806 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 779,208 | 4,219.521491 | 71507806 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | USDC/SAPIEN | 4870 | 761,850 | 24.267668 | 71507806 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 729,754 | 32,049,751.157329 | 71507806 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 712,027 | 0.000000 | 71507806 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 667,204 | 0.000022 | 71507806 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | ELSA/USDC | 100 | 642,657 | 0.107237 | 71507806 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/BRETT | 10000 | 641,202 | 561,269.005507 | 71507806 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 623,565 | 22,014,353.341923 | 71507806 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 623,299 | 0.873452 | 71507806 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | USDC/NOCK | 3000 | 610,213 | 93.607232 | 71507806 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 602,489 | 0.033581 | 71507806 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 601,386 | 0.010144 | 71507806 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 586,509 | 0.001631 | 71507806 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 579,757 | 1,016.281492 | 71507806 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | CRV/cbBTC | 3000 | 541,071 | 0.000003 | 71507806 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 480,533 | 0.283177 | 71507806 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 475,449 | 4,206,545.400307 | 71507806 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 474,995 | 0.799116 | 71507806 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | FLOCK/USDC | 3000 | 469,248 | 0.026651 | 71507806 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 407,943 | 4,187.802898 | 71507806 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 400,481 | 1,405.258704 | 71507806 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 398,653 | 557,949.885949 | 71507806 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 8 | 371,203 | 1.000968 | 71507806 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 357,737 | 1,409.646739 | 71507806 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 352,542 | 355.618418 | 71507806 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 334,499 | 2.124696 | 71507806 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 329,081 | 0.000007 | 71507806 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 321,773 | 0.043053 | 71507806 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 316,893 | 1.000956 | 71507806 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71507806 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 274,299 | 5,978.378535 | 71507806 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 8409 | 270,623 | 54.870047 | 71507806 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 258,512 | 30.849865 | 71507806 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| uniswap_v3 | WETH/USDC | 100 | 257,273 | 1,406.096199 | 71507806 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | DOLA/USDC (stable) | 3000 | 250,803 | 0.691325 | 71507806 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 41865 ; routes examinées : 473995530 ; candidats optimisés : 270976 ; net attendu > 0 : 0 ; dernier cycle 1810.6 ms
- Rejets (moteur) : {'spread_below_threshold': 461266722, 'liquidity_below_min': 7483132, 'negative_expected_net': 270976, 'unquotable': 134146, 'borrow_bound_too_small': 43532, 'cycle_budget_exhausted': 27305}
- Enregistrements de la session : 66246 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 66246} ; motifs de rejet : {'negative_expected_net': 66246}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 71474895 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 5.540320 USDC | 0.003757 USDC | 0.000000 USDC | 0.004205 USDC | -0.0004 | -0.81 |
| 71474896 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 5.540320 USDC | 0.003757 USDC | 0.000000 USDC | 0.004205 USDC | -0.0004 | -0.81 |
| 71474897 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 5.540320 USDC | 0.003757 USDC | 0.000000 USDC | 0.004205 USDC | -0.0004 | -0.81 |
| 71474895 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.004009 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | -0.0004 | -0.82 |
| 71474896 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.004009 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | -0.0004 | -0.82 |
| 71474897 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.004009 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | -0.0004 | -0.82 |
| 71504754 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 56.224940 USDC | 0.002320 USDC | 0.000000 USDC | 0.003157 USDC | -0.0008 | -0.15 |
| 71504755 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 56.224940 USDC | 0.002320 USDC | 0.000000 USDC | 0.003157 USDC | -0.0008 | -0.15 |
| 71504754 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.040700 WETH | 0.000002 WETH | 0.000000 WETH | 0.000002 WETH | -0.0008 | -0.15 |
| 71504755 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.040700 WETH | 0.000002 WETH | 0.000000 WETH | 0.000002 WETH | -0.0008 | -0.15 |

## Fiabilité et décision
- Observations ghost : 9328 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
