# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-24T21:54:22+00:00 ; durée 42.68 min ; blocs 74781610 → 74794391 (4258 vus)

## Connexion
- Requêtes RPC : 38129 ; erreurs : 0 ; latence p50/p95 : 98.5/982.5 ms
- Rafraîchissements d'état : 4258 ; âge des données au dernier bloc : 9.84 s ; changements de frais LP observés (pools à frais dynamiques) : 1010
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 3899 ; cycles déclenchés par événement : 1517 ; avance médiane sur le rafraîchissement multicall : 130 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,543.92 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 379 pools, 220 jetons, 11470 routes
- Par DEX : uniswap_v3 119, aerodrome 146, aerodrome_slipstream 78, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 123 (rejetés 2) → 528 jetons ; pools candidats 3463 (énumérés 223, par paires 0), mesurés 381, sous le plancher de 10000.0 $ : 2 → gardés 379 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1542.293012, 'cbBTC': 48462.813775, 'AERO': 0.395049}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,379,006 | 1,543.924564 | 74794415 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 24,767,081 | 0.031897 | 74794415 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,609,062 | 46.504266 | 74794415 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,528,148 | 0.031827 | 74794415 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,853,447 | 1,547.817019 | 74794415 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,330,443 | 0.000021 | 74794415 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,718,017 | 1,548.305883 | 74794415 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,617,379 | 0.031892 | 74794415 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,546,302 | 0.999528 | 74794415 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,423,501 | 2.550939 | 74794415 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,180,390 | 46,902.094114 | 74794415 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 154 | 1,836,712 | 1,548.232589 | 74794415 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,811,920 | 0.000021 | 74794415 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,357,287 | 0.865017 | 74794415 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | USDC/VVV | 3000 | 1,332,407 | 0.030189 | 74794415 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,313,228 | 0.031837 | 74794415 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,305,692 | 46.455020 | 74794415 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | WETH/FAI | 10000 | 1,296,226 | 1,436,673.922352 | 74794415 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v2 | WETH/USDC | 3000 | 1,073,992 | 1,544.026047 | 74794415 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,070,531 | 15.832685 | 74794415 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,058,749 | 86.686969 | 74794415 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,047,511 | 0.000000 | 74794415 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 985,413 | 0.005626 | 74794415 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 484 | 984,374 | 0.000021 | 74794415 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 916,719 | 466.520137 | 74794415 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | DRB/WETH | 10000 | 863,547 | 0.000000 | 74794415 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/AERO | 3000 | 847,123 | 3,947.089830 | 74794415 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 828,673 | 14,643.309958 | 74794415 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 814,067 | 30,646,403.752211 | 74794415 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4525 | 808,617 | 22.525087 | 74794415 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 713,324 | 0.000021 | 74794415 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 699,569 | 574,377.513846 | 74794415 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 679,537 | 0.012878 | 74794415 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 674,649 | 22,531,986.285517 | 74794415 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 649,911 | 1,014.062380 | 74794415 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 645,575 | 0.037491 | 74794415 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 631,196 | 0.001637 | 74794415 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | TIG/USDC | 10000 | 597,611 | 0.436356 | 74794415 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | USDC/NOCK | 3000 | 583,804 | 102.267804 | 74794415 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 582,744 | 0.089016 | 74794415 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 522,697 | 0.797874 | 74794415 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 521,840 | 4,230,698.273330 | 74794415 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 500,579 | 1.000936 | 74794415 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | CRV/cbBTC | 3000 | 497,527 | 0.000003 | 74794415 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 478,643 | 0.027361 | 74794415 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 460,415 | 3,930.910839 | 74794415 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 433,626 | 575,504.398860 | 74794415 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 421,768 | 1,547.736061 | 74794415 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 402,066 | 350.894891 | 74794415 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 8 | 385,489 | 1.000842 | 74794415 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| uniswap_v3 | WETH/cbZEC | 10000 | 375,711 | 2.039675 | 74794415 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | WETH/USDC | 3000 | 370,004 | 1,551.278941 | 74794415 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 361,312 | 0.000008 | 74794415 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 318,201 | 0.322858 | 74794415 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | AWE/USDC | 3000 | 317,048 | 0.041798 | 74794415 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,385 | 1.351522 | 74794415 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 288,643 | 5,912.966317 | 74794415 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 286,277 | 3,262,390.275217 | 74794415 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | EURC/USDC | 500 | 285,465 | 1.070915 | 74794415 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 282,713 | 0.031897 | 74794415 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 5774 ; routes examinées : 66227780 ; candidats optimisés : 16899 ; net attendu > 0 : 0 ; dernier cycle 294.7 ms
- Rejets (moteur) : {'spread_below_threshold': 64300334, 'liquidity_below_min': 1147116, 'negative_expected_net': 16899, 'borrow_bound_too_small': 5866, 'cycle_budget_exhausted': 594}
- Enregistrements de la session : 608 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 608} ; motifs de rejet : {'negative_expected_net': 608}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 74793638 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v2]→WETH→[aerodrome_slipstream]→cbBTC | 0.000391 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0013 | -0.77 |
| 74793638 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v2]→WETH→[aerodrome_slipstream]→cbBTC | 0.000391 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0013 | -0.77 |
| 74793638 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v2]→WETH | 0.012399 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0016 | -0.91 |
| 74793638 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v2]→WETH | 0.012399 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0016 | -0.91 |
| 74793638 | USDC→[uniswap_v2]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 18.409626 USDC | 0.002366 USDC | 0.000000 USDC | 0.004165 USDC | -0.0017 | -0.98 |
| 74793638 | USDC→[uniswap_v2]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 18.409626 USDC | 0.002366 USDC | 0.000000 USDC | 0.004165 USDC | -0.0017 | -0.98 |
| 74793638 | cbBTC→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000391 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0022 | -1.28 |
| 74793638 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000391 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0022 | -1.28 |
| 74793638 | cbBTC→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000391 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0022 | -1.28 |
| 74793638 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000391 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0022 | -1.28 |

## Fiabilité et décision
- Observations ghost : 9430 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
