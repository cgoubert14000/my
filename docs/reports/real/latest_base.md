# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-22T14:26:55+00:00 ; durée 237.84 min ; blocs 73724819 → 73796161 (7209 vus)

## Connexion
- Requêtes RPC : 109732 ; erreurs : 100 ; latence p50/p95 : 397.8/1,627.7 ms
- Rafraîchissements d'état : 7209 ; âge des données au dernier bloc : 8.57 s ; changements de frais LP observés (pools à frais dynamiques) : 6124
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 59889 ; cycles déclenchés par événement : 17345 ; avance médiane sur le rafraîchissement multicall : 376 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,473.71 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 378 pools, 220 jetons, 11680 routes
- Par DEX : uniswap_v3 117, aerodrome 146, aerodrome_slipstream 81, pancakeswap_v3 25, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3477 (énumérés 225, par paires 0), mesurés 381, sous le plancher de 10000.0 $ : 3 → gardés 378 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1466.192701, 'cbBTC': 45389.675531, 'AERO': 0.378787}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 67,678,364 | 1,473.707505 | 73796185 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,202,845 | 0.032500 | 73796185 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,964,720 | 50.574510 | 73796185 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,312,522 | 0.032464 | 73796185 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,632,304 | 0.000022 | 73796185 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,578,132 | 1,472.086910 | 73796185 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,603,336 | 1,472.281917 | 73796185 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,602,768 | 0.032498 | 73796185 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,392,351 | 2.645761 | 73796185 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,382,717 | 1.000003 | 73796185 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,178,829 | 42,797.634870 | 73796185 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 107 | 1,760,387 | 1,472.210631 | 73796185 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,682,748 | 0.000022 | 73796185 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,354,953 | 0.866786 | 73796185 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,307,819 | 1,285,863.208580 | 73796185 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,263,011 | 50.532163 | 73796185 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,251,493 | 0.032480 | 73796185 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,237,207 | 0.034246 | 73796185 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,062,978 | 85.998502 | 73796185 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,048,865 | 1,473.324674 | 73796185 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,013,899 | 18.321114 | 73796185 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 971,660 | 0.000000 | 73796185 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 936,806 | 0.005633 | 73796185 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 412 | 929,688 | 0.000022 | 73796185 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 870,838 | 474.621001 | 73796185 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 809,508 | 3,894.557624 | 73796185 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 776,206 | 14,626.460884 | 73796185 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | DRB/WETH | 10000 | 776,172 | 0.000000 | 73796185 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 769,571 | 31,608,765.193961 | 73796185 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 737,877 | 25.569386 | 73796185 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | XDP/USDC | 100 | 679,412 | 0.012864 | 73796185 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 662,642 | 587,609.821717 | 73796185 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 661,569 | 0.000022 | 73796185 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | QUID/USDC | 100 | 656,769 | 0.038630 | 73796185 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 626,332 | 23,709,527.665843 | 73796185 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 618,274 | 971.600014 | 73796185 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 596,833 | 0.001667 | 73796185 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 594,692 | 98.557169 | 73796185 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 580,819 | 0.088599 | 73796185 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 569,526 | 0.000003 | 73796185 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 537,830 | 0.354785 | 73796185 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 522,450 | 1.001527 | 73796185 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 498,954 | 0.797874 | 73796185 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 491,052 | 4,347,958.046558 | 73796185 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 450,183 | 0.025055 | 73796185 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 443,471 | 3,873.940273 | 73796185 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 410,789 | 1,472.146748 | 73796185 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4124 | 408,932 | 585,393.069488 | 73796185 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 386,493 | 345.620525 | 73796185 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 8 | 370,137 | 1.001466 | 73796185 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 365,411 | 1,475.968127 | 73796185 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 342,700 | 0.000008 | 73796185 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 316,696 | 0.041705 | 73796185 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | WETH/cbZEC | 10000 | 303,466 | 2.404566 | 73796185 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,959 | 1.362143 | 73796185 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 280,274 | 3,105,357.684202 | 73796185 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | WETH/SPX | 10000 | 274,159 | 5,971.647463 | 73796185 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 265,918 | 0.032499 | 73796185 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | WETH/AERO | 10000 | 262,332 | 3,891.247341 | 73796185 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |
| uniswap_v3 | EURC/USDC | 500 | 261,732 | 1.070099 | 73796185 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |

## Recherche d'opportunités
- Cycles : 24553 ; routes examinées : 286779040 ; candidats optimisés : 170445 ; net attendu > 0 : 0 ; dernier cycle 2562.6 ms
- Rejets (moteur) : {'spread_below_threshold': 279469329, 'liquidity_below_min': 4111580, 'unquotable': 502818, 'negative_expected_net': 170445, 'borrow_bound_too_small': 24819, 'cycle_budget_exhausted': 957}
- Enregistrements de la session : 22368 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 22368} ; motifs de rejet : {'negative_expected_net': 22368}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 73727168 | USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 10.081780 USDC | 0.003462 USDC | 0.000000 USDC | 0.004561 USDC | -0.0010 | -1.09 |
| 73727169 | USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 10.081780 USDC | 0.003462 USDC | 0.000000 USDC | 0.004561 USDC | -0.0010 | -1.09 |
| 73727168 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH | 0.006844 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0010 | -1.10 |
| 73727169 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH | 0.006844 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0010 | -1.10 |
| 73757692 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→AERO→[uniswap_v3]→cbBTC | 0.000197 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0013 | -1.53 |
| 73727168 | USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 9.314880 USDC | 0.003058 USDC | 0.000000 USDC | 0.004561 USDC | -0.0014 | -1.61 |
| 73727169 | USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 9.314880 USDC | 0.003058 USDC | 0.000000 USDC | 0.004561 USDC | -0.0014 | -1.61 |
| 73727168 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH | 0.006398 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0014 | -1.60 |
| 73727169 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→TIG→[aerodrome_slipstream]→WETH | 0.006398 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0014 | -1.60 |
| 73757692 | USDC→[uniswap_v3]→AERO→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 11.900515 USDC | 0.002928 USDC | 0.000000 USDC | 0.004439 USDC | -0.0014 | -1.27 |

## Fiabilité et décision
- Observations ghost : 9375 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
