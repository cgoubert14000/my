# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-26T02:42:17+00:00 ; durée 21.56 min ; blocs 75306316 → 75312777 (1809 vus)

## Connexion
- Requêtes RPC : 16336 ; erreurs : 0 ; latence p50/p95 : 129.9/1,399.0 ms
- Rafraîchissements d'état : 1809 ; âge des données au dernier bloc : 6.23 s ; changements de frais LP observés (pools à frais dynamiques) : 344
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 1601 ; cycles déclenchés par événement : 556 ; avance médiane sur le rafraîchissement multicall : 155 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,588.31 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 378 pools, 219 jetons, 11732 routes
- Par DEX : uniswap_v3 117, aerodrome 149, aerodrome_slipstream 77, pancakeswap_v3 25, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 125 (rejetés 2) → 530 jetons ; pools candidats 3475 (énumérés 224, par paires 0), mesurés 380, sous le plancher de 10000.0 $ : 2 → gardés 378 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1588.306107, 'cbBTC': 50021.286845, 'AERO': 0.418734}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,553,226 | 1,588.305008 | 75312780 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,725,252 | 0.031759 | 75312780 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,653,117 | 48.651276 | 75312780 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,685,570 | 0.031830 | 75312780 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 5,010,991 | 0.000020 | 75312780 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,965,590 | 1,585.799905 | 75312780 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,781,361 | 1,586.230828 | 75312780 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,691,544 | 0.031771 | 75312780 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,630,888 | 0.999509 | 75312780 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,499,725 | 2.388151 | 75312780 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,211,830 | 48,236.158183 | 75312780 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 185 | 1,882,138 | 1,586.001453 | 75312780 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,839,879 | 0.000020 | 75312780 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,359,637 | 0.030512 | 75312780 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,356,214 | 0.031816 | 75312780 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,324,158 | 1,456,987.421004 | 75312780 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,272,565 | 48.695234 | 75312780 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,097,033 | 0.863949 | 75312780 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v2 | WETH/USDC | 3000 | 1,089,398 | 1,588.223456 | 75312780 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,064,586 | 0.000000 | 75312780 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,061,578 | 16.188467 | 75312780 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,057,611 | 86.873502 | 75312780 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,011,018 | 0.000020 | 75312780 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 992,277 | 0.005547 | 75312780 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 940,516 | 472.048271 | 75312780 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 886,055 | 3,796.077476 | 75312780 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 874,121 | 0.000000 | 75312780 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 850,432 | 14,858.470837 | 75312780 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 835,971 | 21.518381 | 75312780 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 822,473 | 32,252,399.907154 | 75312780 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 738,032 | 0.000020 | 75312780 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 716,725 | 581,451.948746 | 75312780 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 687,167 | 23,090,346.080414 | 75312780 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 674,865 | 1,001.494569 | 75312780 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | XDP/USDC | 100 | 669,486 | 0.012512 | 75312780 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 651,039 | 0.038017 | 75312780 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 647,146 | 0.001611 | 75312780 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 597,672 | 97.576764 | 75312780 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 591,482 | 0.433756 | 75312780 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | ELSA/USDC | 100 | 582,520 | 0.088929 | 75312780 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 568,404 | 0.000003 | 75312780 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 537,724 | 0.797868 | 75312780 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 529,171 | 4,355,031.635693 | 75312780 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 488,425 | 0.028282 | 75312780 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | USDC/USDT | 100 | 483,875 | 1.000568 | 75312780 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/AERO | 10000 | 481,958 | 3,787.687205 | 75312780 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 455,901 | 1,585.782331 | 75312780 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 443,382 | 583,190.522757 | 75312780 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 410,938 | 353.904755 | 75312780 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 399,316 | 1.943946 | 75312780 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 8 | 386,099 | 1.000653 | 75312780 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 379,102 | 0.000008 | 75312780 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | WETH/USDC | 3000 | 374,942 | 1,589.898351 | 75312780 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 325,780 | 0.330801 | 75312780 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | AWE/USDC | 3000 | 322,271 | 0.043186 | 75312780 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | EURC/USDC | 500 | 301,568 | 1.069494 | 75312780 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| uniswap_v3 | WETH/USDC | 100 | 298,091 | 1,586.136288 | 75312780 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | WETH/SPX | 10000 | 297,708 | 5,882.510654 | 75312780 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,385 | 1.351522 | 75312780 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/MORPHO | 10000 | 293,242 | 0.634588 | 75312780 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |

## Recherche d'opportunités
- Cycles : 2362 ; routes examinées : 27710984 ; candidats optimisés : 21893 ; net attendu > 0 : 0 ; dernier cycle 1936.4 ms
- Rejets (moteur) : {'spread_below_threshold': 26941780, 'liquidity_below_min': 507170, 'negative_expected_net': 21893, 'cycle_budget_exhausted': 6498, 'borrow_bound_too_small': 88}
- Enregistrements de la session : 5611 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 5611} ; motifs de rejet : {'negative_expected_net': 5611}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 75312485 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC | 0.000290 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0014 | -1.03 |
| 75312485 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC | 0.000290 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0014 | -1.03 |
| 75312485 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.009340 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0014 | -1.04 |
| 75312485 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.009340 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0014 | -1.04 |
| 75312485 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 11.734054 USDC | 0.002921 USDC | 0.000000 USDC | 0.004557 USDC | -0.0015 | -1.39 |
| 75312485 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 11.734054 USDC | 0.002921 USDC | 0.000000 USDC | 0.004557 USDC | -0.0015 | -1.39 |
| 75311742 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 2.554771 USDC | 0.001080 USDC | 0.000000 USDC | 0.003350 USDC | -0.0021 | -8.89 |
| 75311742 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 2.554771 USDC | 0.001080 USDC | 0.000000 USDC | 0.003350 USDC | -0.0021 | -8.89 |
| 75311743 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 2.554771 USDC | 0.001080 USDC | 0.000000 USDC | 0.003350 USDC | -0.0021 | -8.89 |
| 75311745 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 2.554771 USDC | 0.001080 USDC | 0.000000 USDC | 0.003350 USDC | -0.0021 | -8.89 |

## Fiabilité et décision
- Observations ghost : 9434 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
