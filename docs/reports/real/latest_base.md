# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-25T13:30:23+00:00 ; durée 285.94 min ; blocs 74989433 → 75075208 (24081 vus)

## Connexion
- Requêtes RPC : 224392 ; erreurs : 0 ; latence p50/p95 : 300.2/895.2 ms
- Rafraîchissements d'état : 24081 ; âge des données au dernier bloc : 6.48 s ; changements de frais LP observés (pools à frais dynamiques) : 10057
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 35451 ; cycles déclenchés par événement : 12396 ; avance médiane sur le rafraîchissement multicall : 275 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,585.15 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 381 pools, 221 jetons, 11784 routes
- Par DEX : uniswap_v3 120, aerodrome 148, aerodrome_slipstream 77, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3471 (énumérés 223, par paires 0), mesurés 383, sous le plancher de 10000.0 $ : 2 → gardés 381 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1585.501622, 'cbBTC': 49877.262096, 'AERO': 0.412966}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,709,016 | 1,585.145860 | 75075231 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,549,174 | 0.031998 | 75075231 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,606,510 | 49.053571 | 75075231 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,647,734 | 0.031993 | 75075231 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,975,167 | 1,585.731122 | 75075231 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,922,414 | 0.000020 | 75075231 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,814,291 | 1,585.927623 | 75075231 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,675,740 | 0.031993 | 75075231 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,606,010 | 0.999558 | 75075231 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,476,981 | 2.436049 | 75075231 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,220,465 | 47,671.554223 | 75075231 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 162 | 1,878,983 | 1,585.928425 | 75075231 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,825,718 | 0.000020 | 75075231 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,724 | 0.864074 | 75075231 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,346,932 | 0.031998 | 75075231 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,344,478 | 0.030802 | 75075231 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | WETH/FAI | 10000 | 1,326,122 | 1,446,900.425587 | 75075231 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,264,095 | 49.044183 | 75075231 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v2 | WETH/USDC | 3000 | 1,088,317 | 1,585.201871 | 75075231 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,077,756 | 15.557147 | 75075231 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,066,705 | 0.000000 | 75075231 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,057,910 | 86.824497 | 75075231 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 544 | 1,004,330 | 0.000020 | 75075231 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 989,518 | 0.005542 | 75075231 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 938,385 | 472.513938 | 75075231 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | DRB/WETH | 10000 | 884,511 | 0.000000 | 75075231 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/AERO | 3000 | 875,098 | 3,853.364807 | 75075231 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | USDC/SAPIEN | 4775 | 849,920 | 21.000407 | 75075231 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 844,723 | 14,772.347705 | 75075231 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 814,728 | 32,944,383.833090 | 75075231 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 731,420 | 0.000020 | 75075231 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 718,150 | 574,605.614475 | 75075231 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 687,559 | 22,984,832.723776 | 75075231 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 678,632 | 0.012826 | 75075231 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 668,897 | 1,009.736203 | 75075231 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 655,304 | 0.038450 | 75075231 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 644,870 | 0.001631 | 75075231 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 593,240 | 99.040256 | 75075231 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 585,240 | 0.418498 | 75075231 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | ELSA/USDC | 100 | 585,203 | 0.089674 | 75075231 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 556,467 | 0.000003 | 75075231 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 536,655 | 0.797868 | 75075231 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 534,726 | 4,247,759.253948 | 75075231 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 508,970 | 1.000508 | 75075231 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 488,712 | 0.028202 | 75075231 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 477,400 | 3,823.966784 | 75075231 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 455,272 | 1,585.166075 | 75075231 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 445,206 | 575,433.291032 | 75075231 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 411,771 | 352.205678 | 75075231 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 393,783 | 1.974277 | 75075231 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 8 | 386,228 | 1.000589 | 75075231 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 374,910 | 1,587.039014 | 75075231 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 373,852 | 0.000008 | 75075231 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 320,413 | 0.042690 | 75075231 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 320,295 | 0.322818 | 75075231 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| uniswap_v3 | EURC/USDC | 500 | 297,623 | 1.069132 | 75075231 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | WETH/SPX | 10000 | 296,030 | 5,925.761006 | 75075231 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,385 | 1.351522 | 75075231 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/MORPHO | 10000 | 290,591 | 0.633028 | 75075231 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 289,610 | 0.031996 | 75075231 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 36476 ; routes examinées : 429833184 ; candidats optimisés : 264185 ; net attendu > 0 : 0 ; dernier cycle 150.4 ms
- Rejets (moteur) : {'spread_below_threshold': 418174145, 'liquidity_below_min': 6970127, 'negative_expected_net': 264185, 'borrow_bound_too_small': 38288, 'unquotable': 2112, 'cycle_budget_exhausted': 647}
- Enregistrements de la session : 5239 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 5239} ; motifs de rejet : {'negative_expected_net': 5239}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 75039330 | WETH→[sushiswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.013714 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0023 | -1.15 |
| 75039330 | USDC→[pancakeswap_v3]→WETH→[sushiswap_v3]→USDC | 21.765210 USDC | 0.001069 USDC | 0.000000 USDC | 0.003618 USDC | -0.0023 | -1.17 |
| 75048848 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 2.437724 USDC | 0.000964 USDC | 0.000000 USDC | 0.003616 USDC | -0.0024 | -10.88 |
| 75048848 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 2.437724 USDC | 0.000964 USDC | 0.000000 USDC | 0.003616 USDC | -0.0024 | -10.88 |
| 75048849 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 2.437724 USDC | 0.000964 USDC | 0.000000 USDC | 0.003616 USDC | -0.0024 | -10.88 |
| 75048850 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 2.437724 USDC | 0.000964 USDC | 0.000000 USDC | 0.003616 USDC | -0.0024 | -10.88 |
| 75048868 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 2.437724 USDC | 0.000964 USDC | 0.000000 USDC | 0.003616 USDC | -0.0024 | -10.88 |
| 75048868 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 2.437724 USDC | 0.000964 USDC | 0.000000 USDC | 0.003616 USDC | -0.0024 | -10.88 |
| 75048848 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.001538 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0024 | -10.72 |
| 75048848 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.001538 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0024 | -10.72 |

## Fiabilité et décision
- Observations ghost : 9430 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
