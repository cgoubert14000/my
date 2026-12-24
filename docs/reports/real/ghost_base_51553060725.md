# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-24T12:18:01+00:00 ; durée 162.06 min ; blocs 74572882 → 74621498 (9195 vus)

## Connexion
- Requêtes RPC : 94510 ; erreurs : 15 ; latence p50/p95 : 378.7/1,479.7 ms
- Rafraîchissements d'état : 9195 ; âge des données au dernier bloc : 6.68 s ; changements de frais LP observés (pools à frais dynamiques) : 3780
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 8591 ; cycles déclenchés par événement : 3716 ; avance médiane sur le rafraîchissement multicall : 330 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,561.92 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 377 pools, 221 jetons, 11362 routes
- Par DEX : uniswap_v3 116, aerodrome 147, aerodrome_slipstream 78, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3470 (énumérés 224, par paires 0), mesurés 379, sous le plancher de 10000.0 $ : 2 → gardés 377 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1567.997093, 'cbBTC': 48170.286458, 'AERO': 0.392228}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,013,926 | 1,561.919324 | 74621498 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 24,972,670 | 0.032366 | 74621498 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,758,262 | 45.781607 | 74621498 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,539,827 | 0.032407 | 74621498 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,936,611 | 0.000021 | 74621498 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,905,122 | 1,561.158403 | 74621498 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,738,295 | 1,560.613003 | 74621498 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,636,755 | 0.032369 | 74621498 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,538,638 | 0.999562 | 74621498 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,433,930 | 2.529123 | 74621498 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,222,784 | 46,188.207863 | 74621498 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 169 | 1,854,527 | 1,560.536060 | 74621498 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,737,859 | 0.000021 | 74621498 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,102 | 0.865242 | 74621498 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | USDC/VVV | 3000 | 1,337,982 | 0.029266 | 74621498 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,336,303 | 45.855846 | 74621498 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,322,555 | 0.032392 | 74621498 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,311,398 | 1,436,532.990801 | 74621498 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v2 | WETH/USDC | 3000 | 1,080,096 | 1,562.042263 | 74621498 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,075,423 | 15.642117 | 74621498 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,060,963 | 86.325474 | 74621498 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,053,894 | 0.000000 | 74621498 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 484 | 982,037 | 0.000021 | 74621498 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 979,211 | 0.005527 | 74621498 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 925,070 | 471.306551 | 74621498 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | DRB/WETH | 10000 | 881,748 | 0.000000 | 74621498 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/AERO | 3000 | 853,686 | 3,948.413749 | 74621498 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 827,654 | 14,559.408484 | 74621498 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 825,539 | 30,794,259.110449 | 74621498 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4570 | 791,188 | 23.223780 | 74621498 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 713,285 | 0.000021 | 74621498 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/TOSHI | 10000 | 710,304 | 20,999,297.270809 | 74621498 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/BRETT | 10000 | 704,136 | 583,084.696977 | 74621498 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 687,617 | 0.013175 | 74621498 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 637,712 | 1,046.395192 | 74621498 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 634,738 | 0.036445 | 74621498 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 632,333 | 0.001652 | 74621498 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 600,048 | 96.805584 | 74621498 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 590,576 | 0.426409 | 74621498 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | ELSA/USDC | 100 | 571,277 | 0.086039 | 74621498 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 531,331 | 4,175,851.265995 | 74621498 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 528,789 | 0.797874 | 74621498 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | CRV/cbBTC | 3000 | 528,726 | 0.000003 | 74621498 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 515,672 | 1.000983 | 74621498 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/AERO | 10000 | 465,103 | 3,976.596739 | 74621498 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 463,658 | 0.026132 | 74621498 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 435,221 | 581,025.378575 | 74621498 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 425,845 | 1,561.256481 | 74621498 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 408,510 | 347.826501 | 74621498 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 8 | 386,433 | 1.001007 | 74621498 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| uniswap_v3 | WETH/cbZEC | 10000 | 375,515 | 2.082021 | 74621498 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | WETH/USDC | 3000 | 372,153 | 1,565.513513 | 74621498 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 362,166 | 0.000008 | 74621498 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 333,321 | 0.322215 | 74621498 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | AWE/USDC | 3000 | 317,539 | 0.041927 | 74621498 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | EURC/USDC | 500 | 298,837 | 1.068729 | 74621498 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | USDC/MAI (stable) | 3000 | 293,189 | 1.361146 | 74621498 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 290,102 | 5,990.887088 | 74621498 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 289,278 | 3,268,754.387435 | 74621498 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 282,638 | 0.032365 | 74621498 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 12910 ; routes examinées : 146683420 ; candidats optimisés : 113247 ; net attendu > 0 : 13 ; dernier cycle 2178.6 ms
- Rejets (moteur) : {'spread_below_threshold': 142134569, 'liquidity_below_min': 2763224, 'negative_expected_net': 113234, 'borrow_bound_too_small': 18924, 'cycle_budget_exhausted': 405}
- Enregistrements de la session : 26701 ; net attendu > 0 : 13 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 26701} ; motifs de rejet : {'below_safety_margin': 13, 'negative_expected_net': 26688, 'p_lower_below_threshold': 13}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 74581414 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 121.415664 USDC | 0.025580 USDC | 0.000000 USDC | 0.003537 USDC | 0.022043 USDC (0.0203 €) | — | 1.82 | 0.103 (n=139) | REJECTED | below_safety_margin(22043<24283), p_lower_below_threshold(0.10<0.75) |
| 74581414 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.077585 WETH | 0.000016 WETH | 0.000000 WETH | 0.000002 WETH | 0.000014 WETH (0.0203 €) | — | 1.81 | 0.103 (n=139) | REJECTED | below_safety_margin(14021313780571<15517084270062), p_lower_below_threshold(0.10<0.75) |
| 74581414 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 117.069661 USDC | 0.018701 USDC | 0.000000 USDC | 0.003537 USDC | 0.015164 USDC (0.0140 €) | — | 1.30 | 0.129 (n=413) | REJECTED | below_safety_margin(15164<23413), p_lower_below_threshold(0.13<0.75) |
| 74581414 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.074823 WETH | 0.000012 WETH | 0.000000 WETH | 0.000002 WETH | 0.000010 WETH (0.0139 €) | — | 1.29 | 0.129 (n=413) | REJECTED | below_safety_margin(9645148947168<14964605028224), p_lower_below_threshold(0.13<0.75) |
| 74581414 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000739 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0053 €) | — | 1.62 | 0.296 (n=1786) | REJECTED | below_safety_margin(12<14), p_lower_below_threshold(0.30<0.75) |
| 74581414 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 38.096313 USDC | 0.010464 USDC | 0.000000 USDC | 0.004732 USDC | 0.005732 USDC (0.0053 €) | — | 1.50 | 0.296 (n=1786) | REJECTED | below_safety_margin(5732<7619), p_lower_below_threshold(0.30<0.75) |
| 74581414 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.023627 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0052 €) | — | 1.51 | 0.296 (n=1786) | REJECTED | below_safety_margin(3570093680788<4725381498786), p_lower_below_threshold(0.30<0.75) |
| 74581414 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001546 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0049 €) | — | 0.71 | 0.296 (n=1786) | REJECTED | below_safety_margin(11<30), p_lower_below_threshold(0.30<0.75) |
| 74581414 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 76.736469 USDC | 0.009778 USDC | 0.000000 USDC | 0.004732 USDC | 0.005046 USDC (0.0046 €) | — | 0.66 | 0.296 (n=1786) | REJECTED | below_safety_margin(5046<15347), p_lower_below_threshold(0.30<0.75) |
| 74581414 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.047994 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0046 €) | — | 0.66 | 0.296 (n=1786) | REJECTED | below_safety_margin(3172870706508<9598702373983), p_lower_below_threshold(0.30<0.75) |
| 74581414 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001077 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0035 €) | — | 0.74 | 0.296 (n=1786) | REJECTED | below_safety_margin(8<21), p_lower_below_threshold(0.30<0.75) |
| 74581414 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.033658 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0033 €) | — | 0.67 | 0.296 (n=1786) | REJECTED | below_safety_margin(2267852633751<6731694428731), p_lower_below_threshold(0.30<0.75) |
| 74581414 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 52.866348 USDC | 0.008291 USDC | 0.000000 USDC | 0.004732 USDC | 0.003559 USDC (0.0033 €) | — | 0.67 | 0.296 (n=1786) | REJECTED | below_safety_margin(3559<10573), p_lower_below_threshold(0.30<0.75) |

## Fiabilité et décision
- Observations ghost : 9424 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
