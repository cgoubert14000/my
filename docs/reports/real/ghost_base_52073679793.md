# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-27T08:37:25+00:00 ; durée 63.79 min ; blocs 75832184 → 75851331 (5980 vus)

## Connexion
- Requêtes RPC : 45000 ; erreurs : 0 ; latence p50/p95 : 188.2/1,166.5 ms
- Rafraîchissements d'état : 5980 ; âge des données au dernier bloc : 4.16 s ; changements de frais LP observés (pools à frais dynamiques) : 1377
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 5626 ; cycles déclenchés par événement : 2067 ; avance médiane sur le rafraîchissement multicall : 200 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,595.60 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 374 pools, 217 jetons, 11654 routes
- Par DEX : uniswap_v3 115, aerodrome 147, aerodrome_slipstream 77, pancakeswap_v3 25, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 123 (rejetés 2) → 528 jetons ; pools candidats 3464 (énumérés 222, par paires 0), mesurés 376, sous le plancher de 10000.0 $ : 2 → gardés 374 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1584.241361, 'cbBTC': 49470.642549, 'AERO': 0.405466}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,169,356 | 1,595.596130 | 75851331 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,733,271 | 0.032115 | 75851331 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,734,409 | 48.072298 | 75851331 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,672,080 | 0.032092 | 75851331 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,990,772 | 1,595.739575 | 75851331 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,576,267 | 0.000020 | 75851331 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,780,202 | 1,595.282701 | 75851331 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,692,740 | 0.032109 | 75851331 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,616,106 | 0.997696 | 75851331 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,466,265 | 2.443098 | 75851331 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,184,363 | 49,911.991753 | 75851331 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 100 | 1,886,638 | 1,595.360791 | 75851331 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,769,564 | 0.000020 | 75851331 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,365,866 | 0.030130 | 75851331 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,351,627 | 0.032058 | 75851331 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,327,408 | 1,463,202.608192 | 75851331 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,285,364 | 48.149285 | 75851331 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,097,200 | 0.863662 | 75851331 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,094,025 | 0.000000 | 75851331 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,092,008 | 1,595.481641 | 75851331 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,051,718 | 16.596715 | 75851331 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,048,699 | 88.356373 | 75851331 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 1,004,704 | 0.000020 | 75851331 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 968,729 | 0.005358 | 75851331 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 939,880 | 482.403048 | 75851331 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 876,118 | 3,896.659314 | 75851331 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 863,046 | 0.000000 | 75851331 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 846,253 | 30,242,618.090470 | 75851331 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 841,129 | 15,028.582573 | 75851331 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4530 | 801,633 | 22.853041 | 75851331 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 730,502 | 0.000020 | 75851331 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 711,172 | 603,501.627711 | 75851331 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 685,492 | 23,403,386.496896 | 75851331 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 674,295 | 1,018.357021 | 75851331 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 644,383 | 0.037362 | 75851331 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 641,083 | 0.001602 | 75851331 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 628,498 | 0.011094 | 75851331 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | USDC/NOCK | 3000 | 580,748 | 103.346886 | 75851331 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 569,408 | 0.401856 | 75851331 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | ELSA/USDC | 100 | 562,986 | 0.083955 | 75851331 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 559,477 | 0.000003 | 75851331 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 540,058 | 0.798265 | 75851331 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 535,143 | 4,298,264.533644 | 75851331 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 512,886 | 1.000760 | 75851331 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 474,872 | 0.027140 | 75851331 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 469,627 | 3,877.159586 | 75851331 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 457,387 | 1,595.797099 | 75851331 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 436,879 | 606,710.080718 | 75851331 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 419,684 | 342.753412 | 75851331 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 402,074 | 1.953783 | 75851331 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 8 | 383,951 | 1.000692 | 75851331 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 374,943 | 1,599.189870 | 75851331 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 374,535 | 0.000008 | 75851331 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 324,803 | 0.043868 | 75851331 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 318,742 | 0.323070 | 75851331 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| uniswap_v3 | WETH/USDC | 100 | 296,999 | 1,595.276509 | 75851331 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,385 | 1.351521 | 75851331 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 290,682 | 0.032118 | 75851331 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | USDC/REPPO | 3000 | 285,806 | 55.632269 | 75851331 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| uniswap_v3 | WETH/DEGEN | 3000 | 285,396 | 3,494,066.110269 | 75851331 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |

## Recherche d'opportunités
- Cycles : 8046 ; routes examinées : 93768084 ; candidats optimisés : 22288 ; net attendu > 0 : 0 ; dernier cycle 1331.0 ms
- Rejets (moteur) : {'spread_below_threshold': 91156254, 'liquidity_below_min': 1444290, 'negative_expected_net': 22288, 'cycle_budget_exhausted': 4326, 'unquotable': 286, 'borrow_bound_too_small': 26}
- Enregistrements de la session : 1776 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 1776} ; motifs de rejet : {'negative_expected_net': 1776}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 75832803 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→USDC | 13.429105 USDC | 0.000938 USDC | 0.000000 USDC | 0.003558 USDC | -0.0024 | -1.95 |
| 75832804 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→USDC | 13.429105 USDC | 0.000938 USDC | 0.000000 USDC | 0.003558 USDC | -0.0024 | -1.95 |
| 75832805 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→USDC | 13.429105 USDC | 0.000938 USDC | 0.000000 USDC | 0.003558 USDC | -0.0024 | -1.95 |
| 75832803 | WETH→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH | 0.008647 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0024 | -1.91 |
| 75832804 | WETH→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH | 0.008647 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0024 | -1.91 |
| 75832805 | WETH→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH | 0.008647 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0024 | -1.91 |
| 75832806 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→USDC | 13.429105 USDC | 0.000938 USDC | 0.000000 USDC | 0.003561 USDC | -0.0024 | -1.95 |
| 75832807 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→USDC | 13.429105 USDC | 0.000938 USDC | 0.000000 USDC | 0.003561 USDC | -0.0024 | -1.95 |
| 75832807 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→USDC | 13.429105 USDC | 0.000938 USDC | 0.000000 USDC | 0.003561 USDC | -0.0024 | -1.95 |
| 75832806 | WETH→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH | 0.008647 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0024 | -1.92 |

## Fiabilité et décision
- Observations ghost : 9434 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
