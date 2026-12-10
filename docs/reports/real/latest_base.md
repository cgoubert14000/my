# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-10T12:02:45+00:00 ; durée 330.05 min ; blocs 68469912 → 68568926 (29154 vus)

## Connexion
- Requêtes RPC : 254693 ; erreurs : 76 ; latence p50/p95 : 110.5/1,322.1 ms
- Rafraîchissements d'état : 29154 ; âge des données au dernier bloc : 3.49 s ; changements de frais LP observés (pools à frais dynamiques) : 13756
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 31104 ; cycles déclenchés par événement : 6602 ; avance médiane sur le rafraîchissement multicall : 129 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,471.20 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 388 pools, 231 jetons, 11476 routes
- Par DEX : uniswap_v3 115, aerodrome 155, aerodrome_slipstream 81, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3513 (énumérés 235, par paires 0), mesurés 390, sous le plancher de 10000.0 $ : 2 → gardés 388 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1481.263163, 'cbBTC': 48625.836269, 'AERO': 0.337414}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,389,820 | 1,471.195072 | 68568933 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,996,653 | 0.030540 | 68568933 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,618,414 | 56.847355 | 68568933 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,020,977 | 0.030559 | 68568933 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,310,747 | 0.000021 | 68568933 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,282,486 | 1,471.541991 | 68568933 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,978,748 | 0.030548 | 68568933 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,535,883 | 0.997798 | 68568933 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,476,468 | 1,471.679432 | 68568933 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,374,558 | 3.019511 | 68568933 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,253,737 | 39,865.347432 | 68568933 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 154 | 1,784,495 | 1,471.574398 | 68568933 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,605,380 | 0.000021 | 68568933 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,371,506 | 1,165,236.900078 | 68568933 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,361,432 | 0.856855 | 68568933 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,358,688 | 0.030572 | 68568933 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,152,472 | 0.038633 | 68568933 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,143,132 | 57.248470 | 68568933 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,095,508 | 14.899370 | 68568933 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,072,231 | 0.000000 | 68568933 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,047,163 | 1,473.492178 | 68568933 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,042,156 | 89.469226 | 68568933 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 460 | 1,041,288 | 0.000021 | 68568933 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 898,350 | 0.005424 | 68568933 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 884,320 | 446.756085 | 68568933 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 821,341 | 14,634.730204 | 68568933 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 802,794 | 4,432.631014 | 68568933 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 763,774 | 32,227,413.787836 | 68568933 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 717,027 | 0.000000 | 68568933 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 705,710 | 0.000021 | 68568933 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 701,021 | 0.013071 | 68568933 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 681,300 | 539,036.110607 | 68568933 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| aerodrome_slipstream | USDC/SAPIEN | 4755 | 675,796 | 27.748819 | 68568933 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/TOSHI | 10000 | 666,873 | 22,061,468.393043 | 68568933 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 641,744 | 84.634661 | 68568933 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 631,728 | 0.104067 | 68568933 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 627,662 | 0.001634 | 68568933 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 627,411 | 0.035823 | 68568933 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/MORPHO | 3000 | 510,584 | 1,156.890574 | 68568933 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 497,082 | 0.801173 | 68568933 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | CRV/cbBTC | 3000 | 481,857 | 0.000003 | 68568933 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 479,781 | 4,526,532.396479 | 68568933 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 476,580 | 0.279484 | 68568933 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 460,563 | 1,475.804036 | 68568933 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 450,076 | 0.025166 | 68568933 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 437,830 | 1,471.586971 | 68568933 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | USDC/USDT | 11 | 434,912 | 1.001393 | 68568933 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | WETH/BRETT | 4040 | 425,696 | 542,159.476286 | 68568933 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/AERO | 10000 | 425,237 | 4,409.262156 | 68568933 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/cbZEC | 10000 | 365,222 | 1.843910 | 68568933 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 361,257 | 378.248508 | 68568933 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 339,690 | 0.000007 | 68568933 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 313,266 | 0.040807 | 68568933 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 303,803 | 1.377805 | 68568933 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 302,370 | 5,790.681390 | 68568933 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/USDT | 100 | 301,412 | 1.001321 | 68568933 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/DEGEN | 3000 | 289,511 | 2,867,095.575929 | 68568933 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2784 | 288,979 | 56.852239 | 68568933 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 277,893 | 0.030539 | 68568933 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/TALNT | 3000 | 256,117 | 31.429350 | 68568933 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 35749 ; routes examinées : 335007392 ; candidats optimisés : 175930 ; net attendu > 0 : 0 ; dernier cycle 1927.7 ms
- Rejets (moteur) : {'spread_below_threshold': 326489917, 'liquidity_below_min': 4562958, 'negative_expected_net': 175930, 'cycle_budget_exhausted': 70328, 'borrow_bound_too_small': 30353, 'unquotable': 140}
- Enregistrements de la session : 8780 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 8780} ; motifs de rejet : {'negative_expected_net': 8780}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 68510680 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000104 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.0000 | 0.00 |
| 68510680 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 3.835366 USDC | 0.001652 USDC | 0.000000 USDC | 0.003295 USDC | -0.0015 | -4.28 |
| 68515461 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000047 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0018 | -8.54 |
| 68515477 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000047 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0018 | -8.54 |
| 68515478 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000047 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0018 | -8.54 |
| 68515479 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000047 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0018 | -8.54 |
| 68515480 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000047 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0018 | -8.54 |
| 68515481 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000047 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0018 | -8.54 |
| 68496261 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000046 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0018 | -8.71 |
| 68496262 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000046 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0018 | -8.71 |

## Fiabilité et décision
- Observations ghost : 9226 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
