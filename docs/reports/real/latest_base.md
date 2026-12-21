# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-21T08:23:49+00:00 ; durée 207.97 min ; blocs 73192851 → 73255245 (11349 vus)

## Connexion
- Requêtes RPC : 135204 ; erreurs : 38 ; latence p50/p95 : 472.4/1,218.4 ms
- Rafraîchissements d'état : 11349 ; âge des données au dernier bloc : 5.81 s ; changements de frais LP observés (pools à frais dynamiques) : 4985
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 6157 ; cycles déclenchés par événement : 2438 ; avance médiane sur le rafraîchissement multicall : 171 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,507.31 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 384 pools, 222 jetons, 12068 routes
- Par DEX : uniswap_v3 117, aerodrome 148, aerodrome_slipstream 83, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 125 (rejetés 2) → 530 jetons ; pools candidats 3477 (énumérés 228, par paires 0), mesurés 386, sous le plancher de 10000.0 $ : 2 → gardés 384 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1505.810805, 'cbBTC': 45604.934683, 'AERO': 0.39972}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,003,327 | 1,507.308582 | 73255269 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,982,998 | 0.033016 | 73255269 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,190,966 | 49.630798 | 73255269 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,398,851 | 0.033059 | 73255269 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,654,575 | 1,504.545620 | 73255269 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,489,711 | 0.000022 | 73255269 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,677,210 | 0.033018 | 73255269 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,643,446 | 1,504.856835 | 73255269 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,482,831 | 2.493565 | 73255269 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,398,747 | 1.000003 | 73255269 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,181,911 | 44,645.084791 | 73255269 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 154 | 1,784,975 | 1,504.775367 | 73255269 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,616,244 | 0.000022 | 73255269 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,361,710 | 0.866677 | 73255269 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,340,341 | 1,280,681.029476 | 73255269 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,291,042 | 49.598817 | 73255269 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,266,918 | 0.033078 | 73255269 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,255,368 | 0.032816 | 73255269 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,060,482 | 1,507.543507 | 73255269 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,053,586 | 87.538555 | 73255269 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,017,124 | 18.174017 | 73255269 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,000,472 | 0.000000 | 73255269 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 484 | 929,348 | 0.000022 | 73255269 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 926,684 | 0.005380 | 73255269 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 892,735 | 479.538265 | 73255269 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 843,028 | 3,770.748886 | 73255269 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 807,196 | 0.000000 | 73255269 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 784,371 | 31,923,814.538149 | 73255269 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 783,094 | 14,524.626494 | 73255269 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 706,383 | 27.046212 | 73255269 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/BRETT | 10000 | 676,192 | 591,671.934556 | 73255269 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 666,446 | 0.000022 | 73255269 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 640,176 | 0.011481 | 73255269 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 629,558 | 24,384,087.181248 | 73255269 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 621,403 | 0.100390 | 73255269 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/MORPHO | 3000 | 621,096 | 917.283256 | 73255269 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 620,587 | 90.503898 | 73255269 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 608,261 | 0.034075 | 73255269 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 604,321 | 0.001686 | 73255269 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 589,253 | 0.000003 | 73255269 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 576,440 | 0.407753 | 73255269 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 543,086 | 1.000982 | 73255269 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 510,136 | 0.798482 | 73255269 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 499,335 | 4,398,229.581493 | 73255269 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 461,980 | 3,759.595720 | 73255269 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 450,809 | 0.025122 | 73255269 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 419,459 | 1,504.463855 | 73255269 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4052 | 416,666 | 591,304.005513 | 73255269 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 377,430 | 341.729742 | 73255269 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 11 | 372,581 | 1.001061 | 73255269 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 369,742 | 1,508.549182 | 73255269 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 350,742 | 0.000009 | 73255269 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 311,521 | 0.040353 | 73255269 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | WETH/cbZEC | 10000 | 310,259 | 2.325274 | 73255269 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/MORPHO | 10000 | 301,541 | 0.603069 | 73255269 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,493 | 1.357931 | 73255269 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 290,586 | 6,139.621915 | 73255269 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 285,804 | 3,118,202.397769 | 73255269 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/AERO | 10000 | 277,428 | 3,763.279937 | 73255269 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |
| uniswap_v3 | EURC/USDC | 500 | 267,804 | 1.067689 | 73255269 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |

## Recherche d'opportunités
- Cycles : 13786 ; routes examinées : 166369448 ; candidats optimisés : 91878 ; net attendu > 0 : 0 ; dernier cycle 297.5 ms
- Rejets (moteur) : {'spread_below_threshold': 162106627, 'liquidity_below_min': 2382623, 'borrow_bound_too_small': 317439, 'negative_expected_net': 91878, 'cycle_budget_exhausted': 123}
- Enregistrements de la session : 10693 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 10693} ; motifs de rejet : {'negative_expected_net': 10693}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 73247355 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 12.888135 USDC | 0.000933 USDC | 0.000000 USDC | 0.003207 USDC | -0.0021 | -1.76 |
| 73247355 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.008593 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0021 | -1.74 |
| 73248911 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000262 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0021 | -1.91 |
| 73247975 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 4.445191 USDC | 0.001113 USDC | 0.000000 USDC | 0.003418 USDC | -0.0021 | -5.19 |
| 73247975 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.002986 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0021 | -5.08 |
| 73247999 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 4.448321 USDC | 0.001082 USDC | 0.000000 USDC | 0.003418 USDC | -0.0021 | -5.25 |
| 73247999 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.002913 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -5.28 |
| 73247355 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 11.815976 USDC | 0.000861 USDC | 0.000000 USDC | 0.003207 USDC | -0.0022 | -1.99 |
| 73247355 | WETH→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.007938 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -1.95 |
| 73248502 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 2.877038 USDC | 0.001055 USDC | 0.000000 USDC | 0.003416 USDC | -0.0022 | -8.21 |

## Fiabilité et décision
- Observations ghost : 9369 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
