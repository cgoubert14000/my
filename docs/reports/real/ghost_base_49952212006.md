# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-17T03:42:12+00:00 ; durée 106.4 min ; blocs 71410840 → 71442753 (10417 vus)

## Connexion
- Requêtes RPC : 86592 ; erreurs : 48 ; latence p50/p95 : 168.1/1,154.7 ms
- Rafraîchissements d'état : 10417 ; âge des données au dernier bloc : 6.3 s ; changements de frais LP observés (pools à frais dynamiques) : 3188
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 14290 ; cycles déclenchés par événement : 4527 ; avance médiane sur le rafraîchissement multicall : 127 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,394.56 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 223 jetons, 11322 routes
- Par DEX : uniswap_v3 116, aerodrome 148, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 125 (rejetés 2) → 530 jetons ; pools candidats 3487 (énumérés 228, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1391.398328, 'cbBTC': 44976.70433, 'AERO': 0.332822}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,440,575 | 1,394.564056 | 71442753 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,966,590 | 0.031015 | 71442753 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,307,279 | 55.227771 | 71442753 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,898,817 | 0.031023 | 71442753 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,054,488 | 1,397.751674 | 71442753 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,899,762 | 0.000022 | 71442753 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,802,098 | 0.031006 | 71442753 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,437,269 | 1,397.754143 | 71442753 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,364,932 | 0.999960 | 71442753 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,312,697 | 2.994022 | 71442753 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,096,164 | 41,408.182319 | 71442753 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 286 | 1,705,831 | 1,397.716598 | 71442753 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,562,755 | 0.000022 | 71442753 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,304,636 | 1,157,085.488234 | 71442753 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,230,774 | 0.031038 | 71442753 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,197,618 | 55.182450 | 71442753 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,196,581 | 0.039843 | 71442753 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,073,453 | 84.328282 | 71442753 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,056,076 | 16.402380 | 71442753 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,020,466 | 1,394.145899 | 71442753 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 985,023 | 0.000000 | 71442753 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 967,839 | 0.006295 | 71442753 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 964,405 | 0.000022 | 71442753 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 862,886 | 0.873452 | 71442753 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 840,286 | 443.183971 | 71442753 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 779,577 | 4,172.679534 | 71442753 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 775,523 | 14,269.332528 | 71442753 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 725,820 | 25.918841 | 71442753 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 723,392 | 32,229,847.103268 | 71442753 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 704,244 | 0.000000 | 71442753 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 665,966 | 0.000022 | 71442753 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 634,955 | 566,268.633639 | 71442753 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 625,738 | 0.101874 | 71442753 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | USDC/NOCK | 3000 | 618,717 | 91.051494 | 71442753 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/TOSHI | 10000 | 617,159 | 22,149,356.233460 | 71442753 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 608,657 | 0.010375 | 71442753 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 601,464 | 0.033493 | 71442753 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 583,664 | 0.001622 | 71442753 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 576,980 | 1,008.488302 | 71442753 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 480,048 | 0.282614 | 71442753 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 473,643 | 0.027023 | 71442753 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 472,197 | 4,207,439.791949 | 71442753 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 471,692 | 0.799472 | 71442753 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | CRV/cbBTC | 3000 | 471,202 | 0.000003 | 71442753 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/AERO | 10000 | 407,365 | 4,159.329651 | 71442753 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 398,017 | 1,397.678976 | 71442753 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 394,126 | 562,911.030937 | 71442753 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 8 | 371,221 | 1.000973 | 71442753 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 356,530 | 1,398.064918 | 71442753 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 350,184 | 355.618418 | 71442753 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 329,310 | 0.000007 | 71442753 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 329,306 | 2.114008 | 71442753 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 318,991 | 0.042312 | 71442753 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 316,893 | 1.000879 | 71442753 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71442753 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 274,544 | 5,887.619302 | 71442753 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 8409 | 268,343 | 55.276613 | 71442753 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 258,510 | 30.850289 | 71442753 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| uniswap_v3 | WETH/USDC | 100 | 251,405 | 1,397.858652 | 71442753 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | DOLA/USDC (stable) | 3000 | 250,803 | 0.691325 | 71442753 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 14943 ; routes examinées : 169184646 ; candidats optimisés : 59699 ; net attendu > 0 : 0 ; dernier cycle 1476.4 ms
- Rejets (moteur) : {'spread_below_threshold': 164457181, 'liquidity_below_min': 2991791, 'unquotable': 107658, 'negative_expected_net': 59699, 'borrow_bound_too_small': 14996, 'cycle_budget_exhausted': 6293}
- Enregistrements de la session : 4539 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 4539} ; motifs de rejet : {'negative_expected_net': 4539}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 71426609 | WETH→[aerodrome_slipstream]→cbBTC→[aerodrome]→WETH | 0.002333 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -6.81 |
| 71426628 | WETH→[aerodrome_slipstream]→cbBTC→[aerodrome]→WETH | 0.002333 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -6.81 |
| 71426629 | WETH→[aerodrome_slipstream]→cbBTC→[aerodrome]→WETH | 0.002333 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -6.81 |
| 71426608 | WETH→[aerodrome_slipstream]→cbBTC→[aerodrome]→WETH | 0.002333 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -6.81 |
| 71426609 | WETH→[aerodrome_slipstream]→cbBTC→[aerodrome]→WETH | 0.002333 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -6.81 |
| 71426610 | WETH→[aerodrome_slipstream]→cbBTC→[aerodrome]→WETH | 0.002333 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -6.81 |
| 71426629 | WETH→[aerodrome_slipstream]→cbBTC→[aerodrome]→WETH | 0.002333 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -6.81 |
| 71426630 | WETH→[aerodrome_slipstream]→cbBTC→[aerodrome]→WETH | 0.002333 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -6.81 |
| 71426611 | WETH→[aerodrome_slipstream]→cbBTC→[aerodrome]→WETH | 0.002333 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -6.82 |
| 71426612 | WETH→[aerodrome_slipstream]→cbBTC→[aerodrome]→WETH | 0.002333 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -6.82 |

## Fiabilité et décision
- Observations ghost : 9328 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
