# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-27T08:25:20+00:00 ; durée 51.7 min ; blocs 75832184 → 75847702 (4847 vus)

## Connexion
- Requêtes RPC : 35315 ; erreurs : 0 ; latence p50/p95 : 251.6/1,052.2 ms
- Rafraîchissements d'état : 4847 ; âge des données au dernier bloc : 4.16 s ; changements de frais LP observés (pools à frais dynamiques) : 1023
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 4374 ; cycles déclenchés par événement : 1745 ; avance médiane sur le rafraîchissement multicall : 197 ms
- Gaz : base fee 0.005600 gwei ; prix ETH (pool le plus profond) : 1,595.59 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 374 pools, 217 jetons, 11654 routes
- Par DEX : uniswap_v3 115, aerodrome 147, aerodrome_slipstream 77, pancakeswap_v3 25, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 123 (rejetés 2) → 528 jetons ; pools candidats 3464 (énumérés 222, par paires 0), mesurés 376, sous le plancher de 10000.0 $ : 2 → gardés 374 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1584.241361, 'cbBTC': 49470.642549, 'AERO': 0.405466}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,172,138 | 1,595.591381 | 75847703 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,740,519 | 0.032101 | 75847703 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,733,921 | 48.078081 | 75847703 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,673,875 | 0.032092 | 75847703 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,995,057 | 1,598.848463 | 75847703 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,577,369 | 0.000020 | 75847703 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,780,195 | 1,598.194545 | 75847703 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,693,358 | 0.032102 | 75847703 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,617,231 | 0.997696 | 75847703 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,460,604 | 2.454564 | 75847703 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,183,860 | 49,934.698830 | 75847703 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 371 | 1,886,635 | 1,598.696306 | 75847703 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,770,006 | 0.000020 | 75847703 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,365,802 | 0.030130 | 75847703 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,352,013 | 0.032058 | 75847703 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,327,404 | 1,463,202.608192 | 75847703 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,285,329 | 48.149285 | 75847703 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,097,200 | 0.863662 | 75847703 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v2 | WETH/USDC | 3000 | 1,092,006 | 1,595.482436 | 75847703 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,089,222 | 0.000000 | 75847703 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,056,582 | 16.393355 | 75847703 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,048,699 | 88.356373 | 75847703 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,005,072 | 0.000020 | 75847703 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 968,726 | 0.005358 | 75847703 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 939,513 | 483.140826 | 75847703 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 873,581 | 3,906.579606 | 75847703 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 863,043 | 0.000000 | 75847703 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 849,059 | 29,969,019.751364 | 75847703 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 840,771 | 15,029.968323 | 75847703 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4555 | 800,919 | 22.881753 | 75847703 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 730,768 | 0.000020 | 75847703 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 711,170 | 603,501.627711 | 75847703 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 685,490 | 23,403,386.496896 | 75847703 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 674,293 | 1,018.357021 | 75847703 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 644,706 | 0.037394 | 75847703 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 640,782 | 0.001599 | 75847703 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 631,445 | 0.011194 | 75847703 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | USDC/NOCK | 3000 | 583,275 | 102.453174 | 75847703 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 569,408 | 0.401856 | 75847703 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | ELSA/USDC | 100 | 563,109 | 0.083985 | 75847703 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 559,717 | 0.000003 | 75847703 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 540,057 | 0.798265 | 75847703 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 535,143 | 4,298,244.371584 | 75847703 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 512,884 | 1.000765 | 75847703 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 473,749 | 0.027046 | 75847703 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 468,532 | 3,877.159586 | 75847703 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 457,386 | 1,598.990671 | 75847703 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4052 | 436,878 | 606,710.080718 | 75847703 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 416,704 | 347.511336 | 75847703 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 402,073 | 1.953783 | 75847703 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 8 | 383,951 | 1.000674 | 75847703 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 374,943 | 1,597.957940 | 75847703 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 373,909 | 0.000008 | 75847703 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 324,028 | 0.043659 | 75847703 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 318,356 | 0.321974 | 75847703 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| uniswap_v3 | WETH/USDC | 100 | 296,998 | 1,598.261224 | 75847703 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,385 | 1.351521 | 75847703 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 290,781 | 0.032098 | 75847703 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | USDC/REPPO | 3000 | 285,762 | 55.650597 | 75847703 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| uniswap_v3 | WETH/DEGEN | 3000 | 285,537 | 3,490,856.806123 | 75847703 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |

## Recherche d'opportunités
- Cycles : 6590 ; routes examinées : 76799860 ; candidats optimisés : 12932 ; net attendu > 0 : 0 ; dernier cycle 1547.6 ms
- Rejets (moteur) : {'spread_below_threshold': 74698278, 'liquidity_below_min': 1159910, 'negative_expected_net': 12932, 'cycle_budget_exhausted': 2315, 'unquotable': 286, 'borrow_bound_too_small': 26}
- Enregistrements de la session : 1723 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 1723} ; motifs de rejet : {'negative_expected_net': 1723}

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
