# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-21T15:38:22+00:00 ; durée 270.44 min ; blocs 73304477 → 73385602 (15025 vus)

## Connexion
- Requêtes RPC : 172110 ; erreurs : 0 ; latence p50/p95 : 379.8/971.5 ms
- Rafraîchissements d'état : 15025 ; âge des données au dernier bloc : 6.45 s ; changements de frais LP observés (pools à frais dynamiques) : 9593
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 16103 ; cycles déclenchés par événement : 6439 ; avance médiane sur le rafraîchissement multicall : 304 ms
- Gaz : base fee 0.005003 gwei ; prix ETH (pool le plus profond) : 1,477.42 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 220 jetons, 11762 routes
- Par DEX : uniswap_v3 117, aerodrome 146, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3476 (énumérés 225, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1487.459317, 'cbBTC': 45127.548934, 'AERO': 0.395591}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 67,943,907 | 1,477.417399 | 73385623 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,728,209 | 0.032811 | 73385623 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,953,156 | 50.999263 | 73385623 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,283,502 | 0.032843 | 73385623 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,590,064 | 1,476.255011 | 73385623 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,445,090 | 0.000022 | 73385623 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,603,894 | 1,476.114093 | 73385623 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,525,475 | 0.032807 | 73385623 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,435,782 | 2.555100 | 73385623 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,365,911 | 1.000003 | 73385623 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,142,154 | 44,498.809982 | 73385623 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,749,456 | 1,476.056050 | 73385623 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,599,471 | 0.000022 | 73385623 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,356,682 | 0.868888 | 73385623 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,314,776 | 1,278,705.158977 | 73385623 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,257,990 | 50.938773 | 73385623 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,247,603 | 0.032827 | 73385623 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,227,177 | 0.034720 | 73385623 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,053,175 | 87.606921 | 73385623 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,049,963 | 1,477.504446 | 73385623 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,006,890 | 18.698997 | 73385623 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 979,349 | 0.000000 | 73385623 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 923,600 | 0.005549 | 73385623 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 460 | 917,866 | 0.000022 | 73385623 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 873,840 | 482.223459 | 73385623 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 825,034 | 3,776.846984 | 73385623 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 785,677 | 0.000000 | 73385623 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 768,591 | 14,681.084850 | 73385623 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 768,566 | 31,967,374.503175 | 73385623 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4570 | 763,652 | 24.350460 | 73385623 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | XDP/USDC | 100 | 687,929 | 0.013177 | 73385623 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 663,624 | 589,423.845187 | 73385623 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 658,394 | 0.000022 | 73385623 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | QUID/USDC | 100 | 634,345 | 0.036440 | 73385623 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 619,340 | 24,234,587.866149 | 73385623 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 614,574 | 0.098506 | 73385623 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/MORPHO | 3000 | 608,366 | 924.664504 | 73385623 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 598,852 | 97.192608 | 73385623 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 595,522 | 0.001683 | 73385623 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 556,747 | 0.000003 | 73385623 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 549,086 | 0.369971 | 73385623 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 543,153 | 1.001376 | 73385623 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 500,004 | 0.798532 | 73385623 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 489,382 | 4,399,239.415061 | 73385623 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 451,836 | 3,757.429803 | 73385623 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 450,020 | 0.025055 | 73385623 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 412,057 | 1,476.285904 | 73385623 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 409,226 | 588,263.281536 | 73385623 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 371,105 | 341.667663 | 73385623 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 8 | 370,450 | 1.001382 | 73385623 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 366,026 | 1,480.191880 | 73385623 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 345,022 | 0.000009 | 73385623 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 318,787 | 0.032811 | 73385623 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | AWE/USDC | 3000 | 313,064 | 0.040754 | 73385623 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,360 | 1.358980 | 73385623 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/MORPHO | 10000 | 294,352 | 0.621104 | 73385623 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| uniswap_v3 | WETH/cbZEC | 10000 | 291,443 | 2.356931 | 73385623 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | WETH/SPX | 10000 | 288,792 | 5,972.014874 | 73385623 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 283,130 | 3,056,085.070262 | 73385623 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | EURC/USDC | 500 | 271,309 | 1.071117 | 73385623 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |

## Recherche d'opportunités
- Cycles : 21463 ; routes examinées : 252447806 ; candidats optimisés : 111510 ; net attendu > 0 : 0 ; dernier cycle 400.2 ms
- Rejets (moteur) : {'spread_below_threshold': 245562090, 'liquidity_below_min': 3412063, 'unquotable': 280962, 'borrow_bound_too_small': 213018, 'negative_expected_net': 111510, 'cycle_budget_exhausted': 92}
- Enregistrements de la session : 45474 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 45474} ; motifs de rejet : {'negative_expected_net': 45474}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 73341359 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341360 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341360 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341356 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341357 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341359 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341358 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341325 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341326 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341327 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |

## Fiabilité et décision
- Observations ghost : 9369 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
