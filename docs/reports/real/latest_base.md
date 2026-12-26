# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-26T12:51:22+00:00 ; durée 280.25 min ; blocs 75411431 → 75495503 (26461 vus)

## Connexion
- Requêtes RPC : 215725 ; erreurs : 111 ; latence p50/p95 : 179.8/1,100.0 ms
- Rafraîchissements d'état : 26460 ; âge des données au dernier bloc : 6.85 s ; changements de frais LP observés (pools à frais dynamiques) : 5494
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 23342 ; cycles déclenchés par événement : 8720 ; avance médiane sur le rafraîchissement multicall : 193 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,572.86 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 376 pools, 219 jetons, 11654 routes
- Par DEX : uniswap_v3 116, aerodrome 148, aerodrome_slipstream 77, pancakeswap_v3 25, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3467 (énumérés 223, par paires 0), mesurés 378, sous le plancher de 10000.0 $ : 2 → gardés 376 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1565.970967, 'cbBTC': 49260.597202, 'AERO': 0.412307}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,241,083 | 1,572.858022 | 75495519 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,434,603 | 0.031928 | 75495519 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,633,778 | 47.951596 | 75495519 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,607,023 | 0.031922 | 75495519 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,897,035 | 1,571.932406 | 75495519 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,581,503 | 0.000020 | 75495519 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,759,448 | 1,571.536894 | 75495519 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,663,596 | 0.031934 | 75495519 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,591,407 | 0.999578 | 75495519 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,475,829 | 2.434213 | 75495519 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,183,819 | 48,523.750042 | 75495519 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 107 | 1,868,860 | 1,571.545855 | 75495519 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,825,588 | 0.000020 | 75495519 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,349,577 | 0.030667 | 75495519 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,338,949 | 0.031934 | 75495519 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,308,769 | 1,462,583.151943 | 75495519 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,264,856 | 47.901374 | 75495519 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,097,219 | 0.863629 | 75495519 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v2 | WETH/USDC | 3000 | 1,084,169 | 1,572.889668 | 75495519 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,056,665 | 87.029185 | 75495519 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,051,761 | 16.594387 | 75495519 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,049,070 | 0.000000 | 75495519 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 400 | 997,699 | 0.000020 | 75495519 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 973,640 | 0.005468 | 75495519 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 927,812 | 479.551454 | 75495519 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 872,842 | 3,825.999552 | 75495519 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 863,633 | 0.000000 | 75495519 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 833,971 | 15,005.307647 | 75495519 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4560 | 829,596 | 21.760258 | 75495519 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 807,593 | 33,052,305.625466 | 75495519 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 725,588 | 0.000020 | 75495519 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 707,977 | 585,822.917769 | 75495519 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 677,799 | 23,248,676.163652 | 75495519 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 669,096 | 1,000.287477 | 75495519 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 655,008 | 0.038416 | 75495519 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 641,660 | 0.011533 | 75495519 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 635,812 | 0.001603 | 75495519 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 596,890 | 97.832569 | 75495519 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | CRV/cbBTC | 3000 | 587,534 | 0.000003 | 75495519 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 580,660 | 0.417980 | 75495519 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | ELSA/USDC | 100 | 571,857 | 0.086129 | 75495519 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 532,163 | 0.798864 | 75495519 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 525,916 | 4,323,852.461963 | 75495519 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 510,308 | 1.000827 | 75495519 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 485,867 | 0.028060 | 75495519 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 467,121 | 3,798.221714 | 75495519 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 452,136 | 1,571.727183 | 75495519 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4043 | 437,395 | 587,321.629090 | 75495519 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 406,859 | 353.960163 | 75495519 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 395,428 | 1.948112 | 75495519 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 8 | 384,003 | 1.000792 | 75495519 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 372,960 | 0.000008 | 75495519 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | WETH/USDC | 3000 | 372,456 | 1,576.229292 | 75495519 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome | AWE/USDC | 3000 | 320,811 | 0.042796 | 75495519 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 317,742 | 0.321045 | 75495519 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| uniswap_v3 | WETH/USDC | 100 | 300,472 | 1,571.511220 | 75495519 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,385 | 1.351522 | 75495519 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 294,060 | 5,912.648763 | 75495519 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 287,902 | 0.031930 | 75495519 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | WETH/DEGEN | 3000 | 284,840 | 3,414,699.390385 | 75495519 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |

## Recherche d'opportunités
- Cycles : 35179 ; routes examinées : 409976066 ; candidats optimisés : 196826 ; net attendu > 0 : 0 ; dernier cycle 1344.4 ms
- Rejets (moteur) : {'spread_below_threshold': 399125814, 'liquidity_below_min': 6590008, 'negative_expected_net': 196826, 'cycle_budget_exhausted': 20060, 'unquotable': 352, 'borrow_bound_too_small': 33}
- Enregistrements de la session : 3112 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 3112} ; motifs de rejet : {'negative_expected_net': 3112}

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
