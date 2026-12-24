# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-24T07:48:12+00:00 ; durée 246.38 min ; blocs 74466639 → 74540555 (20357 vus)

## Connexion
- Requêtes RPC : 157846 ; erreurs : 35 ; latence p50/p95 : 296.4/1,223.9 ms
- Rafraîchissements d'état : 20357 ; âge des données au dernier bloc : 6.07 s ; changements de frais LP observés (pools à frais dynamiques) : 5564
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 18284 ; cycles déclenchés par événement : 7589 ; avance médiane sur le rafraîchissement multicall : 211 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,549.16 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 376 pools, 219 jetons, 11316 routes
- Par DEX : uniswap_v3 116, aerodrome 146, aerodrome_slipstream 78, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 123 (rejetés 2) → 528 jetons ; pools candidats 3462 (énumérés 223, par paires 0), mesurés 378, sous le plancher de 10000.0 $ : 2 → gardés 376 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1529.005059, 'cbBTC': 46972.914434, 'AERO': 0.380206}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,650,634 | 1,549.164682 | 74540574 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 23,747,708 | 0.032454 | 74540574 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,613,430 | 46.766752 | 74540574 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,483,114 | 0.032408 | 74540574 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,879,840 | 1,550.038965 | 74540574 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,636,815 | 0.000021 | 74540574 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,743,222 | 1,550.408747 | 74540574 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,612,643 | 0.032444 | 74540574 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,493,172 | 1.000021 | 74540574 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,408,599 | 2.582601 | 74540574 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,218,952 | 45,594.032967 | 74540574 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 138 | 1,841,291 | 1,550.369080 | 74540574 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,732,506 | 0.000021 | 74540574 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,357,220 | 46.834773 | 74540574 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,354,210 | 0.030009 | 74540574 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,309,175 | 0.032398 | 74540574 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,301,039 | 1,435,759.663234 | 74540574 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,095,390 | 0.866361 | 74540574 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v2 | WETH/USDC | 3000 | 1,075,662 | 1,548.935971 | 74540574 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,061,013 | 86.317257 | 74540574 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,053,205 | 16.529000 | 74540574 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,038,242 | 0.000000 | 74540574 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 982,941 | 0.005579 | 74540574 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 973,767 | 0.000021 | 74540574 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 916,304 | 473.826572 | 74540574 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | DRB/WETH | 10000 | 879,365 | 0.000000 | 74540574 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/AERO | 3000 | 838,072 | 4,005.700876 | 74540574 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 817,743 | 14,622.508363 | 74540574 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 810,136 | 31,332,952.481582 | 74540574 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 796,371 | 23.009086 | 74540574 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 706,613 | 0.000021 | 74540574 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 697,246 | 585,935.204099 | 74540574 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 687,212 | 21,919,145.660598 | 74540574 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 665,780 | 0.012381 | 74540574 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 645,559 | 0.037491 | 74540574 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/MORPHO | 3000 | 643,148 | 1,013.816976 | 74540574 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 624,119 | 0.001645 | 74540574 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 600,059 | 96.802041 | 74540574 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 592,398 | 0.429103 | 74540574 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | ELSA/USDC | 100 | 570,561 | 0.085864 | 74540574 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 524,471 | 0.797874 | 74540574 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 523,141 | 4,237,277.044955 | 74540574 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 520,306 | 0.000003 | 74540574 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 515,645 | 1.001039 | 74540574 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 465,257 | 0.026264 | 74540574 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 458,996 | 4,025.343471 | 74540574 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4118 | 430,556 | 583,334.608844 | 74540574 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 422,907 | 1,550.636454 | 74540574 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 405,620 | 347.990978 | 74540574 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 8 | 386,523 | 1.000996 | 74540574 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 370,631 | 1,554.734619 | 74540574 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/cbZEC | 10000 | 365,115 | 2.143125 | 74540574 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 357,506 | 0.000008 | 74540574 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 326,533 | 0.315147 | 74540574 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | AWE/USDC | 3000 | 317,402 | 0.041891 | 74540574 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | EURC/USDC | 500 | 293,484 | 1.068921 | 74540574 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | USDC/MAI (stable) | 3000 | 293,189 | 1.361146 | 74540574 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 286,131 | 6,058.171743 | 74540574 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 283,527 | 3,341,663.332350 | 74540574 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 279,689 | 0.032456 | 74540574 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 27945 ; routes examinées : 316225620 ; candidats optimisés : 37312 ; net attendu > 0 : 0 ; dernier cycle 1933.3 ms
- Rejets (moteur) : {'spread_below_threshold': 307308981, 'liquidity_below_min': 5361759, 'negative_expected_net': 37312, 'borrow_bound_too_small': 30249, 'cycle_budget_exhausted': 1162}
- Enregistrements de la session : 4980 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 4980} ; motifs de rejet : {'negative_expected_net': 4980}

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
