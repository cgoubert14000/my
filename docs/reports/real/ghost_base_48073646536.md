# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-08T14:32:53+00:00 ; durée 36.44 min ; blocs 67739033 → 67749962 (3535 vus)

## Connexion
- Requêtes RPC : 30913 ; erreurs : 13 ; latence p50/p95 : 383.9/1,089.3 ms
- Rafraîchissements d'état : 3535 ; âge des données au dernier bloc : 5.14 s ; changements de frais LP observés (pools à frais dynamiques) : 1798
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 8232 ; cycles déclenchés par événement : 2055 ; avance médiane sur le rafraîchissement multicall : 227 ms
- Gaz : base fee 0.006405 gwei ; prix ETH (pool le plus profond) : 1,446.50 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 229 jetons, 11730 routes
- Par DEX : uniswap_v3 113, aerodrome 155, aerodrome_slipstream 80, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3519 (énumérés 234, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1446.950278, 'cbBTC': 47707.199391, 'AERO': 0.309565}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,686,430 | 1,446.497651 | 67749962 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,395,703 | 0.030429 | 67749962 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,689,028 | 0.030410 | 67749962 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,115,907 | 64.361126 | 67749962 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,328,110 | 0.000021 | 67749962 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,104,441 | 1,443.196954 | 67749962 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,956,345 | 0.030441 | 67749962 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,499,264 | 1.000001 | 67749962 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,480,958 | 1,443.369593 | 67749962 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,296,659 | 3.263829 | 67749962 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,182,696 | 41,087.571083 | 67749962 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 224 | 1,829,082 | 1,443.202180 | 67749962 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,570,802 | 0.000021 | 67749962 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,360,129 | 0.854680 | 67749962 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,348,872 | 1,164,564.182182 | 67749962 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,334,868 | 0.030396 | 67749962 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,149,944 | 13.198795 | 67749962 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,089,398 | 0.000000 | 67749962 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,078,802 | 64.309935 | 67749962 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v2 | WETH/USDC | 3000 | 1,037,868 | 1,446.624900 | 67749962 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | USDC/VVV | 3000 | 1,035,935 | 0.044481 | 67749962 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,033,571 | 90.961764 | 67749962 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,031,415 | 0.000021 | 67749962 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 919,933 | 0.005696 | 67749962 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 883,048 | 411.485860 | 67749962 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 835,395 | 13,518.717562 | 67749962 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 753,862 | 31,956,604.701609 | 67749962 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | WETH/AERO | 3000 | 749,741 | 4,713.672569 | 67749962 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | XDP/USDC | 100 | 706,399 | 0.013635 | 67749962 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 706,278 | 0.000021 | 67749962 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 688,463 | 498,810.599050 | 67749962 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 686,867 | 0.000000 | 67749962 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 654,937 | 22,087,671.399340 | 67749962 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 636,413 | 86.058563 | 67749962 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 627,827 | 0.102974 | 67749962 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 624,095 | 0.001659 | 67749962 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 621,782 | 0.035311 | 67749962 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4725 | 594,575 | 32.438537 | 67749962 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 517,339 | 1,091.930460 | 67749962 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 488,738 | 0.801173 | 67749962 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 473,636 | 0.276408 | 67749962 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 466,849 | 4,618,109.262368 | 67749962 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 457,764 | 1,447.160826 | 67749962 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 446,811 | 0.024838 | 67749962 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4076 | 435,547 | 502,416.795084 | 67749962 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 430,459 | 1,443.343697 | 67749962 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 408,379 | 4,680.260609 | 67749962 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 362,147 | 367.151140 | 67749962 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 348,044 | 1.930398 | 67749962 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/USDT | 100 | 334,161 | 1.002296 | 67749962 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,686 | 1.349301 | 67749962 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 319,638 | 0.000006 | 67749962 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 315,652 | 0.041430 | 67749962 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 303,170 | 5,568.384766 | 67749962 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 290,171 | 2,758,419.466935 | 67749962 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2751 | 276,466 | 64.329251 | 67749962 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,605 | 31.310120 | 67749962 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,930 | 0.002847 | 67749962 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67749962 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 234,971 | 0.030427 | 67749962 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 5589 ; routes examinées : 65558970 ; candidats optimisés : 126632 ; net attendu > 0 : 12 ; dernier cycle 240.5 ms
- Rejets (moteur) : {'spread_below_threshold': 64135710, 'liquidity_below_min': 903059, 'negative_expected_net': 126620, 'borrow_bound_too_small': 7653, 'cycle_budget_exhausted': 390}
- Enregistrements de la session : 76665 ; net attendu > 0 : 12 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 76665} ; motifs de rejet : {'below_safety_margin': 12, 'negative_expected_net': 76653, 'p_lower_below_threshold': 12}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67747349 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→AERO→[aerodrome_slipstream]→USDC | 20.319604 USDC | 0.006210 USDC | 0.000000 USDC | 0.004379 USDC | 0.001831 USDC (0.0017 €) | — | 0.90 | 0.293 (n=1765) | REJECTED | below_safety_margin(1831<4063), p_lower_below_threshold(0.29<0.75) |
| 67747349 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→AERO→[aerodrome_slipstream]→USDC | 20.319604 USDC | 0.006210 USDC | 0.000000 USDC | 0.004379 USDC | 0.001831 USDC (0.0017 €) | — | 0.90 | 0.293 (n=1765) | REJECTED | below_safety_margin(1831<4063), p_lower_below_threshold(0.29<0.75) |
| 67749518 | cbBTC→[aerodrome_slipstream]→AERO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000486 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0013 €) | — | 0.62 | 0.293 (n=1765) | REJECTED | below_safety_margin(3<9), p_lower_below_threshold(0.29<0.75) |
| 67749519 | cbBTC→[aerodrome_slipstream]→AERO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000486 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0013 €) | — | 0.62 | 0.293 (n=1765) | REJECTED | below_safety_margin(3<9), p_lower_below_threshold(0.29<0.75) |
| 67747349 | cbBTC→[aerodrome_slipstream]→AERO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000486 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0013 €) | — | 0.62 | 0.293 (n=1765) | REJECTED | below_safety_margin(3<9), p_lower_below_threshold(0.29<0.75) |
| 67747349 | cbBTC→[aerodrome_slipstream]→AERO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000486 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0013 €) | — | 0.62 | 0.293 (n=1765) | REJECTED | below_safety_margin(3<9), p_lower_below_threshold(0.29<0.75) |
| 67749518 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→AERO→[aerodrome_slipstream]→USDC | 15.971651 USDC | 0.006164 USDC | 0.000000 USDC | 0.005104 USDC | 0.001060 USDC (0.0010 €) | — | 0.66 | 0.293 (n=1765) | REJECTED | below_safety_margin(1060<3194), p_lower_below_threshold(0.29<0.75) |
| 67749519 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→AERO→[aerodrome_slipstream]→USDC | 15.971651 USDC | 0.006164 USDC | 0.000000 USDC | 0.005105 USDC | 0.001059 USDC (0.0010 €) | — | 0.66 | 0.293 (n=1765) | REJECTED | below_safety_margin(1059<3194), p_lower_below_threshold(0.29<0.75) |
| 67749516 | WETH→[aerodrome_slipstream]→VIRTUAL→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.009581 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0007 €) | — | 0.55 | 0.366 (n=172) | REJECTED | below_safety_margin(524618073678<1916137762955), p_lower_below_threshold(0.37<0.75) |
| 67749516 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→VIRTUAL→[aerodrome]→USDC | 13.679739 USDC | 0.005604 USDC | 0.000000 USDC | 0.004857 USDC | 0.000747 USDC (0.0007 €) | — | 0.55 | 0.366 (n=172) | REJECTED | below_safety_margin(747<2735), p_lower_below_threshold(0.37<0.75) |
| 67749517 | WETH→[aerodrome_slipstream]→VIRTUAL→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.009581 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0007 €) | — | 0.54 | 0.366 (n=172) | REJECTED | below_safety_margin(516159789651<1916137762955), p_lower_below_threshold(0.37<0.75) |
| 67749517 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→VIRTUAL→[aerodrome]→USDC | 13.679739 USDC | 0.005604 USDC | 0.000000 USDC | 0.004869 USDC | 0.000735 USDC (0.0007 €) | — | 0.54 | 0.366 (n=172) | REJECTED | below_safety_margin(735<2735), p_lower_below_threshold(0.37<0.75) |

## Fiabilité et décision
- Observations ghost : 9194 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
