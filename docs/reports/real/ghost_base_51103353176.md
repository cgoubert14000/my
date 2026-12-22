# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-22T17:30:23+00:00 ; durée 70.26 min ; blocs 73830123 → 73851187 (3562 vus)

## Connexion
- Requêtes RPC : 36869 ; erreurs : 0 ; latence p50/p95 : 395.4/1,899.2 ms
- Rafraîchissements d'état : 3562 ; âge des données au dernier bloc : 9.19 s ; changements de frais LP observés (pools à frais dynamiques) : 1645
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 4160 ; cycles déclenchés par événement : 1509 ; avance médiane sur le rafraîchissement multicall : 624 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,459.91 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 374 pools, 219 jetons, 11480 routes
- Par DEX : uniswap_v3 114, aerodrome 146, aerodrome_slipstream 80, pancakeswap_v3 25, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3477 (énumérés 224, par paires 0), mesurés 376, sous le plancher de 10000.0 $ : 2 → gardés 374 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1469.113101, 'cbBTC': 45307.586215, 'AERO': 0.378091}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 67,306,418 | 1,459.910303 | 73851222 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,085,532 | 0.032421 | 73851222 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,917,341 | 50.314180 | 73851222 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,208,893 | 0.032409 | 73851222 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,634,634 | 0.000022 | 73851222 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,545,957 | 1,457.217155 | 73851222 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,582,701 | 0.032410 | 73851222 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,581,874 | 1,457.713462 | 73851222 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,370,582 | 2.673349 | 73851222 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,365,966 | 1.000003 | 73851222 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,159,092 | 42,771.391148 | 73851222 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 247 | 1,745,727 | 1,457.551453 | 73851222 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,664,517 | 0.000022 | 73851222 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,356,328 | 0.866584 | 73851222 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,293,143 | 1,290,703.081547 | 73851222 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,253,343 | 50.438861 | 73851222 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,233,045 | 0.034642 | 73851222 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,230,140 | 0.032423 | 73851222 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | USDC/SEND | 3000 | 1,062,784 | 86.029857 | 73851222 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,043,966 | 1,459.584420 | 73851222 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,013,271 | 18.369006 | 73851222 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 961,834 | 0.000000 | 73851222 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 925,528 | 0.005619 | 73851222 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 568 | 925,125 | 0.000022 | 73851222 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 863,340 | 473.208665 | 73851222 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 801,537 | 3,910.062006 | 73851222 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 771,036 | 14,611.783471 | 73851222 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | DRB/WETH | 10000 | 768,924 | 0.000000 | 73851222 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 763,614 | 31,461,530.776095 | 73851222 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 745,789 | 25.196511 | 73851222 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | XDP/USDC | 100 | 657,350 | 0.012064 | 73851222 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 657,216 | 0.000022 | 73851222 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 656,414 | 587,673.846269 | 73851222 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | QUID/USDC | 100 | 648,990 | 0.037840 | 73851222 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 618,334 | 23,849,750.697695 | 73851222 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 608,390 | 984.918657 | 73851222 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 593,886 | 98.824966 | 73851222 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 592,155 | 0.001664 | 73851222 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 579,457 | 0.088229 | 73851222 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 560,995 | 0.000003 | 73851222 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 541,097 | 0.359055 | 73851222 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 522,514 | 1.001737 | 73851222 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 494,283 | 0.797874 | 73851222 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 485,990 | 4,356,295.396639 | 73851222 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 441,382 | 0.024352 | 73851222 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 438,671 | 3,886.961650 | 73851222 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 407,356 | 1,457.030631 | 73851222 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4052 | 405,043 | 591,323.424434 | 73851222 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 382,188 | 347.006268 | 73851222 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 11 | 370,061 | 1.001811 | 73851222 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 363,696 | 1,460.765106 | 73851222 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 339,905 | 0.000008 | 73851222 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 315,947 | 0.041508 | 73851222 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | WETH/cbZEC | 10000 | 300,932 | 2.418387 | 73851222 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,959 | 1.362143 | 73851222 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 278,102 | 3,095,772.895502 | 73851222 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | EURC/USDC | 500 | 273,805 | 1.069838 | 73851222 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | WETH/SPX | 10000 | 269,654 | 6,057.802468 | 73851222 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 263,966 | 0.032420 | 73851222 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/TALNT | 3000 | 261,468 | 30.156165 | 73851222 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 5070 ; routes examinées : 58203600 ; candidats optimisés : 157606 ; net attendu > 0 : 81 ; dernier cycle 473.1 ms
- Rejets (moteur) : {'spread_below_threshold': 57023291, 'liquidity_below_min': 702022, 'negative_expected_net': 157525, 'unquotable': 54934, 'borrow_bound_too_small': 10049, 'cycle_budget_exhausted': 870}
- Enregistrements de la session : 137572 ; net attendu > 0 : 81 ; simulés (eth_call de la vraie tx) : 10 (ok 9, échec 1) ; étiquettes ghost N+1 : 1/10 positives
- Décisions : {'REJECTED': 137572} ; motifs de rejet : {'below_safety_margin': 28, 'negative_expected_net': 137491, 'p_lower_below_threshold': 79, 'reliability_not_demonstrated': 2, 'simulation_failed': 1, 'stale_data': 28}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 73848561 | WETH→[aerodrome]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.012063 WETH | 0.000024 WETH | 0.000000 WETH | 0.000003 WETH | 0.000022 WETH (0.0291 €) | — | 17.89 | 0.079 (n=236) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.08<0.75) |
| 73844140 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.011673 WETH | 0.000025 WETH | 0.000000 WETH | 0.000003 WETH | 0.000021 WETH (0.0289 €) | 0.000021 WETH | 18.29 | 0.196 (n=269) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 73844140 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.011604 WETH | 0.000025 WETH | 0.000000 WETH | 0.000003 WETH | 0.000021 WETH (0.0289 €) | 0.000021 WETH | 18.39 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73844140 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 17.025433 USDC | 0.036173 USDC | 0.000000 USDC | 0.004881 USDC | 0.031292 USDC (0.0288 €) | — | 18.38 | 0.196 (n=269) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 73844140 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 16.971656 USDC | 0.036158 USDC | 0.000000 USDC | 0.004881 USDC | 0.031277 USDC (0.0288 €) | — | 18.43 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73831579 | cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000582 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0263 €) | — | 10.82 | 0.196 (n=269) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 73844140 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.011028 WETH | 0.000022 WETH | 0.000000 WETH | 0.000003 WETH | 0.000019 WETH (0.0259 €) | 0.000019 WETH | 17.35 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73831579 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 30.337755 USDC | 0.032507 USDC | 0.000000 USDC | 0.004458 USDC | 0.028049 USDC (0.0258 €) | — | 9.25 | 0.196 (n=269) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 73844140 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 16.039299 USDC | 0.032475 USDC | 0.000000 USDC | 0.004435 USDC | 0.028040 USDC (0.0258 €) | — | 17.48 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73844140 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.010130 WETH | 0.000019 WETH | 0.000000 WETH | 0.000003 WETH | 0.000016 WETH (0.0213 €) | — | 15.53 | 0.196 (n=269) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 73844140 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 14.803899 USDC | 0.027507 USDC | 0.000000 USDC | 0.004435 USDC | 0.023072 USDC (0.0212 €) | — | 15.59 | 0.196 (n=269) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 73844140 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[sushiswap_v3]→WETH | 0.009716 WETH | 0.000018 WETH | 0.000000 WETH | 0.000003 WETH | 0.000015 WETH (0.0199 €) | — | 15.12 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73844140 | USDC→[sushiswap_v3]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 14.151823 USDC | 0.025985 USDC | 0.000000 USDC | 0.004435 USDC | 0.021550 USDC (0.0198 €) | — | 15.23 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73844140 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.009716 WETH | 0.000017 WETH | 0.000000 WETH | 0.000003 WETH | 0.000014 WETH (0.0191 €) | — | 14.51 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73844140 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 14.207502 USDC | 0.025114 USDC | 0.000000 USDC | 0.004435 USDC | 0.020679 USDC (0.0190 €) | — | 14.55 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73844140 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.007614 WETH | 0.000015 WETH | 0.000000 WETH | 0.000003 WETH | 0.000012 WETH (0.0165 €) | — | 16.02 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73844140 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 11.160177 USDC | 0.022338 USDC | 0.000000 USDC | 0.004435 USDC | 0.017903 USDC (0.0165 €) | — | 16.04 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73847978 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.008421 WETH | 0.000013 WETH | 0.000000 WETH | 0.000003 WETH | 0.000011 WETH (0.0143 €) | 0.000011 WETH | 12.57 | 0.079 (n=235) | REJECTED | stale_data(5073ms>4000.0), p_lower_below_threshold(0.08<0.75) |
| 73847978 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 12.273032 USDC | 0.019735 USDC | 0.000000 USDC | 0.004234 USDC | 0.015501 USDC (0.0143 €) | — | 12.63 | 0.079 (n=235) | REJECTED | stale_data(5075ms>4000.0), p_lower_below_threshold(0.08<0.75) |
| 73847978 | WETH→[sushiswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.008412 WETH | 0.000013 WETH | 0.000000 WETH | 0.000003 WETH | 0.000010 WETH (0.0140 €) | 0.000010 WETH | 12.28 | 0.147 (n=182) | REJECTED | stale_data(5079ms>4000.0), p_lower_below_threshold(0.15<0.75) |
| 73847978 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[sushiswap_v3]→USDC | 12.224138 USDC | 0.019553 USDC | 0.000000 USDC | 0.004436 USDC | 0.015117 USDC (0.0139 €) | — | 12.37 | 0.147 (n=182) | REJECTED | stale_data(5082ms>4000.0), p_lower_below_threshold(0.15<0.75) |
| 73847978 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.008336 WETH | 0.000013 WETH | 0.000000 WETH | 0.000003 WETH | 0.000010 WETH (0.0134 €) | 0.000010 WETH | 11.90 | 0.195 (n=270) | REJECTED | stale_data(5086ms>4000.0), p_lower_below_threshold(0.19<0.75) |
| 73847978 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 12.196736 USDC | 0.018954 USDC | 0.000000 USDC | 0.004436 USDC | 0.014518 USDC (0.0134 €) | — | 11.90 | 0.195 (n=270) | REJECTED | stale_data(5089ms>4000.0), p_lower_below_threshold(0.19<0.75) |
| 73847978 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.008349 WETH | 0.000013 WETH | 0.000000 WETH | 0.000003 WETH | 0.000010 WETH (0.0132 €) | — | 11.68 | 0.195 (n=270) | REJECTED | stale_data(5092ms>4000.0), p_lower_below_threshold(0.19<0.75) |
| 73847978 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 12.194822 USDC | 0.018711 USDC | 0.000000 USDC | 0.004436 USDC | 0.014275 USDC (0.0131 €) | — | 11.71 | 0.195 (n=270) | REJECTED | stale_data(5096ms>4000.0), p_lower_below_threshold(0.19<0.75) |

## Fiabilité et décision
- Observations ghost : 9391 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
