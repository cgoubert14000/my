# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-17T21:33:52+00:00 ; durée 127.89 min ; blocs 71725881 → 71764244 (2391 vus)

## Connexion
- Requêtes RPC : 57685 ; erreurs : 0 ; latence p50/p95 : 877.2/1,581.3 ms
- Rafraîchissements d'état : 2391 ; âge des données au dernier bloc : 8.19 s ; changements de frais LP observés (pools à frais dynamiques) : 3415
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 2225 ; cycles déclenchés par événement : 772 ; avance médiane sur le rafraîchissement multicall : 274 ms
- Gaz : base fee 0.005003 gwei ; prix ETH (pool le plus profond) : 1,490.59 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 384 pools, 225 jetons, 11534 routes
- Par DEX : uniswap_v3 116, aerodrome 150, aerodrome_slipstream 82, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 129 (rejetés 2) → 534 jetons ; pools candidats 3501 (énumérés 231, par paires 0), mesurés 386, sous le plancher de 10000.0 $ : 2 → gardés 384 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1487.457992, 'cbBTC': 46073.699896, 'AERO': 0.352519}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,370,446 | 1,490.590670 | 71764268 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,645,091 | 0.032424 | 71764268 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,677,409 | 56.294469 | 71764268 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,954,557 | 0.032361 | 71764268 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,445,709 | 1,490.487041 | 71764268 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,215,339 | 0.000022 | 71764268 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,886,252 | 0.032426 | 71764268 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,553,800 | 1,490.579980 | 71764268 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,418,095 | 0.999761 | 71764268 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,387,268 | 2.801997 | 71764268 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,224,273 | 42,014.605359 | 71764268 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 177 | 1,814,592 | 1,490.736287 | 71764268 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,616,985 | 0.000022 | 71764268 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,382,948 | 1,176,446.817493 | 71764268 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,356,756 | 0.868556 | 71764268 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,283,686 | 56.409878 | 71764268 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,278,487 | 0.032353 | 71764268 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,212,951 | 0.037879 | 71764268 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,073,021 | 84.396152 | 71764268 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,055,160 | 1,490.567546 | 71764268 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,044,742 | 0.000000 | 71764268 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,041,103 | 17.044451 | 71764268 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | CLANKER/WETH | 10000 | 991,036 | 0.005981 | 71764268 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 448 | 983,224 | 0.000022 | 71764268 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 895,360 | 450.409168 | 71764268 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 802,147 | 13,889.956488 | 71764268 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 781,522 | 4,175.580070 | 71764268 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 779,834 | 31,549,849.506414 | 71764268 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 777,719 | 23.612114 | 71764268 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | DRB/WETH | 10000 | 749,783 | 0.000000 | 71764268 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 673,843 | 578,361.324323 | 71764268 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 670,232 | 0.000022 | 71764268 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | ELSA/USDC | 100 | 657,853 | 0.112249 | 71764268 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 646,525 | 22,932,402.625296 | 71764268 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 621,580 | 90.214748 | 71764268 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/MORPHO | 3000 | 619,051 | 1,012.095333 | 71764268 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 611,058 | 0.034326 | 71764268 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | CRV/cbBTC | 3000 | 605,381 | 0.000003 | 71764268 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 603,284 | 0.001658 | 71764268 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 601,500 | 0.010141 | 71764268 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 505,580 | 4,193,150.601466 | 71764268 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 504,273 | 0.799149 | 71764268 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | USDC/USDT | 100 | 498,128 | 1.000600 | 71764268 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | TIG/USDC | 10000 | 493,114 | 0.298028 | 71764268 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 477,436 | 0.027330 | 71764268 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 435,327 | 4,145.892916 | 71764268 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 418,510 | 1,490.462696 | 71764268 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4070 | 416,688 | 580,129.193295 | 71764268 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 8 | 371,339 | 1.000524 | 71764268 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 368,470 | 1,493.982765 | 71764268 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 368,347 | 360.136471 | 71764268 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 347,127 | 2.196715 | 71764268 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 344,741 | 0.000008 | 71764268 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 315,009 | 0.041262 | 71764268 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71764268 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 287,904 | 6,116.539375 | 71764268 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 8409 | 269,578 | 56.303112 | 71764268 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/DEGEN | 3000 | 264,750 | 3,082,883.391172 | 71764268 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 258,899 | 30.757535 | 71764268 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 256,881 | 0.032422 | 71764268 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 3162 ; routes examinées : 36470508 ; candidats optimisés : 5352 ; net attendu > 0 : 0 ; dernier cycle 360.7 ms
- Rejets (moteur) : {'spread_below_threshold': 35518929, 'liquidity_below_min': 542690, 'negative_expected_net': 5352, 'borrow_bound_too_small': 3165, 'unquotable': 66}
- Enregistrements de la session : 164 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 164} ; motifs de rejet : {'negative_expected_net': 164}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 71762864 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.001187 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0026 | -16.27 |
| 71762864 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 1.719421 USDC | 0.000478 USDC | 0.000000 USDC | 0.003357 USDC | -0.0026 | -16.74 |
| 71762864 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 1.543633 USDC | 0.000367 USDC | 0.000000 USDC | 0.003357 USDC | -0.0028 | -19.37 |
| 71762864 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.001056 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0028 | -18.99 |
| 71762864 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 1.155828 USDC | 0.000205 USDC | 0.000000 USDC | 0.003357 USDC | -0.0029 | -27.27 |
| 71762864 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.000778 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -27.19 |
| 71762864 | cbBTC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.000092 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0030 | -7.63 |
| 71762813 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 0.999999 USDC | 0.000124 USDC | 0.000000 USDC | 0.003357 USDC | -0.0030 | -32.33 |
| 71762813 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.000680 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0030 | -31.90 |
| 71762786 | USDC→[aerodrome]→OWB→[uniswap_v3]→USDC | 0.999999 USDC | -0.000108 USDC | 0.000000 USDC | 0.003151 USDC | -0.0030 | -32.59 |

## Fiabilité et décision
- Observations ghost : 9337 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
