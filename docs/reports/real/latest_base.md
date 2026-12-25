# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-25T12:32:20+00:00 ; durée 227.89 min ; blocs 74989433 → 75057810 (18927 vus)

## Connexion
- Requêtes RPC : 179201 ; erreurs : 0 ; latence p50/p95 : 204.3/889.2 ms
- Rafraîchissements d'état : 18927 ; âge des données au dernier bloc : 3.56 s ; changements de frais LP observés (pools à frais dynamiques) : 7817
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 28020 ; cycles déclenchés par événement : 9783 ; avance médiane sur le rafraîchissement multicall : 282 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,609.36 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 381 pools, 221 jetons, 11784 routes
- Par DEX : uniswap_v3 120, aerodrome 148, aerodrome_slipstream 77, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3471 (énumérés 223, par paires 0), mesurés 383, sous le plancher de 10000.0 $ : 2 → gardés 381 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1585.501622, 'cbBTC': 49877.262096, 'AERO': 0.412966}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,435,854 | 1,609.361894 | 75057810 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,919,067 | 0.032008 | 75057810 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,726,086 | 49.010754 | 75057810 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,759,778 | 0.031993 | 75057810 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 5,022,210 | 1,611.730463 | 75057810 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,971,574 | 0.000020 | 75057810 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,848,964 | 1,611.778154 | 75057810 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,716,077 | 0.031995 | 75057810 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,645,006 | 0.999561 | 75057810 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,520,781 | 2.352129 | 75057810 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,255,374 | 47,629.826909 | 75057810 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,905,369 | 1,611.716632 | 75057810 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,837,740 | 0.000020 | 75057810 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,367,229 | 0.031998 | 75057810 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,090 | 0.863367 | 75057810 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,345,048 | 1,449,770.873398 | 75057810 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,338,911 | 0.030560 | 75057810 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,283,693 | 49.044186 | 75057810 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v2 | WETH/USDC | 3000 | 1,096,585 | 1,609.378685 | 75057810 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,084,549 | 0.000000 | 75057810 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,075,677 | 15.635664 | 75057810 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,057,910 | 86.824497 | 75057810 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 544 | 1,016,995 | 0.000020 | 75057810 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 999,834 | 0.005510 | 75057810 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 952,127 | 473.726902 | 75057810 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | DRB/WETH | 10000 | 898,855 | 0.000000 | 75057810 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/AERO | 3000 | 898,792 | 3,791.600184 | 75057810 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 856,537 | 14,787.696537 | 75057810 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4680 | 850,961 | 20.958094 | 75057810 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 827,583 | 32,888,862.530960 | 75057810 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 739,634 | 0.000020 | 75057810 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 729,121 | 574,605.614475 | 75057810 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 696,512 | 23,072,248.332536 | 75057810 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 680,757 | 1,005.540212 | 75057810 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | XDP/USDC | 100 | 677,800 | 0.012814 | 75057810 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 658,882 | 0.038816 | 75057810 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 654,146 | 0.001629 | 75057810 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 594,764 | 98.533405 | 75057810 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 585,453 | 0.089744 | 75057810 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | TIG/USDC | 10000 | 585,240 | 0.418498 | 75057810 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 553,807 | 0.000003 | 75057810 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 544,853 | 0.797868 | 75057810 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 542,139 | 4,259,596.870122 | 75057810 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 508,986 | 1.000407 | 75057810 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 491,053 | 0.028402 | 75057810 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 489,533 | 3,785.702166 | 75057810 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 460,769 | 1,611.896527 | 75057810 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 451,992 | 578,030.116466 | 75057810 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 419,126 | 350.445654 | 75057810 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 401,507 | 1.952842 | 75057810 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 8 | 385,057 | 1.000438 | 75057810 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 382,224 | 0.000008 | 75057810 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | WETH/USDC | 3000 | 377,763 | 1,615.593409 | 75057810 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 324,512 | 0.328786 | 75057810 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | AWE/USDC | 3000 | 320,979 | 0.042841 | 75057810 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 300,552 | 5,925.761006 | 75057810 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | EURC/USDC | 500 | 297,618 | 1.069106 | 75057810 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| uniswap_v3 | USDC/MORPHO | 10000 | 295,530 | 0.622501 | 75057810 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,385 | 1.351522 | 75057810 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/AERO | 10000 | 294,289 | 3,783.940460 | 75057810 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 28709 ; routes examinées : 338306856 ; candidats optimisés : 223340 ; net attendu > 0 : 0 ; dernier cycle 150.4 ms
- Rejets (moteur) : {'spread_below_threshold': 329002449, 'liquidity_below_min': 5641296, 'negative_expected_net': 223340, 'borrow_bound_too_small': 30521, 'unquotable': 2112, 'cycle_budget_exhausted': 647}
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
