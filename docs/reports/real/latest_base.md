# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-26T22:41:37+00:00 ; durée 170.68 min ; blocs 75621377 → 75672594 (15902 vus)

## Connexion
- Requêtes RPC : 131174 ; erreurs : 0 ; latence p50/p95 : 240.5/1,003.0 ms
- Rafraîchissements d'état : 15902 ; âge des données au dernier bloc : 3.36 s ; changements de frais LP observés (pools à frais dynamiques) : 3228
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 13745 ; cycles déclenchés par événement : 4599 ; avance médiane sur le rafraîchissement multicall : 193 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,570.89 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 375 pools, 219 jetons, 11650 routes
- Par DEX : uniswap_v3 114, aerodrome 149, aerodrome_slipstream 77, pancakeswap_v3 25, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 125 (rejetés 2) → 530 jetons ; pools candidats 3475 (énumérés 224, par paires 0), mesurés 377, sous le plancher de 10000.0 $ : 2 → gardés 375 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1578.613533, 'cbBTC': 49424.916894, 'AERO': 0.408274}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,175,407 | 1,570.890505 | 75672594 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,382,751 | 0.031975 | 75672594 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,680,509 | 47.251440 | 75672594 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,586,023 | 0.031929 | 75672594 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,923,528 | 1,571.795737 | 75672594 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,548,560 | 0.000020 | 75672594 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,771,263 | 1,571.624744 | 75672594 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,657,225 | 0.031980 | 75672594 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,584,993 | 0.998714 | 75672594 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,464,911 | 2.447045 | 75672594 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,159,092 | 49,517.431633 | 75672594 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 185 | 1,865,929 | 1,571.611091 | 75672594 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,821,645 | 0.000020 | 75672594 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,356,182 | 0.030252 | 75672594 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,334,521 | 0.031935 | 75672594 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,308,272 | 1,460,035.056995 | 75672594 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,266,731 | 47.446798 | 75672594 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,097,200 | 0.863662 | 75672594 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v2 | WETH/USDC | 3000 | 1,083,506 | 1,571.350277 | 75672594 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,050,027 | 0.000000 | 75672594 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,046,448 | 16.821950 | 75672594 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,046,280 | 88.765375 | 75672594 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 520 | 995,044 | 0.000020 | 75672594 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 961,975 | 0.005415 | 75672594 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 926,670 | 479.558873 | 75672594 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 869,855 | 3,838.397291 | 75672594 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 841,916 | 0.000000 | 75672594 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 832,253 | 15,004.500713 | 75672594 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 816,548 | 31,922,288.851316 | 75672594 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 790,171 | 23.319145 | 75672594 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 723,578 | 0.000020 | 75672594 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 701,026 | 601,240.988189 | 75672594 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 681,003 | 23,039,143.586767 | 75672594 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 672,905 | 997.969719 | 75672594 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 657,361 | 0.038663 | 75672594 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 634,088 | 0.001603 | 75672594 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 630,534 | 0.011159 | 75672594 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | TIG/USDC | 10000 | 575,139 | 0.409998 | 75672594 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | USDC/NOCK | 3000 | 574,366 | 105.656097 | 75672594 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 570,063 | 0.085697 | 75672594 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 560,925 | 0.000003 | 75672594 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 531,696 | 0.798265 | 75672594 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 523,844 | 4,347,741.230411 | 75672594 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 507,959 | 1.000925 | 75672594 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 477,211 | 0.027325 | 75672594 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 465,600 | 3,839.595587 | 75672594 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 451,450 | 1,571.046674 | 75672594 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 430,956 | 604,920.407223 | 75672594 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 407,338 | 352.541662 | 75672594 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 396,181 | 1.953728 | 75672594 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 8 | 383,891 | 1.000953 | 75672594 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 372,207 | 1,574.962400 | 75672594 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 371,695 | 0.000008 | 75672594 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 320,107 | 0.042608 | 75672594 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 316,966 | 0.321015 | 75672594 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| uniswap_v3 | WETH/USDC | 100 | 295,531 | 1,571.694884 | 75672594 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,385 | 1.351522 | 75672594 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/MORPHO | 10000 | 291,220 | 0.633977 | 75672594 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 287,166 | 0.031970 | 75672594 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | USDC/REPPO | 3000 | 284,646 | 56.106037 | 75672594 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |

## Recherche d'opportunités
- Cycles : 20500 ; routes examinées : 238825000 ; candidats optimisés : 195525 ; net attendu > 0 : 0 ; dernier cycle 1677.5 ms
- Rejets (moteur) : {'spread_below_threshold': 233307246, 'liquidity_below_min': 2987381, 'negative_expected_net': 195525, 'borrow_bound_too_small': 21890, 'unquotable': 20086, 'cycle_budget_exhausted': 15382}
- Enregistrements de la session : 75060 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 75060} ; motifs de rejet : {'negative_expected_net': 75060}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 75631500 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 3.653583 USDC | 0.001582 USDC | 0.000000 USDC | 0.003547 USDC | -0.0018 | -5.38 |
| 75631337 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 3.653583 USDC | 0.001582 USDC | 0.000000 USDC | 0.003548 USDC | -0.0018 | -5.38 |
| 75631338 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 3.653583 USDC | 0.001582 USDC | 0.000000 USDC | 0.003548 USDC | -0.0018 | -5.38 |
| 75631339 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 3.653583 USDC | 0.001582 USDC | 0.000000 USDC | 0.003548 USDC | -0.0018 | -5.38 |
| 75631340 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 3.653583 USDC | 0.001582 USDC | 0.000000 USDC | 0.003548 USDC | -0.0018 | -5.38 |
| 75631363 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 3.653583 USDC | 0.001582 USDC | 0.000000 USDC | 0.003548 USDC | -0.0018 | -5.38 |
| 75631365 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 3.653583 USDC | 0.001582 USDC | 0.000000 USDC | 0.003548 USDC | -0.0018 | -5.38 |
| 75631364 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 3.653583 USDC | 0.001582 USDC | 0.000000 USDC | 0.003548 USDC | -0.0018 | -5.38 |
| 75631365 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 3.653583 USDC | 0.001582 USDC | 0.000000 USDC | 0.003548 USDC | -0.0018 | -5.38 |
| 75631366 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 3.653583 USDC | 0.001582 USDC | 0.000000 USDC | 0.003548 USDC | -0.0018 | -5.38 |

## Fiabilité et décision
- Observations ghost : 9434 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
