# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-22T08:27:42+00:00 ; durée 234.84 min ; blocs 73617954 → 73688416 (25441 vus)

## Connexion
- Requêtes RPC : 199364 ; erreurs : 0 ; latence p50/p95 : 187.3/855.4 ms
- Rafraîchissements d'état : 25441 ; âge des données au dernier bloc : 4.23 s ; changements de frais LP observés (pools à frais dynamiques) : 8903
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 26383 ; cycles déclenchés par événement : 8265 ; avance médiane sur le rafraîchissement multicall : 249 ms
- Gaz : base fee 0.005014 gwei ; prix ETH (pool le plus profond) : 1,453.37 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 378 pools, 220 jetons, 11678 routes
- Par DEX : uniswap_v3 115, aerodrome 146, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3477 (énumérés 225, par paires 0), mesurés 380, sous le plancher de 10000.0 $ : 2 → gardés 378 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1500.259618, 'cbBTC': 45688.170989, 'AERO': 0.384484}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 66,899,924 | 1,453.365141 | 73688416 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,856,060 | 0.032307 | 73688416 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,926,237 | 49.736034 | 73688416 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,249,641 | 0.032373 | 73688416 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,670,152 | 0.000022 | 73688416 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,526,055 | 1,457.053594 | 73688416 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,558,315 | 1,457.617144 | 73688416 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,522,416 | 0.032312 | 73688416 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,381,461 | 2.671293 | 73688416 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,363,882 | 1.000003 | 73688416 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,151,624 | 42,683.509553 | 73688416 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 301 | 1,725,136 | 1,457.192478 | 73688416 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,673,744 | 0.000022 | 73688416 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,357,286 | 0.868367 | 73688416 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,292,486 | 1,280,457.865700 | 73688416 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,246,407 | 49.700170 | 73688416 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,239,057 | 0.032354 | 73688416 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,233,252 | 0.034322 | 73688416 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,063,226 | 85.958316 | 73688416 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,041,567 | 1,453.249925 | 73688416 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,017,721 | 18.144852 | 73688416 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 959,556 | 0.000000 | 73688416 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 934,441 | 0.005686 | 73688416 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 909,103 | 0.000022 | 73688416 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 862,521 | 476.016307 | 73688416 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 798,918 | 3,886.552644 | 73688416 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 767,939 | 0.000000 | 73688416 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 767,133 | 14,757.955683 | 73688416 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 760,554 | 31,422,662.307277 | 73688416 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 734,112 | 25.743778 | 73688416 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | XDP/USDC | 100 | 679,757 | 0.012875 | 73688416 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 656,592 | 0.000022 | 73688416 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 652,076 | 591,453.500132 | 73688416 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | QUID/USDC | 100 | 649,714 | 0.037922 | 73688416 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 616,038 | 23,780,858.541394 | 73688416 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 614,255 | 953.886856 | 73688416 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | ELSA/USDC | 100 | 596,669 | 0.093073 | 73688416 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 591,937 | 0.001666 | 73688416 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 591,185 | 99.729966 | 73688416 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | CRV/cbBTC | 3000 | 552,844 | 0.000003 | 73688416 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 539,093 | 0.356493 | 73688416 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 492,067 | 0.797874 | 73688416 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 483,622 | 4,359,438.116414 | 73688416 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 451,830 | 1.001826 | 73688416 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 446,771 | 0.024789 | 73688416 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 438,288 | 3,873.831121 | 73688416 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 405,671 | 1,456.805810 | 73688416 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4109 | 401,852 | 587,948.908219 | 73688416 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 381,232 | 345.620525 | 73688416 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 8 | 370,028 | 1.001781 | 73688416 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 363,002 | 1,456.867068 | 73688416 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 339,729 | 0.000008 | 73688416 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 320,492 | 0.042711 | 73688416 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 316,934 | 0.032304 | 73688416 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,959 | 1.362143 | 73688416 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/cbZEC | 10000 | 297,311 | 2.422614 | 73688416 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/MORPHO | 10000 | 282,353 | 0.652347 | 73688416 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| uniswap_v3 | WETH/DEGEN | 3000 | 279,094 | 3,048,723.196831 | 73688416 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | WETH/SPX | 10000 | 271,056 | 5,941.663225 | 73688416 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | EURC/USDC | 500 | 261,368 | 1.070614 | 73688416 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |

## Recherche d'opportunités
- Cycles : 33705 ; routes examinées : 393606990 ; candidats optimisés : 221232 ; net attendu > 0 : 56 ; dernier cycle 273.0 ms
- Rejets (moteur) : {'spread_below_threshold': 381183094, 'liquidity_below_min': 6926173, 'unquotable': 741510, 'negative_expected_net': 221176, 'borrow_bound_too_small': 34170, 'cycle_budget_exhausted': 592}
- Enregistrements de la session : 45856 ; net attendu > 0 : 12 ; simulés (eth_call de la vraie tx) : 4 (ok 4, échec 0) ; étiquettes ghost N+1 : 2/2 positives
- Décisions : {'REJECTED': 45856} ; motifs de rejet : {'below_safety_margin': 8, 'negative_expected_net': 45844, 'p_lower_below_threshold': 12}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 73678567 | WETH→[aerodrome]→tBTC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.002892 WETH | 0.000001 WETH | 0.000000 WETH | 0.000000 WETH | 0.000000 WETH (0.0005 €) | — | 1.30 | 0.259 (n=105) | REJECTED | below_safety_margin(375708556811<578476298247), p_lower_below_threshold(0.26<0.75) |
| 73678568 | WETH→[aerodrome]→tBTC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.002892 WETH | 0.000001 WETH | 0.000000 WETH | 0.000000 WETH | 0.000000 WETH (0.0005 €) | — | 1.30 | 0.265 (n=106) | REJECTED | below_safety_margin(375376088078<578476298247), p_lower_below_threshold(0.27<0.75) |
| 73678567 | WETH→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.003004 WETH | 0.000001 WETH | 0.000000 WETH | 0.000000 WETH | 0.000000 WETH (0.0005 €) | — | 1.19 | 0.360 (n=177) | REJECTED | below_safety_margin(356987534576<600883306896), p_lower_below_threshold(0.36<0.75) |
| 73678568 | WETH→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.003004 WETH | 0.000001 WETH | 0.000000 WETH | 0.000000 WETH | 0.000000 WETH (0.0005 €) | — | 1.19 | 0.364 (n=178) | REJECTED | below_safety_margin(356642193795<600883306896), p_lower_below_threshold(0.36<0.75) |
| 73678567 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→tBTC→[pancakeswap_v3]→cbBTC | 0.000094 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | 0.000000 cbBTC | 1.07 | 0.259 (n=105) | REJECTED | p_lower_below_threshold(0.26<0.75) |
| 73678567 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000167 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 0.60 | 0.360 (n=177) | REJECTED | below_safety_margin(1<3), p_lower_below_threshold(0.36<0.75) |
| 73678567 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC | 0.000098 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | 0.000000 cbBTC | 1.03 | 0.360 (n=177) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 73678568 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→tBTC→[pancakeswap_v3]→cbBTC | 0.000094 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | 0.000000 cbBTC | 1.07 | 0.265 (n=106) | REJECTED | p_lower_below_threshold(0.27<0.75) |
| 73678568 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000167 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 0.60 | 0.364 (n=178) | REJECTED | below_safety_margin(1<3), p_lower_below_threshold(0.36<0.75) |
| 73678568 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC | 0.000098 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | 0.000000 cbBTC | 1.03 | 0.364 (n=178) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 73678567 | WETH→[aerodrome]→tBTC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.003990 WETH | 0.000001 WETH | 0.000000 WETH | 0.000000 WETH | 0.000000 WETH (0.0003 €) | — | 0.48 | 0.360 (n=177) | REJECTED | below_safety_margin(193215664706<797903871897), p_lower_below_threshold(0.36<0.75) |
| 73678568 | WETH→[aerodrome]→tBTC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.003990 WETH | 0.000001 WETH | 0.000000 WETH | 0.000000 WETH | 0.000000 WETH (0.0003 €) | — | 0.48 | 0.364 (n=178) | REJECTED | below_safety_margin(192757142352<797903871897), p_lower_below_threshold(0.36<0.75) |

## Fiabilité et décision
- Observations ghost : 9374 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
