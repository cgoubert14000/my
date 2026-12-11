# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-11T05:10:56+00:00 ; durée 286.85 min ; blocs 68791319 → 68877365 (28856 vus)

## Connexion
- Requêtes RPC : 221899 ; erreurs : 5 ; latence p50/p95 : 225.2/1,083.4 ms
- Rafraîchissements d'état : 28856 ; âge des données au dernier bloc : 8.13 s ; changements de frais LP observés (pools à frais dynamiques) : 11567
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 36889 ; cycles déclenchés par événement : 14205 ; avance médiane sur le rafraîchissement multicall : 161 ms
- Gaz : base fee 0.005001 gwei ; prix ETH (pool le plus profond) : 1,454.09 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 228 jetons, 10852 routes
- Par DEX : uniswap_v3 109, aerodrome 154, aerodrome_slipstream 79, pancakeswap_v3 29, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 132 (rejetés 2) → 537 jetons ; pools candidats 3543 (énumérés 232, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1449.491225, 'cbBTC': 46783.133052, 'AERO': 0.331344}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,301,600 | 1,454.086775 | 68877366 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,103,418 | 0.031057 | 68877366 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,137,779 | 64.570790 | 68877366 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,904,811 | 0.031016 | 68877366 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,459,953 | 0.000021 | 68877366 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,225,986 | 1,451.041202 | 68877366 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,935,294 | 0.031048 | 68877366 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,528,937 | 1,451.574135 | 68877366 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,464,745 | 0.997777 | 68877366 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,337,525 | 3.027678 | 68877366 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,171,992 | 41,930.050406 | 68877366 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 107 | 1,758,608 | 1,451.497629 | 68877366 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,563,294 | 0.000021 | 68877366 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,360,706 | 0.863873 | 68877366 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,343,605 | 1,186,059.329527 | 68877366 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,330,466 | 0.031030 | 68877366 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,133,443 | 64.258952 | 68877366 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,101,920 | 14.681184 | 68877366 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | USDC/VVV | 3000 | 1,088,351 | 0.044546 | 68877366 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,055,564 | 0.000000 | 68877366 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,041,916 | 89.510479 | 68877366 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,041,155 | 1,454.073092 | 68877366 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 412 | 951,968 | 0.000021 | 68877366 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 874,372 | 0.005278 | 68877366 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 869,073 | 458.557582 | 68877366 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 801,448 | 4,393.911847 | 68877366 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 795,316 | 14,753.393326 | 68877366 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 750,069 | 32,650,656.166947 | 68877366 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 689,179 | 0.000021 | 68877366 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | DRB/WETH | 10000 | 689,121 | 0.000000 | 68877366 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | XDP/USDC | 100 | 676,628 | 0.012260 | 68877366 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 667,021 | 553,510.395454 | 68877366 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| aerodrome_slipstream | USDC/SAPIEN | 4510 | 658,741 | 28.808194 | 68877366 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/TOSHI | 10000 | 649,330 | 22,629,273.418769 | 68877366 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 643,506 | 0.107817 | 68877366 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 639,002 | 0.036917 | 68877366 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | USDC/NOCK | 3000 | 625,494 | 89.089383 | 68877366 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 608,910 | 0.001628 | 68877366 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 507,589 | 1,142.991178 | 68877366 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 491,372 | 4,219,206.820523 | 68877366 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 491,302 | 0.801173 | 68877366 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 484,483 | 0.288241 | 68877366 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 468,412 | 0.000003 | 68877366 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/USDC | 3000 | 457,877 | 1,455.523358 | 68877366 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 451,364 | 0.025264 | 68877366 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 435,689 | 1.001732 | 68877366 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 433,108 | 1,451.343493 | 68877366 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 419,593 | 4,372.105014 | 68877366 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4043 | 415,264 | 551,497.837869 | 68877366 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 392,247 | 1.945643 | 68877366 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 340,247 | 388.448570 | 68877366 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 334,743 | 0.000007 | 68877366 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 312,098 | 0.040503 | 68877366 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 306,292 | 1.358419 | 68877366 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 300,753 | 1.001734 | 68877366 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 296,053 | 5,900.742731 | 68877366 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 283,489 | 2,918,442.880253 | 68877366 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2781 | 263,128 | 64.604980 | 68877366 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,425 | 31.353942 | 68877366 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,892 | 0.701169 | 68877366 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 43060 ; routes examinées : 467287120 ; candidats optimisés : 202009 ; net attendu > 0 : 6 ; dernier cycle 354.6 ms
- Rejets (moteur) : {'spread_below_threshold': 452753299, 'liquidity_below_min': 8757078, 'negative_expected_net': 202003, 'borrow_bound_too_small': 44755, 'unquotable': 8378, 'cycle_budget_exhausted': 2517}
- Enregistrements de la session : 39797 ; net attendu > 0 : 6 ; simulés (eth_call de la vraie tx) : 2 (ok 2, échec 0) ; étiquettes ghost N+1 : 2/2 positives
- Décisions : {'REJECTED': 39797} ; motifs de rejet : {'below_safety_margin': 4, 'negative_expected_net': 39791, 'p_lower_below_threshold': 6}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 68838320 | WETH→[uniswap_v3]→TIG→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.015324 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0046 €) | 0.000005 WETH | 2.24 | 0.293 (n=1767) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 68838320 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→TIG→[aerodrome_slipstream]→USDC | 21.855517 USDC | 0.009714 USDC | 0.000000 USDC | 0.004788 USDC | 0.004926 USDC (0.0045 €) | 0.006535 USDC | 2.25 | 0.293 (n=1767) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 68838320 | WETH→[uniswap_v3]→TIG→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.011942 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0013 €) | — | 0.84 | 0.377 (n=687) | REJECTED | below_safety_margin(1006421516649<2388360520562), p_lower_below_threshold(0.38<0.75) |
| 68838320 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→TIG→[aerodrome_slipstream]→USDC | 17.147787 USDC | 0.006225 USDC | 0.000000 USDC | 0.004788 USDC | 0.001437 USDC (0.0013 €) | — | 0.84 | 0.377 (n=687) | REJECTED | below_safety_margin(1437<3429), p_lower_below_threshold(0.38<0.75) |
| 68847547 | WETH→[pancakeswap_v3]→AERO→[aerodrome_slipstream]→WETH | 0.015846 WETH | 0.000003 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0011 €) | — | 0.52 | 0.126 (n=407) | REJECTED | below_safety_margin(831896837725<3169185179217), p_lower_below_threshold(0.13<0.75) |
| 68847547 | WETH→[pancakeswap_v3]→AERO→[aerodrome_slipstream]→WETH | 0.015846 WETH | 0.000003 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0011 €) | — | 0.52 | 0.126 (n=407) | REJECTED | below_safety_margin(831896837725<3169185179217), p_lower_below_threshold(0.13<0.75) |

## Fiabilité et décision
- Observations ghost : 9230 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
