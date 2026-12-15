# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-15T10:22:08+00:00 ; durée 57.7 min ; blocs 70681433 → 70698726 (6150 vus)

## Connexion
- Requêtes RPC : 53046 ; erreurs : 35 ; latence p50/p95 : 85.9/780.9 ms
- Rafraîchissements d'état : 6150 ; âge des données au dernier bloc : 7.98 s ; changements de frais LP observés (pools à frais dynamiques) : 2439
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 2960 ; cycles déclenchés par événement : 812 ; avance médiane sur le rafraîchissement multicall : 113 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,377.36 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 372 pools, 223 jetons, 10630 routes
- Par DEX : uniswap_v3 108, aerodrome 149, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3500 (énumérés 228, par paires 0), mesurés 374, sous le plancher de 10000.0 $ : 2 → gardés 372 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1371.686997, 'cbBTC': 44602.914816, 'AERO': 0.317281}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 67,662,587 | 1,377.357873 | 70698754 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,702,617 | 0.030578 | 70698754 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 5,886,278 | 62.953467 | 70698754 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,828,280 | 0.030640 | 70698754 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 3,917,093 | 1,380.836742 | 70698754 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,689,983 | 0.000022 | 70698754 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,785,390 | 0.030568 | 70698754 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,369,794 | 0.999157 | 70698754 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,321,469 | 1,380.966479 | 70698754 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,294,997 | 3.119136 | 70698754 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,086,436 | 40,770.368940 | 70698754 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 200 | 1,645,189 | 1,380.801854 | 70698754 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,593,950 | 0.000022 | 70698754 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,278,106 | 1,176,053.017419 | 70698754 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,224,032 | 0.030627 | 70698754 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,110,859 | 63.061933 | 70698754 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,091,650 | 0.866151 | 70698754 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,070,062 | 15.839905 | 70698754 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | USDC/VVV | 3000 | 1,065,120 | 0.045758 | 70698754 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,044,010 | 89.151880 | 70698754 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,013,793 | 1,377.479103 | 70698754 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 977,044 | 0.000000 | 70698754 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 918,319 | 0.000022 | 70698754 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 907,835 | 0.005921 | 70698754 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 823,176 | 458.790870 | 70698754 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 775,176 | 4,304.957257 | 70698754 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | USDC/SAPIEN | 4960 | 774,422 | 23.559491 | 70698754 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 760,560 | 14,979.547828 | 70698754 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 711,030 | 32,627,971.574572 | 70698754 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 679,313 | 0.000000 | 70698754 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 667,723 | 0.000022 | 70698754 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 643,547 | 84.161170 | 70698754 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 635,879 | 0.105176 | 70698754 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/BRETT | 10000 | 629,126 | 560,903.325322 | 70698754 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | QUID/USDC | 100 | 605,775 | 0.033869 | 70698754 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 605,087 | 22,424,570.076166 | 70698754 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 589,100 | 0.009769 | 70698754 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 583,566 | 0.001616 | 70698754 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 532,877 | 1,081.522572 | 70698754 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 481,630 | 0.284620 | 70698754 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 465,862 | 0.799504 | 70698754 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 462,685 | 4,272,780.011975 | 70698754 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 451,406 | 0.000003 | 70698754 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 443,159 | 0.024562 | 70698754 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 403,332 | 1,380.933123 | 70698754 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 401,874 | 4,300.291333 | 70698754 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4058 | 390,866 | 558,673.310701 | 70698754 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/USDC | 3000 | 355,050 | 1,381.340633 | 70698754 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 343,749 | 364.531868 | 70698754 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 328,428 | 2.199882 | 70698754 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 319,853 | 0.000007 | 70698754 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 316,411 | 1.001851 | 70698754 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 308,031 | 0.039454 | 70698754 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 296,273 | 1.391627 | 70698754 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 281,726 | 0.030570 | 70698754 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | WETH/SPX | 10000 | 277,549 | 6,023.943045 | 70698754 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 265,929 | 2,976,396.769051 | 70698754 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 257,447 | 31.105496 | 70698754 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| uniswap_v3 | WETH/USDC | 100 | 255,299 | 1,380.935505 | 70698754 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome_slipstream | WETH/VVV | 8409 | 254,347 | 62.988946 | 70698754 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 6961 ; routes examinées : 73995430 ; candidats optimisés : 18326 ; net attendu > 0 : 0 ; dernier cycle 1385.8 ms
- Rejets (moteur) : {'spread_below_threshold': 71356813, 'liquidity_below_min': 1553006, 'unquotable': 105676, 'negative_expected_net': 18326, 'borrow_bound_too_small': 6989, 'cycle_budget_exhausted': 3624}
- Enregistrements de la session : 2780 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 2780} ; motifs de rejet : {'negative_expected_net': 2780}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 70693157 | WETH→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.006150 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | -0.0004 | -0.50 |
| 70693158 | WETH→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.006150 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | -0.0004 | -0.50 |
| 70693159 | WETH→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.006150 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | -0.0004 | -0.50 |
| 70693160 | WETH→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.006150 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | -0.0004 | -0.50 |
| 70693161 | WETH→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.006150 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | -0.0004 | -0.50 |
| 70693162 | WETH→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.006150 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | -0.0004 | -0.50 |
| 70693163 | WETH→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.006150 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | -0.0004 | -0.50 |
| 70693164 | WETH→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.006150 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | -0.0004 | -0.50 |
| 70693165 | WETH→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.006150 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | -0.0004 | -0.50 |
| 70693166 | WETH→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.006150 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | -0.0004 | -0.50 |

## Fiabilité et décision
- Observations ghost : 9302 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
