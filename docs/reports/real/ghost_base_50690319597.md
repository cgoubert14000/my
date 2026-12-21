# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-21T00:58:41+00:00 ; durée 112.94 min ; blocs 73087821 → 73121691 (8055 vus)

## Connexion
- Requêtes RPC : 75356 ; erreurs : 8 ; latence p50/p95 : 470.2/1,598.0 ms
- Rafraîchissements d'état : 8055 ; âge des données au dernier bloc : 8.62 s ; changements de frais LP observés (pools à frais dynamiques) : 2781
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 10978 ; cycles déclenchés par événement : 4055 ; avance médiane sur le rafraîchissement multicall : 278 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,525.29 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 224 jetons, 12064 routes
- Par DEX : uniswap_v3 116, aerodrome 150, aerodrome_slipstream 83, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3479 (énumérés 230, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1527.910853, 'cbBTC': 46122.955867, 'AERO': 0.406696}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,921,207 | 1,525.293812 | 73121716 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,148,351 | 0.033146 | 73121716 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,285,764 | 49.508313 | 73121716 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,467,462 | 0.033132 | 73121716 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,701,301 | 1,522.971814 | 73121716 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,440,137 | 0.000022 | 73121716 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,697,523 | 0.033136 | 73121716 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,662,057 | 1,523.066153 | 73121716 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,495,646 | 2.468022 | 73121716 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,417,854 | 1.000003 | 73121716 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,200,074 | 44,965.116032 | 73121716 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 162 | 1,802,773 | 1,523.021272 | 73121716 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,698,871 | 0.000022 | 73121716 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,357,722 | 0.868329 | 73121716 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,354,688 | 1,283,794.522477 | 73121716 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,306,484 | 49.518702 | 73121716 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,278,202 | 0.033156 | 73121716 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,260,476 | 0.032546 | 73121716 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,066,791 | 1,525.521781 | 73121716 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,053,618 | 87.533276 | 73121716 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,015,376 | 18.261523 | 73121716 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,004,143 | 0.000000 | 73121716 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 945,303 | 0.005448 | 73121716 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 508 | 935,979 | 0.000022 | 73121716 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 903,878 | 478.420152 | 73121716 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 852,353 | 3,764.844283 | 73121716 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 818,268 | 0.000000 | 73121716 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 796,598 | 31,595,686.307383 | 73121716 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 791,353 | 14,437.834454 | 73121716 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4510 | 690,379 | 27.892554 | 73121716 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/BRETT | 10000 | 683,295 | 594,199.947025 | 73121716 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 671,909 | 0.000022 | 73121716 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 652,568 | 0.011886 | 73121716 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | ELSA/USDC | 100 | 639,281 | 0.106051 | 73121716 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 635,905 | 24,461,172.320636 | 73121716 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 630,433 | 900.849104 | 73121716 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 620,282 | 90.593005 | 73121716 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 613,558 | 0.034542 | 73121716 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 608,542 | 0.001683 | 73121716 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 583,353 | 0.000003 | 73121716 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 557,631 | 0.378455 | 73121716 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 541,844 | 1.000929 | 73121716 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 516,223 | 0.798482 | 73121716 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 505,631 | 4,392,274.769855 | 73121716 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 467,118 | 3,737.324264 | 73121716 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 453,773 | 0.025363 | 73121716 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 423,801 | 1,522.875409 | 73121716 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 420,683 | 596,918.947797 | 73121716 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 379,246 | 347.223357 | 73121716 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 8 | 372,669 | 1.000984 | 73121716 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 371,939 | 1,526.455309 | 73121716 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 353,679 | 0.000009 | 73121716 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 313,358 | 2.310930 | 73121716 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 312,413 | 0.040585 | 73121716 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/MORPHO | 10000 | 309,219 | 0.586723 | 73121716 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,493 | 1.357931 | 73121716 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 292,776 | 6,193.273997 | 73121716 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 287,820 | 3,136,167.551095 | 73121716 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/AERO | 10000 | 280,338 | 3,742.492538 | 73121716 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |
| uniswap_v3 | EURC/USDC | 500 | 267,745 | 1.068307 | 73121716 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |

## Recherche d'opportunités
- Cycles : 12109 ; routes examinées : 146082976 ; candidats optimisés : 80627 ; net attendu > 0 : 0 ; dernier cycle 221.1 ms
- Rejets (moteur) : {'spread_below_threshold': 142253927, 'liquidity_below_min': 2051386, 'borrow_bound_too_small': 280489, 'negative_expected_net': 80627, 'cycle_budget_exhausted': 113}
- Enregistrements de la session : 14280 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 14280} ; motifs de rejet : {'negative_expected_net': 14280}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 73096249 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096249 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096269 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096270 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096270 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096271 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096272 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096273 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096297 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096298 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |

## Fiabilité et décision
- Observations ghost : 9369 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
