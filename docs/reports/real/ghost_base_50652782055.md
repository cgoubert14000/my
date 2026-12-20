# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-20T20:36:55+00:00 ; durée 204.14 min ; blocs 72981923 → 73043152 (10842 vus)

## Connexion
- Requêtes RPC : 113090 ; erreurs : 28 ; latence p50/p95 : 686.3/1,777.6 ms
- Rafraîchissements d'état : 10842 ; âge des données au dernier bloc : 9.48 s ; changements de frais LP observés (pools à frais dynamiques) : 5067
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 13901 ; cycles déclenchés par événement : 5230 ; avance médiane sur le rafraîchissement multicall : 442 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,551.19 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 388 pools, 226 jetons, 12198 routes
- Par DEX : uniswap_v3 117, aerodrome 150, aerodrome_slipstream 84, pancakeswap_v3 27, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 128 (rejetés 2) → 533 jetons ; pools candidats 3497 (énumérés 231, par paires 0), mesurés 391, sous le plancher de 10000.0 $ : 3 → gardés 388 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1543.333687, 'cbBTC': 46766.536829, 'AERO': 0.414939}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 70,687,683 | 1,551.193796 | 73043181 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,495,150 | 0.033144 | 73043181 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,478,581 | 48.597618 | 73043181 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,608,780 | 0.033111 | 73043181 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,763,248 | 1,550.152878 | 73043181 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,424,355 | 0.000021 | 73043181 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,745,297 | 0.033152 | 73043181 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,686,896 | 1,550.900761 | 73043181 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,532,916 | 2.401515 | 73043181 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,459,002 | 1.000003 | 73043181 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,235,728 | 45,033.700901 | 73043181 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 138 | 1,834,734 | 1,550.825086 | 73043181 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,700,860 | 0.000021 | 73043181 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,381,319 | 1,277,060.510006 | 73043181 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,360,340 | 0.869297 | 73043181 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,333,164 | 48.673864 | 73043181 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,303,097 | 0.033126 | 73043181 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,273,207 | 0.031190 | 73043181 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,102,009 | 0.000000 | 73043181 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,075,766 | 1,551.782359 | 73043181 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,053,625 | 87.532115 | 73043181 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,016,147 | 18.222737 | 73043181 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | CLANKER/WETH | 10000 | 971,925 | 0.005518 | 73043181 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 448 | 954,281 | 0.000021 | 73043181 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 921,597 | 473.415143 | 73043181 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 873,365 | 3,721.999555 | 73043181 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 817,988 | 0.000000 | 73043181 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 816,255 | 31,204,448.950249 | 73043181 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 808,200 | 14,258.736569 | 73043181 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4540 | 712,693 | 26.704929 | 73043181 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/BRETT | 10000 | 696,738 | 589,498.509138 | 73043181 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 681,947 | 0.000021 | 73043181 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/TOSHI | 10000 | 650,042 | 24,245,730.668456 | 73043181 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 645,121 | 887.578523 | 73043181 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | ELSA/USDC | 100 | 637,570 | 0.105505 | 73043181 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | XDP/USDC | 100 | 636,609 | 0.011345 | 73043181 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | USDC/NOCK | 3000 | 630,351 | 87.721940 | 73043181 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 621,645 | 0.001698 | 73043181 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 619,931 | 0.035115 | 73043181 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | CRV/cbBTC | 3000 | 590,489 | 0.000003 | 73043181 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 549,299 | 0.367240 | 73043181 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 541,479 | 1.000725 | 73043181 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 524,989 | 0.798482 | 73043181 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 517,314 | 4,339,743.673289 | 73043181 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 477,544 | 3,703.398347 | 73043181 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 462,224 | 0.026051 | 73043181 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 430,040 | 1,550.220892 | 73043181 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 429,607 | 594,353.276180 | 73043181 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 386,765 | 344.662112 | 73043181 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | WETH/USDC | 3000 | 375,083 | 1,554.194496 | 73043181 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/USDT | 11 | 372,722 | 1.000715 | 73043181 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 360,595 | 0.000009 | 73043181 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 349,772 | 2.300621 | 73043181 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/MORPHO | 10000 | 317,307 | 0.573040 | 73043181 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | AWE/USDC | 3000 | 314,703 | 0.041182 | 73043181 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,493 | 1.357931 | 73043181 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 299,144 | 6,135.605383 | 73043181 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 291,770 | 3,155,390.786890 | 73043181 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8445 | 288,720 | 48.603763 | 73043181 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/AERO | 10000 | 287,832 | 3,706.772481 | 73043181 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 16071 ; routes examinées : 196034058 ; candidats optimisés : 99581 ; net attendu > 0 : 12 ; dernier cycle 465.4 ms
- Rejets (moteur) : {'spread_below_threshold': 190745711, 'liquidity_below_min': 2931088, 'borrow_bound_too_small': 369690, 'negative_expected_net': 99569, 'cycle_budget_exhausted': 154}
- Enregistrements de la session : 7390 ; net attendu > 0 : 12 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 7390} ; motifs de rejet : {'below_safety_margin': 12, 'negative_expected_net': 7378, 'p_lower_below_threshold': 12, 'stale_data': 8}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 73041421 | WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.016393 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0046 €) | — | 1.98 | 0.296 (n=1784) | REJECTED | below_safety_margin(3240843478572<3278563908225), stale_data(4486ms>4000.0), p_lower_below_threshold(0.30<0.75) |
| 73041421 | WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.016393 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0046 €) | — | 1.98 | 0.296 (n=1784) | REJECTED | below_safety_margin(3240843478572<3278563908225), stale_data(5271ms>4000.0), p_lower_below_threshold(0.30<0.75) |
| 73041421 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC | 25.103400 USDC | 0.009945 USDC | 0.000000 USDC | 0.004939 USDC | 0.005006 USDC (0.0046 €) | — | 1.99 | 0.296 (n=1784) | REJECTED | below_safety_margin(5006<5020), stale_data(4479ms>4000.0), p_lower_below_threshold(0.30<0.75) |
| 73041421 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC | 25.103400 USDC | 0.009945 USDC | 0.000000 USDC | 0.004939 USDC | 0.005006 USDC (0.0046 €) | — | 1.99 | 0.296 (n=1784) | REJECTED | below_safety_margin(5006<5020), stale_data(5263ms>4000.0), p_lower_below_threshold(0.30<0.75) |
| 73041421 | WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.014873 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0035 €) | — | 1.63 | 0.374 (n=692) | REJECTED | below_safety_margin(2425777341687<2974669387439), stale_data(4508ms>4000.0), p_lower_below_threshold(0.37<0.75) |
| 73041421 | WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.014873 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0035 €) | — | 1.63 | 0.374 (n=692) | REJECTED | below_safety_margin(2425777341687<2974669387439), stale_data(5292ms>4000.0), p_lower_below_threshold(0.37<0.75) |
| 73041421 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC | 23.226889 USDC | 0.008685 USDC | 0.000000 USDC | 0.004939 USDC | 0.003746 USDC (0.0034 €) | — | 1.61 | 0.374 (n=692) | REJECTED | below_safety_margin(3746<4645), stale_data(4501ms>4000.0), p_lower_below_threshold(0.37<0.75) |
| 73041421 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC | 23.226889 USDC | 0.008685 USDC | 0.000000 USDC | 0.004939 USDC | 0.003746 USDC (0.0034 €) | — | 1.61 | 0.374 (n=692) | REJECTED | below_safety_margin(3746<4645), stale_data(5285ms>4000.0), p_lower_below_threshold(0.37<0.75) |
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
