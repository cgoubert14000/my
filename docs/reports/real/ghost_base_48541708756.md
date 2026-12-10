# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-10T14:33:42+00:00 ; durée 131.23 min ; blocs 68574833 → 68614191 (6942 vus)

## Connexion
- Requêtes RPC : 69244 ; erreurs : 10 ; latence p50/p95 : 642.8/1,752.0 ms
- Rafraîchissements d'état : 6942 ; âge des données au dernier bloc : 9.75 s ; changements de frais LP observés (pools à frais dynamiques) : 6778
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 7701 ; cycles déclenchés par événement : 2351 ; avance médiane sur le rafraîchissement multicall : 243 ms
- Gaz : base fee 0.007379 gwei ; prix ETH (pool le plus profond) : 1,478.06 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 389 pools, 231 jetons, 11478 routes
- Par DEX : uniswap_v3 115, aerodrome 154, aerodrome_slipstream 82, pancakeswap_v3 29, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3551 (énumérés 235, par paires 0), mesurés 391, sous le plancher de 10000.0 $ : 2 → gardés 389 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1471.194469, 'cbBTC': 48220.241327, 'AERO': 0.331179}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,711,275 | 1,478.066194 | 68614219 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,123,513 | 0.030493 | 68614219 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,693,880 | 56.093010 | 68614219 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,055,695 | 0.030534 | 68614219 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,332,118 | 0.000021 | 68614219 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,288,287 | 1,474.788737 | 68614219 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,986,741 | 0.030496 | 68614219 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,551,558 | 0.997816 | 68614219 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,490,190 | 1,474.085443 | 68614219 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,371,529 | 3.027142 | 68614219 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,266,460 | 39,787.996698 | 68614219 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 100 | 1,791,691 | 1,474.423222 | 68614219 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,634,181 | 0.000021 | 68614219 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,374,763 | 1,170,577.892494 | 68614219 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,366,016 | 0.030520 | 68614219 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,362,252 | 0.858780 | 68614219 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | USDC/VVV | 3000 | 1,205,859 | 0.037996 | 68614219 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,151,936 | 55.944868 | 68614219 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,096,758 | 14.856169 | 68614219 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,072,580 | 0.000000 | 68614219 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,049,626 | 1,478.067313 | 68614219 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 460 | 1,047,062 | 0.000021 | 68614219 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome | USDC/SEND | 3000 | 1,042,876 | 89.345824 | 68614219 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 899,181 | 0.005399 | 68614219 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 887,709 | 448.563205 | 68614219 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 824,570 | 14,728.915573 | 68614219 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 802,044 | 4,459.952352 | 68614219 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 766,100 | 32,376,386.766607 | 68614219 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 737,470 | 0.012957 | 68614219 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | DRB/WETH | 10000 | 722,886 | 0.000000 | 68614219 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 709,807 | 0.000021 | 68614219 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 686,817 | 533,840.853719 | 68614219 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 668,282 | 22,154,871.203863 | 68614219 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome_slipstream | USDC/SAPIEN | 4630 | 636,491 | 30.103306 | 68614219 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | ELSA/USDC | 100 | 634,870 | 0.105060 | 68614219 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 632,900 | 0.001641 | 68614219 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 631,649 | 87.361551 | 68614219 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 624,473 | 0.035551 | 68614219 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/MORPHO | 3000 | 524,515 | 1,122.782893 | 68614219 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 499,403 | 0.801173 | 68614219 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | CRV/cbBTC | 3000 | 484,878 | 0.000003 | 68614219 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 479,177 | 4,580,515.732708 | 68614219 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 474,561 | 0.277129 | 68614219 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 461,637 | 1,478.665408 | 68614219 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 456,270 | 0.025667 | 68614219 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 439,629 | 1,473.931487 | 68614219 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | USDC/USDT | 11 | 434,739 | 1.001306 | 68614219 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | WETH/BRETT | 4088 | 429,868 | 533,050.397494 | 68614219 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/AERO | 10000 | 425,694 | 4,427.375107 | 68614219 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 362,961 | 378.224673 | 68614219 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 362,954 | 1.861507 | 68614219 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 339,780 | 0.000007 | 68614219 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 312,146 | 0.040515 | 68614219 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 305,139 | 1.001227 | 68614219 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/MAI (stable) | 3000 | 303,803 | 1.377805 | 68614219 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 303,782 | 5,790.681390 | 68614219 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 2709 | 291,232 | 56.102139 | 68614219 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/DEGEN | 3000 | 290,568 | 2,872,752.080490 | 68614219 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 279,542 | 0.030492 | 68614219 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/TALNT | 3000 | 256,120 | 31.428851 | 68614219 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 9292 ; routes examinées : 106653576 ; candidats optimisés : 69836 ; net attendu > 0 : 8 ; dernier cycle 421.1 ms
- Rejets (moteur) : {'spread_below_threshold': 103547378, 'liquidity_below_min': 1876361, 'negative_expected_net': 69828, 'borrow_bound_too_small': 10390, 'cycle_budget_exhausted': 2044, 'unquotable': 1912}
- Enregistrements de la session : 6416 ; net attendu > 0 : 8 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 6416} ; motifs de rejet : {'below_safety_margin': 8, 'negative_expected_net': 6408, 'p_lower_below_threshold': 8, 'stale_data': 4}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 68595250 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.095175 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0057 €) | — | 0.44 | 0.126 (n=407) | REJECTED | below_safety_margin(4189285059135<19035034065384), p_lower_below_threshold(0.13<0.75) |
| 68595250 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 140.684928 USDC | 0.010266 USDC | 0.000000 USDC | 0.004075 USDC | 0.006191 USDC (0.0057 €) | — | 0.44 | 0.126 (n=407) | REJECTED | below_safety_margin(6191<28136), p_lower_below_threshold(0.13<0.75) |
| 68595250 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.024431 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0019 €) | — | 0.56 | 0.110 (n=33) | REJECTED | below_safety_margin(1378336467021<4886145851723), p_lower_below_threshold(0.11<0.75) |
| 68595250 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 35.656695 USDC | 0.005855 USDC | 0.000000 USDC | 0.003825 USDC | 0.002030 USDC (0.0019 €) | — | 0.57 | 0.110 (n=33) | REJECTED | below_safety_margin(2030<7131), p_lower_below_threshold(0.11<0.75) |
| 68601676 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.038906 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0017 €) | — | 0.33 | 0.106 (n=135) | REJECTED | below_safety_margin(1280232399978<7781270880989), stale_data(4571ms>4000.0), p_lower_below_threshold(0.11<0.75) |
| 68601676 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.038906 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0017 €) | — | 0.33 | 0.106 (n=135) | REJECTED | below_safety_margin(1280232399978<7781270880989), stale_data(4903ms>4000.0), p_lower_below_threshold(0.11<0.75) |
| 68601676 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 56.651864 USDC | 0.005185 USDC | 0.000000 USDC | 0.003309 USDC | 0.001876 USDC (0.0017 €) | — | 0.33 | 0.106 (n=135) | REJECTED | below_safety_margin(1876<11330), stale_data(4576ms>4000.0), p_lower_below_threshold(0.11<0.75) |
| 68601676 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 56.651864 USDC | 0.005185 USDC | 0.000000 USDC | 0.003309 USDC | 0.001876 USDC (0.0017 €) | — | 0.33 | 0.106 (n=135) | REJECTED | below_safety_margin(1876<11330), stale_data(4908ms>4000.0), p_lower_below_threshold(0.11<0.75) |

## Fiabilité et décision
- Observations ghost : 9226 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
