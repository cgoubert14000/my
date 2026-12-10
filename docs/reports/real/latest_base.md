# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-10T08:49:49+00:00 ; durée 137.11 min ; blocs 68469912 → 68511043 (12326 vus)

## Connexion
- Requêtes RPC : 104091 ; erreurs : 44 ; latence p50/p95 : 218.5/1,377.6 ms
- Rafraîchissements d'état : 12326 ; âge des données au dernier bloc : 4.02 s ; changements de frais LP observés (pools à frais dynamiques) : 5455
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 30963 ; cycles déclenchés par événement : 6567 ; avance médiane sur le rafraîchissement multicall : 123 ms
- Gaz : base fee 0.005283 gwei ; prix ETH (pool le plus profond) : 1,458.74 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 388 pools, 231 jetons, 11476 routes
- Par DEX : uniswap_v3 115, aerodrome 155, aerodrome_slipstream 81, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3513 (énumérés 235, par paires 0), mesurés 390, sous le plancher de 10000.0 $ : 2 → gardés 388 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1481.263163, 'cbBTC': 48625.836269, 'AERO': 0.337414}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,830,068 | 1,458.741182 | 68511048 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,828,836 | 0.030495 | 68511048 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,504,409 | 57.865320 | 68511048 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,986,274 | 0.030515 | 68511048 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,278,156 | 0.000021 | 68511048 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,249,289 | 1,454.992341 | 68511048 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,956,355 | 0.030508 | 68511048 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,518,565 | 0.997719 | 68511048 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,462,476 | 1,455.235030 | 68511048 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,392,056 | 2.975498 | 68511048 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,225,492 | 40,194.407941 | 68511048 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 472 | 1,771,136 | 1,455.414189 | 68511048 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,591,345 | 0.000021 | 68511048 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,360,146 | 0.855841 | 68511048 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,359,473 | 1,165,962.287753 | 68511048 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2515 | 1,346,596 | 0.030522 | 68511048 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,146,910 | 0.039594 | 68511048 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,130,047 | 57.981515 | 68511048 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,109,627 | 14.422072 | 68511048 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,066,908 | 0.000000 | 68511048 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,042,678 | 1,458.995058 | 68511048 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,042,189 | 89.463608 | 68511048 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,034,774 | 0.000021 | 68511048 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 895,881 | 0.005462 | 68511048 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 879,463 | 440.429077 | 68511048 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 819,876 | 14,456.795792 | 68511048 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | XDP/USDC | 100 | 816,511 | 0.013700 | 68511048 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/AERO | 3000 | 810,044 | 4,354.607058 | 68511048 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 757,511 | 32,197,611.306776 | 68511048 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 714,276 | 0.000000 | 68511048 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 701,101 | 0.000021 | 68511048 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 676,845 | 536,061.007948 | 68511048 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 660,780 | 22,086,901.876551 | 68511048 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 646,427 | 83.412874 | 68511048 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| aerodrome_slipstream | USDC/SAPIEN | 4610 | 631,787 | 30.217705 | 68511048 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | ELSA/USDC | 100 | 628,738 | 0.103129 | 68511048 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 624,656 | 0.035568 | 68511048 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 624,583 | 0.001641 | 68511048 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 515,345 | 0.000003 | 68511048 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | WETH/MORPHO | 3000 | 512,007 | 1,138.599001 | 68511048 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 492,874 | 0.801173 | 68511048 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 479,019 | 4,464,229.155689 | 68511048 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 478,543 | 0.281784 | 68511048 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 458,609 | 1,459.164242 | 68511048 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 454,551 | 0.025530 | 68511048 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 434,917 | 1.001331 | 68511048 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 434,803 | 1,455.008152 | 68511048 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 426,555 | 4,378.442440 | 68511048 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4061 | 423,303 | 533,610.135749 | 68511048 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 367,727 | 1.857462 | 68511048 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 357,501 | 378.523487 | 68511048 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 341,665 | 0.000007 | 68511048 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 314,382 | 0.041098 | 68511048 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 303,803 | 1.377805 | 68511048 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 299,810 | 5,790.681390 | 68511048 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/USDT | 100 | 296,337 | 1.001295 | 68511048 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome_slipstream | WETH/VVV | 2706 | 287,762 | 57.875856 | 68511048 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/DEGEN | 3000 | 287,563 | 2,857,378.397423 | 68511048 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 275,699 | 0.030498 | 68511048 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/TALNT | 3000 | 256,129 | 31.426407 | 68511048 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 18887 ; routes examinées : 141499080 ; candidats optimisés : 71481 ; net attendu > 0 : 0 ; dernier cycle 252.3 ms
- Rejets (moteur) : {'spread_below_threshold': 138204711, 'liquidity_below_min': 1715571, 'negative_expected_net': 71481, 'borrow_bound_too_small': 12597, 'cycle_budget_exhausted': 10688}
- Enregistrements de la session : 2102 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 2102} ; motifs de rejet : {'negative_expected_net': 2102}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 68510680 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000104 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.0000 | 0.00 |
| 68510680 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 3.835366 USDC | 0.001652 USDC | 0.000000 USDC | 0.003295 USDC | -0.0015 | -4.28 |
| 68496261 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000046 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0018 | -8.71 |
| 68496262 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000046 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0018 | -8.71 |
| 68496261 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 3.926489 USDC | 0.001376 USDC | 0.000000 USDC | 0.003348 USDC | -0.0018 | -5.02 |
| 68496262 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 3.926489 USDC | 0.001376 USDC | 0.000000 USDC | 0.003348 USDC | -0.0018 | -5.02 |
| 68510680 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 2.665545 USDC | 0.000970 USDC | 0.000000 USDC | 0.003295 USDC | -0.0021 | -8.72 |
| 68510749 | USDC→[uniswap_v3]→OWB→[aerodrome]→USDC | 1.977583 USDC | 0.000409 USDC | 0.000000 USDC | 0.003083 USDC | -0.0025 | -13.52 |
| 68510767 | USDC→[uniswap_v3]→OWB→[aerodrome]→USDC | 1.977583 USDC | 0.000409 USDC | 0.000000 USDC | 0.003083 USDC | -0.0025 | -13.52 |
| 68510810 | USDC→[uniswap_v3]→OWB→[aerodrome]→USDC | 1.977583 USDC | 0.000409 USDC | 0.000000 USDC | 0.003083 USDC | -0.0025 | -13.52 |

## Fiabilité et décision
- Observations ghost : 9226 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
