# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-24T06:35:01+00:00 ; durée 173.19 min ; blocs 74466639 → 74518610 (14486 vus)

## Connexion
- Requêtes RPC : 109968 ; erreurs : 35 ; latence p50/p95 : 218.7/1,017.3 ms
- Rafraîchissements d'état : 14486 ; âge des données au dernier bloc : 4.14 s ; changements de frais LP observés (pools à frais dynamiques) : 3524
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 12540 ; cycles déclenchés par événement : 5338 ; avance médiane sur le rafraîchissement multicall : 207 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,546.03 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 376 pools, 219 jetons, 11316 routes
- Par DEX : uniswap_v3 116, aerodrome 146, aerodrome_slipstream 78, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 123 (rejetés 2) → 528 jetons ; pools candidats 3462 (énumérés 223, par paires 0), mesurés 378, sous le plancher de 10000.0 $ : 2 → gardés 376 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1529.005059, 'cbBTC': 46972.914434, 'AERO': 0.380206}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,961,085 | 1,546.029378 | 74518610 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 23,648,648 | 0.032355 | 74518610 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,533,435 | 47.572084 | 74518610 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,483,286 | 0.032408 | 74518610 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,909,269 | 0.000021 | 74518610 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,871,317 | 1,545.972987 | 74518610 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,738,596 | 1,545.955133 | 74518610 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,612,034 | 0.032360 | 74518610 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,495,698 | 1.000021 | 74518610 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,392,061 | 2.618433 | 74518610 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,212,912 | 45,657.888433 | 74518610 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 115 | 1,838,045 | 1,545.897113 | 74518610 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,733,613 | 0.000021 | 74518610 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,352,299 | 47.516002 | 74518610 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,343,656 | 0.030923 | 74518610 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,309,284 | 0.032390 | 74518610 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,298,406 | 1,435,759.663234 | 74518610 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,094,103 | 0.866361 | 74518610 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v2 | WETH/USDC | 3000 | 1,074,567 | 1,545.936866 | 74518610 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,061,013 | 86.317257 | 74518610 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,052,999 | 16.537598 | 74518610 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,033,397 | 0.000000 | 74518610 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 980,128 | 0.005587 | 74518610 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 460 | 974,615 | 0.000021 | 74518610 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 914,289 | 474.155446 | 74518610 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | DRB/WETH | 10000 | 875,981 | 0.000000 | 74518610 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/AERO | 3000 | 829,869 | 4,049.016934 | 74518610 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 822,306 | 29,896,835.501473 | 74518610 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 817,286 | 14,640.428520 | 74518610 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 797,787 | 22.951162 | 74518610 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 707,224 | 0.000021 | 74518610 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/TOSHI | 10000 | 702,548 | 21,011,906.813246 | 74518610 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/BRETT | 10000 | 695,835 | 585,935.204099 | 74518610 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 661,325 | 0.012223 | 74518610 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 650,390 | 991.484571 | 74518610 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 631,354 | 0.036127 | 74518610 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 624,781 | 0.001645 | 74518610 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 596,357 | 98.007630 | 74518610 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 591,480 | 0.427817 | 74518610 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | ELSA/USDC | 100 | 573,482 | 0.086607 | 74518610 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 523,410 | 0.797874 | 74518610 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 520,990 | 4,255,015.483650 | 74518610 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 520,600 | 0.000003 | 74518610 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 515,471 | 1.001063 | 74518610 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 464,679 | 0.026217 | 74518610 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 455,383 | 4,022.866584 | 74518610 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 429,681 | 587,731.401711 | 74518610 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 422,176 | 1,546.159938 | 74518610 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 404,799 | 347.966179 | 74518610 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 11 | 386,514 | 1.001009 | 74518610 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 370,255 | 1,550.206658 | 74518610 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/cbZEC | 10000 | 364,367 | 2.143125 | 74518610 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 355,460 | 0.000008 | 74518610 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 325,260 | 0.313417 | 74518610 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | AWE/USDC | 3000 | 317,479 | 0.041912 | 74518610 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | EURC/USDC | 500 | 293,491 | 1.068889 | 74518610 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | USDC/MAI (stable) | 3000 | 293,189 | 1.361146 | 74518610 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 285,670 | 3,281,276.682013 | 74518610 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | WETH/SPX | 10000 | 285,552 | 6,058.171743 | 74518610 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 279,818 | 0.032352 | 74518610 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 19823 ; routes examinées : 224317068 ; candidats optimisés : 18414 ; net attendu > 0 : 0 ; dernier cycle 1303.8 ms
- Rejets (moteur) : {'spread_below_threshold': 218117762, 'liquidity_below_min': 3701401, 'borrow_bound_too_small': 22037, 'negative_expected_net': 18414, 'cycle_budget_exhausted': 502}
- Enregistrements de la session : 4781 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 4781} ; motifs de rejet : {'negative_expected_net': 4781}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 74513625 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 4.039137 USDC | 0.002034 USDC | 0.000000 USDC | 0.003469 USDC | -0.0013 | -3.55 |
| 74513625 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 4.039137 USDC | 0.002034 USDC | 0.000000 USDC | 0.003469 USDC | -0.0013 | -3.55 |
| 74513626 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 4.039137 USDC | 0.002034 USDC | 0.000000 USDC | 0.003469 USDC | -0.0013 | -3.55 |
| 74513627 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 4.039137 USDC | 0.002034 USDC | 0.000000 USDC | 0.003469 USDC | -0.0013 | -3.55 |
| 74513628 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 4.039137 USDC | 0.002034 USDC | 0.000000 USDC | 0.003469 USDC | -0.0013 | -3.55 |
| 74513629 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 4.039137 USDC | 0.002034 USDC | 0.000000 USDC | 0.003469 USDC | -0.0013 | -3.55 |
| 74513630 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 4.039137 USDC | 0.002034 USDC | 0.000000 USDC | 0.003469 USDC | -0.0013 | -3.55 |
| 74513631 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 4.039137 USDC | 0.002034 USDC | 0.000000 USDC | 0.003469 USDC | -0.0013 | -3.55 |
| 74513631 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 4.039137 USDC | 0.002034 USDC | 0.000000 USDC | 0.003469 USDC | -0.0013 | -3.55 |
| 74513648 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 4.039137 USDC | 0.002034 USDC | 0.000000 USDC | 0.003470 USDC | -0.0013 | -3.56 |

## Fiabilité et décision
- Observations ghost : 9424 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
