# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-12T15:08:52+00:00 ; durée 237.18 min ; blocs 69417593 → 69488759 (16876 vus)

## Connexion
- Requêtes RPC : 150388 ; erreurs : 45 ; latence p50/p95 : 243.7/1,125.8 ms
- Rafraîchissements d'état : 16876 ; âge des données au dernier bloc : 3.32 s ; changements de frais LP observés (pools à frais dynamiques) : 4779
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 15734 ; cycles déclenchés par événement : 6983 ; avance médiane sur le rafraîchissement multicall : 266 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,472.00 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 377 pools, 227 jetons, 10762 routes
- Par DEX : uniswap_v3 110, aerodrome 154, aerodrome_slipstream 77, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3504 (énumérés 229, par paires 0), mesurés 379, sous le plancher de 10000.0 $ : 2 → gardés 377 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1464.848664, 'cbBTC': 47728.939191, 'AERO': 0.338865}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,503,905 | 1,471.999506 | 69488781 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,879,978 | 0.030632 | 69488781 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,122,413 | 66.503549 | 69488781 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,082,034 | 0.030690 | 69488781 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,614,780 | 0.000021 | 69488781 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,278,126 | 1,474.305714 | 69488781 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,017,872 | 0.030633 | 69488781 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,553,727 | 1,474.888737 | 69488781 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,528,421 | 0.998758 | 69488781 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,369,671 | 2.944224 | 69488781 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,189,375 | 42,289.881983 | 69488781 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 193 | 1,760,701 | 1,474.703198 | 69488781 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,643,829 | 0.000021 | 69488781 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,354,228 | 1,196,468.373396 | 69488781 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,352,603 | 0.030675 | 69488781 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,104,827 | 14.584303 | 69488781 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,098,644 | 0.861081 | 69488781 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,098,498 | 66.045739 | 69488781 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,071,329 | 0.045237 | 69488781 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,067,436 | 0.000000 | 69488781 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,047,687 | 1,471.722995 | 69488781 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,041,326 | 89.611898 | 69488781 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 568 | 969,777 | 0.000021 | 69488781 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 892,946 | 0.005380 | 69488781 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 878,022 | 462.898699 | 69488781 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 821,216 | 4,335.966912 | 69488781 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 808,352 | 15,108.784377 | 69488781 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 758,879 | 32,676,287.275148 | 69488781 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 736,335 | 0.000000 | 69488781 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 705,960 | 0.000021 | 69488781 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 673,996 | 556,277.206348 | 69488781 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 669,204 | 22,092,696.530693 | 69488781 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 663,487 | 0.114534 | 69488781 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | USDC/NOCK | 3000 | 655,425 | 81.138192 | 69488781 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| aerodrome_slipstream | USDC/SAPIEN | 4560 | 641,943 | 29.877327 | 69488781 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | QUID/USDC | 100 | 632,645 | 0.036308 | 69488781 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 617,009 | 0.001587 | 69488781 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 587,489 | 0.009742 | 69488781 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 518,136 | 1,151.583869 | 69488781 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 497,203 | 0.801661 | 69488781 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 494,888 | 4,263,650.509440 | 69488781 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 481,083 | 0.284077 | 69488781 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 480,955 | 0.000003 | 69488781 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome_slipstream | USDC/USDT | 8 | 465,141 | 1.001279 | 69488781 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 456,516 | 1,477.086075 | 69488781 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 443,007 | 0.024585 | 69488781 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 437,248 | 1,474.305714 | 69488781 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 428,001 | 4,318.368692 | 69488781 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 419,368 | 560,558.202717 | 69488781 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 372,676 | 1.987315 | 69488781 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 346,844 | 385.046109 | 69488781 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 344,427 | 0.000007 | 69488781 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 310,288 | 0.040034 | 69488781 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 301,150 | 1.360992 | 69488781 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 296,386 | 1.001365 | 69488781 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 291,674 | 6,229.976010 | 69488781 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 285,274 | 2,952,610.747899 | 69488781 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2700 | 264,873 | 66.523133 | 69488781 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,767 | 31.270471 | 69488781 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,893 | 0.701174 | 69488781 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 23850 ; routes examinées : 256673700 ; candidats optimisés : 137634 ; net attendu > 0 : 4 ; dernier cycle 1417.5 ms
- Rejets (moteur) : {'spread_below_threshold': 250627911, 'liquidity_below_min': 3550192, 'negative_expected_net': 137630, 'borrow_bound_too_small': 24452, 'unquotable': 13244, 'cycle_budget_exhausted': 2075}
- Enregistrements de la session : 27628 ; net attendu > 0 : 4 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 27628} ; motifs de rejet : {'below_safety_margin': 4, 'negative_expected_net': 27624, 'p_lower_below_threshold': 4}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 69427962 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.106284 WETH | 0.000008 WETH | 0.000000 WETH | 0.000002 WETH | 0.000005 WETH (0.0071 €) | — | 0.50 | 0.126 (n=407) | REJECTED | below_safety_margin(5276808967209<21256816511799), p_lower_below_threshold(0.13<0.75) |
| 69427962 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 155.595850 USDC | 0.011014 USDC | 0.000000 USDC | 0.003290 USDC | 0.007724 USDC (0.0071 €) | — | 0.50 | 0.126 (n=407) | REJECTED | below_safety_margin(7724<31119), p_lower_below_threshold(0.13<0.75) |
| 69427962 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.054490 WETH | 0.000006 WETH | 0.000000 WETH | 0.000002 WETH | 0.000004 WETH (0.0048 €) | — | 0.65 | 0.126 (n=407) | REJECTED | below_safety_margin(3534178842084<10897973126627), p_lower_below_threshold(0.13<0.75) |
| 69427962 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 79.804937 USDC | 0.008463 USDC | 0.000000 USDC | 0.003290 USDC | 0.005173 USDC (0.0048 €) | — | 0.65 | 0.126 (n=407) | REJECTED | below_safety_margin(5173<15960), p_lower_below_threshold(0.13<0.75) |

## Fiabilité et décision
- Observations ghost : 9250 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
