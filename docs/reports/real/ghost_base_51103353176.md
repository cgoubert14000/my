# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-22T18:10:27+00:00 ; durée 110.33 min ; blocs 73830123 → 73863194 (5400 vus)

## Connexion
- Requêtes RPC : 57216 ; erreurs : 5 ; latence p50/p95 : 376.2/1,357.1 ms
- Rafraîchissements d'état : 5400 ; âge des données au dernier bloc : 10.65 s ; changements de frais LP observés (pools à frais dynamiques) : 2622
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 6084 ; cycles déclenchés par événement : 2177 ; avance médiane sur le rafraîchissement multicall : 498 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,461.16 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 374 pools, 219 jetons, 11480 routes
- Par DEX : uniswap_v3 114, aerodrome 146, aerodrome_slipstream 80, pancakeswap_v3 25, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3477 (énumérés 224, par paires 0), mesurés 376, sous le plancher de 10000.0 $ : 2 → gardés 374 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1469.113101, 'cbBTC': 45307.586215, 'AERO': 0.378091}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 67,324,220 | 1,461.161153 | 73863223 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,089,028 | 0.032462 | 73863223 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,879,453 | 51.030773 | 73863223 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,209,318 | 0.032409 | 73863223 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,635,389 | 0.000022 | 73863223 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,549,313 | 1,460.333250 | 73863223 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,583,893 | 1,459.816099 | 73863223 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,582,863 | 0.032467 | 73863223 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,370,341 | 2.673894 | 73863223 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,365,023 | 1.000003 | 73863223 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,161,265 | 42,758.608392 | 73863223 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 208 | 1,747,102 | 1,460.006494 | 73863223 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,664,013 | 0.000022 | 73863223 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,356,328 | 0.866584 | 73863223 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,294,189 | 1,290,827.984935 | 73863223 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,251,811 | 50.958584 | 73863223 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,230,117 | 0.032423 | 73863223 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,225,532 | 0.035160 | 73863223 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,062,784 | 86.029857 | 73863223 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,044,414 | 1,461.066639 | 73863223 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,011,247 | 18.472664 | 73863223 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 962,653 | 0.000000 | 73863223 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 926,321 | 0.005619 | 73863223 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 496 | 924,798 | 0.000022 | 73863223 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 862,903 | 475.874615 | 73863223 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 801,654 | 3,910.069221 | 73863223 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 769,721 | 0.000000 | 73863223 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 769,324 | 14,639.518383 | 73863223 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 761,209 | 31,403,183.773582 | 73863223 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4670 | 744,118 | 25.275210 | 73863223 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | XDP/USDC | 100 | 662,274 | 0.012245 | 73863223 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 656,978 | 0.000022 | 73863223 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 656,714 | 588,378.362221 | 73863223 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | QUID/USDC | 100 | 649,023 | 0.037843 | 73863223 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 618,864 | 23,849,750.697695 | 73863223 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 610,669 | 979.710268 | 73863223 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 592,641 | 99.240447 | 73863223 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 592,244 | 0.001666 | 73863223 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 575,905 | 0.087292 | 73863223 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 555,128 | 0.000003 | 73863223 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 541,586 | 0.359697 | 73863223 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 522,576 | 1.001572 | 73863223 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 494,706 | 0.797874 | 73863223 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 486,406 | 4,356,295.396639 | 73863223 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 441,851 | 0.024389 | 73863223 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 438,815 | 3,886.960808 | 73863223 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 407,673 | 1,460.489888 | 73863223 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4055 | 405,137 | 592,437.379726 | 73863223 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 8 | 384,292 | 1.001574 | 73863223 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| uniswap_v3 | WETH/UNI | 10000 | 382,501 | 347.011075 | 73863223 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | WETH/USDC | 3000 | 363,852 | 1,464.069429 | 73863223 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 339,801 | 0.000008 | 73863223 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 315,947 | 0.041508 | 73863223 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,959 | 1.362143 | 73863223 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/cbZEC | 10000 | 296,814 | 2.462580 | 73863223 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/DEGEN | 3000 | 278,550 | 3,091,330.670755 | 73863223 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | EURC/USDC | 500 | 273,800 | 1.069808 | 73863223 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | WETH/SPX | 10000 | 269,885 | 6,057.802468 | 73863223 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/USDC | 100 | 265,762 | 1,459.908566 | 73863223 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 263,920 | 0.032463 | 73863223 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 7576 ; routes examinées : 86972480 ; candidats optimisés : 387468 ; net attendu > 0 : 129 ; dernier cycle 236.0 ms
- Rejets (moteur) : {'spread_below_threshold': 84944923, 'liquidity_below_min': 1250912, 'negative_expected_net': 387339, 'unquotable': 110066, 'borrow_bound_too_small': 22515, 'cycle_budget_exhausted': 1768}
- Enregistrements de la session : 367434 ; net attendu > 0 : 129 ; simulés (eth_call de la vraie tx) : 19 (ok 10, échec 9) ; étiquettes ghost N+1 : 4/18 positives
- Décisions : {'REJECTED': 367434} ; motifs de rejet : {'below_safety_margin': 49, 'negative_expected_net': 367305, 'p_lower_below_threshold': 127, 'reliability_not_demonstrated': 2, 'simulation_failed': 9, 'stale_data': 28}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 73853498 | USDC→[uniswap_v3]→ICNT→[pancakeswap_v3]→USDC | 188.512758 USDC | 0.338719 USDC | 0.000000 USDC | 0.004189 USDC | 0.334530 USDC (0.3078 €) | 0.334530 USDC | 17.75 | 0.011 (n=126) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 73853498 | USDC→[uniswap_v3]→ICNT→[pancakeswap_v3]→USDC | 188.512758 USDC | 0.338719 USDC | 0.000000 USDC | 0.004189 USDC | 0.334530 USDC (0.3078 €) | — | 17.75 | 0.011 (n=126) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.01<0.75) |
| 73848561 | WETH→[aerodrome]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.012063 WETH | 0.000024 WETH | 0.000000 WETH | 0.000003 WETH | 0.000022 WETH (0.0291 €) | — | 17.89 | 0.079 (n=236) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.08<0.75) |
| 73844140 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.011673 WETH | 0.000025 WETH | 0.000000 WETH | 0.000003 WETH | 0.000021 WETH (0.0289 €) | 0.000021 WETH | 18.29 | 0.196 (n=269) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 73844140 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.011604 WETH | 0.000025 WETH | 0.000000 WETH | 0.000003 WETH | 0.000021 WETH (0.0289 €) | 0.000021 WETH | 18.39 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73844140 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 17.025433 USDC | 0.036173 USDC | 0.000000 USDC | 0.004881 USDC | 0.031292 USDC (0.0288 €) | — | 18.38 | 0.196 (n=269) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 73844140 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 16.971656 USDC | 0.036158 USDC | 0.000000 USDC | 0.004881 USDC | 0.031277 USDC (0.0288 €) | — | 18.43 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73831579 | cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000582 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0263 €) | — | 10.82 | 0.196 (n=269) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 73844140 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.011028 WETH | 0.000022 WETH | 0.000000 WETH | 0.000003 WETH | 0.000019 WETH (0.0259 €) | 0.000019 WETH | 17.35 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73831579 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 30.337755 USDC | 0.032507 USDC | 0.000000 USDC | 0.004458 USDC | 0.028049 USDC (0.0258 €) | — | 9.25 | 0.196 (n=269) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 73844140 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 16.039299 USDC | 0.032475 USDC | 0.000000 USDC | 0.004435 USDC | 0.028040 USDC (0.0258 €) | — | 17.48 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73851839 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 16.412333 USDC | 0.030357 USDC | 0.000000 USDC | 0.004424 USDC | 0.025933 USDC (0.0239 €) | — | 15.80 | 0.146 (n=183) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73851839 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.011310 WETH | 0.000021 WETH | 0.000000 WETH | 0.000003 WETH | 0.000018 WETH (0.0238 €) | — | 15.70 | 0.146 (n=183) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.15<0.75) |
| 73851839 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 16.256288 USDC | 0.029868 USDC | 0.000000 USDC | 0.004424 USDC | 0.025444 USDC (0.0234 €) | — | 15.65 | 0.194 (n=271) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 73851839 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.011218 WETH | 0.000020 WETH | 0.000000 WETH | 0.000003 WETH | 0.000017 WETH (0.0234 €) | — | 15.53 | 0.194 (n=271) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |
| 73844140 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.010130 WETH | 0.000019 WETH | 0.000000 WETH | 0.000003 WETH | 0.000016 WETH (0.0213 €) | — | 15.53 | 0.196 (n=269) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 73844140 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 14.803899 USDC | 0.027507 USDC | 0.000000 USDC | 0.004435 USDC | 0.023072 USDC (0.0212 €) | — | 15.59 | 0.196 (n=269) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 73851839 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 15.379631 USDC | 0.026593 USDC | 0.000000 USDC | 0.004424 USDC | 0.022169 USDC (0.0204 €) | — | 14.41 | 0.146 (n=183) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73851839 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.010579 WETH | 0.000018 WETH | 0.000000 WETH | 0.000003 WETH | 0.000015 WETH (0.0204 €) | — | 14.35 | 0.146 (n=183) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.15<0.75) |
| 73844140 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[sushiswap_v3]→WETH | 0.009716 WETH | 0.000018 WETH | 0.000000 WETH | 0.000003 WETH | 0.000015 WETH (0.0199 €) | — | 15.12 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73844140 | USDC→[sushiswap_v3]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 14.151823 USDC | 0.025985 USDC | 0.000000 USDC | 0.004435 USDC | 0.021550 USDC (0.0198 €) | — | 15.23 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73844140 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.009716 WETH | 0.000017 WETH | 0.000000 WETH | 0.000003 WETH | 0.000014 WETH (0.0191 €) | — | 14.51 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73844140 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 14.207502 USDC | 0.025114 USDC | 0.000000 USDC | 0.004435 USDC | 0.020679 USDC (0.0190 €) | — | 14.55 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73844140 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.007614 WETH | 0.000015 WETH | 0.000000 WETH | 0.000003 WETH | 0.000012 WETH (0.0165 €) | — | 16.02 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73844140 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 11.160177 USDC | 0.022338 USDC | 0.000000 USDC | 0.004435 USDC | 0.017903 USDC (0.0165 €) | — | 16.04 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |

## Fiabilité et décision
- Observations ghost : 9399 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
