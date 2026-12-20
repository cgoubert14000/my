# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-20T20:24:42+00:00 ; durée 191.92 min ; blocs 72981923 → 73039491 (10289 vus)

## Connexion
- Requêtes RPC : 106840 ; erreurs : 28 ; latence p50/p95 : 614.1/1,731.4 ms
- Rafraîchissements d'état : 10289 ; âge des données au dernier bloc : 9.31 s ; changements de frais LP observés (pools à frais dynamiques) : 4628
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 13217 ; cycles déclenchés par événement : 4956 ; avance médiane sur le rafraîchissement multicall : 443 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,553.47 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 388 pools, 226 jetons, 12198 routes
- Par DEX : uniswap_v3 117, aerodrome 150, aerodrome_slipstream 84, pancakeswap_v3 27, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 128 (rejetés 2) → 533 jetons ; pools candidats 3497 (énumérés 231, par paires 0), mesurés 391, sous le plancher de 10000.0 $ : 3 → gardés 388 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1543.333687, 'cbBTC': 46766.536829, 'AERO': 0.414939}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,696,401 | 1,553.473205 | 73039517 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,498,653 | 0.033194 | 73039517 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,458,067 | 49.008388 | 73039517 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,610,734 | 0.033111 | 73039517 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,769,435 | 1,555.077220 | 73039517 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,424,209 | 0.000021 | 73039517 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,742,826 | 0.033198 | 73039517 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,690,143 | 1,555.516758 | 73039517 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,541,206 | 2.385872 | 73039517 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,458,904 | 1.000003 | 73039517 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,239,010 | 45,033.700901 | 73039517 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 107 | 1,837,141 | 1,555.465370 | 73039517 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,700,812 | 0.000021 | 73039517 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,383,394 | 1,276,972.990077 | 73039517 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,360,340 | 0.869297 | 73039517 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,333,915 | 49.082751 | 73039517 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,303,548 | 0.033126 | 73039517 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,269,669 | 0.031351 | 73039517 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,103,627 | 0.000000 | 73039517 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,076,554 | 1,554.502153 | 73039517 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,053,625 | 87.532115 | 73039517 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,016,087 | 18.225756 | 73039517 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | CLANKER/WETH | 10000 | 973,352 | 0.005518 | 73039517 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 448 | 954,246 | 0.000021 | 73039517 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 923,131 | 473.036452 | 73039517 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 877,086 | 3,711.284190 | 73039517 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 818,669 | 0.000000 | 73039517 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 817,454 | 31,204,448.950249 | 73039517 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 808,920 | 14,258.736569 | 73039517 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4525 | 714,417 | 26.616697 | 73039517 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/BRETT | 10000 | 697,826 | 589,332.803079 | 73039517 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 681,922 | 0.000021 | 73039517 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/TOSHI | 10000 | 650,996 | 24,245,730.668456 | 73039517 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 646,096 | 887.185100 | 73039517 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | ELSA/USDC | 100 | 637,656 | 0.105533 | 73039517 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | XDP/USDC | 100 | 635,717 | 0.011315 | 73039517 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | USDC/NOCK | 3000 | 629,996 | 87.820577 | 73039517 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 621,750 | 0.001699 | 73039517 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 619,931 | 0.035115 | 73039517 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | CRV/cbBTC | 3000 | 589,680 | 0.000003 | 73039517 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 548,975 | 0.366873 | 73039517 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 541,479 | 1.000725 | 73039517 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 525,760 | 0.798482 | 73039517 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 518,164 | 4,338,226.072003 | 73039517 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 479,457 | 3,703.398347 | 73039517 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 462,223 | 0.026051 | 73039517 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 430,578 | 1,554.847230 | 73039517 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 430,301 | 594,353.276180 | 73039517 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 387,335 | 344.662112 | 73039517 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | WETH/USDC | 3000 | 375,359 | 1,560.478100 | 73039517 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/USDT | 8 | 372,722 | 1.000681 | 73039517 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 361,143 | 0.000009 | 73039517 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 350,291 | 2.300621 | 73039517 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/MORPHO | 10000 | 317,798 | 0.573040 | 73039517 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | AWE/USDC | 3000 | 314,703 | 0.041182 | 73039517 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,493 | 1.357931 | 73039517 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 299,583 | 6,135.605383 | 73039517 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 292,001 | 3,159,442.702599 | 73039517 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/AERO | 10000 | 289,589 | 3,706.772481 | 73039517 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |
| aerodrome_slipstream | WETH/VVV | 8409 | 288,625 | 49.004521 | 73039517 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 15244 ; routes examinées : 185946312 ; candidats optimisés : 92984 ; net attendu > 0 : 4 ; dernier cycle 278.1 ms
- Rejets (moteur) : {'spread_below_threshold': 180912624, 'liquidity_below_min': 2790584, 'borrow_bound_too_small': 350663, 'negative_expected_net': 92980, 'cycle_budget_exhausted': 154}
- Enregistrements de la session : 6298 ; net attendu > 0 : 4 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 6298} ; motifs de rejet : {'below_safety_margin': 4, 'negative_expected_net': 6294, 'p_lower_below_threshold': 4}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 73022150 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 29.149764 USDC | 0.005234 USDC | 0.000000 USDC | 0.003274 USDC | 0.001960 USDC (0.0018 €) | — | 0.67 | 0.258 (n=37) | REJECTED | below_safety_margin(1960<5829), p_lower_below_threshold(0.26<0.75) |
| 73022151 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 29.149764 USDC | 0.005234 USDC | 0.000000 USDC | 0.003274 USDC | 0.001960 USDC (0.0018 €) | — | 0.67 | 0.258 (n=37) | REJECTED | below_safety_margin(1960<5829), p_lower_below_threshold(0.26<0.75) |
| 73022150 | WETH→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.018953 WETH | 0.000003 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0018 €) | — | 0.67 | 0.258 (n=37) | REJECTED | below_safety_margin(1262822893071<3790674299155), p_lower_below_threshold(0.26<0.75) |
| 73022151 | WETH→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.018953 WETH | 0.000003 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0018 €) | — | 0.67 | 0.258 (n=37) | REJECTED | below_safety_margin(1262822893071<3790674299155), p_lower_below_threshold(0.26<0.75) |

## Fiabilité et décision
- Observations ghost : 9366 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
