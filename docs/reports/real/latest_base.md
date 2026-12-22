# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-22T17:06:02+00:00 ; durée 45.9 min ; blocs 73830123 → 73843891 (2603 vus)

## Connexion
- Requêtes RPC : 26194 ; erreurs : 0 ; latence p50/p95 : 316.4/1,443.9 ms
- Rafraîchissements d'état : 2603 ; âge des données au dernier bloc : 9.02 s ; changements de frais LP observés (pools à frais dynamiques) : 1009
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 3034 ; cycles déclenchés par événement : 1128 ; avance médiane sur le rafraîchissement multicall : 467 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,469.32 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 374 pools, 219 jetons, 11480 routes
- Par DEX : uniswap_v3 114, aerodrome 146, aerodrome_slipstream 80, pancakeswap_v3 25, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3477 (énumérés 224, par paires 0), mesurés 376, sous le plancher de 10000.0 $ : 2 → gardés 374 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1469.113101, 'cbBTC': 45307.586215, 'AERO': 0.378091}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 67,635,692 | 1,469.320805 | 73843918 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,229,249 | 0.032415 | 73843918 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,959,937 | 50.342990 | 73843918 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,260,337 | 0.032381 | 73843918 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,655,695 | 0.000022 | 73843918 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,575,476 | 1,465.966445 | 73843918 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,601,154 | 1,465.921514 | 73843918 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,599,621 | 0.032416 | 73843918 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,381,670 | 1.000003 | 73843918 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,376,541 | 2.660382 | 73843918 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,173,062 | 42,769.298772 | 73843918 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 193 | 1,756,003 | 1,465.928701 | 73843918 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,672,780 | 0.000022 | 73843918 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,356,328 | 0.866584 | 73843918 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,301,479 | 1,290,703.081547 | 73843918 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,261,300 | 50.438861 | 73843918 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,249,899 | 0.032377 | 73843918 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,238,412 | 0.034302 | 73843918 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,062,784 | 86.029857 | 73843918 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,047,319 | 1,469.363099 | 73843918 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,014,859 | 18.288430 | 73843918 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 969,196 | 0.000000 | 73843918 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 931,596 | 0.005620 | 73843918 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 930,602 | 0.000022 | 73843918 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 866,174 | 479.289356 | 73843918 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 805,909 | 3,903.352258 | 73843918 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 771,898 | 14,784.226527 | 73843918 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | DRB/WETH | 10000 | 771,839 | 0.000000 | 73843918 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 767,276 | 31,605,372.235059 | 73843918 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 742,975 | 25.328341 | 73843918 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 661,231 | 0.000022 | 73843918 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 660,670 | 587,609.821717 | 73843918 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 656,722 | 0.012045 | 73843918 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 648,209 | 0.037762 | 73843918 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 622,320 | 23,849,750.697695 | 73843918 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 612,038 | 984.918657 | 73843918 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 596,388 | 0.001666 | 73843918 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 593,933 | 98.809180 | 73843918 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 579,708 | 0.088307 | 73843918 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 565,921 | 0.000003 | 73843918 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 541,097 | 0.359055 | 73843918 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 522,542 | 1.001595 | 73843918 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 497,469 | 0.797874 | 73843918 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 489,140 | 4,355,983.644813 | 73843918 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 442,751 | 0.024460 | 73843918 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 441,192 | 3,876.038105 | 73843918 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 409,709 | 1,465.955933 | 73843918 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 407,675 | 590,709.638782 | 73843918 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 384,749 | 346.813185 | 73843918 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 8 | 370,109 | 1.001691 | 73843918 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 364,866 | 1,470.069921 | 73843918 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 341,922 | 0.000008 | 73843918 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 315,914 | 0.041499 | 73843918 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | WETH/cbZEC | 10000 | 300,873 | 2.418387 | 73843918 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,959 | 1.362143 | 73843918 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 279,590 | 3,102,132.477737 | 73843918 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | EURC/USDC | 500 | 273,805 | 1.069832 | 73843918 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | WETH/SPX | 10000 | 272,096 | 6,026.494664 | 73843918 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 265,707 | 0.032413 | 73843918 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/TALNT | 3000 | 261,468 | 30.156165 | 73843918 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 3730 ; routes examinées : 42820400 ; candidats optimisés : 53735 ; net attendu > 0 : 22 ; dernier cycle 83.6 ms
- Rejets (moteur) : {'spread_below_threshold': 42062166, 'liquidity_below_min': 418596, 'negative_expected_net': 53713, 'unquotable': 25454, 'borrow_bound_too_small': 4887, 'cycle_budget_exhausted': 734}
- Enregistrements de la session : 33701 ; net attendu > 0 : 22 ; simulés (eth_call de la vraie tx) : 3 (ok 3, échec 0) ; étiquettes ghost N+1 : 0/3 positives
- Décisions : {'REJECTED': 33701} ; motifs de rejet : {'below_safety_margin': 4, 'negative_expected_net': 33679, 'p_lower_below_threshold': 22}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 73831579 | cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000582 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0263 €) | — | 10.82 | 0.196 (n=269) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 73831579 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 30.337755 USDC | 0.032507 USDC | 0.000000 USDC | 0.004458 USDC | 0.028049 USDC (0.0258 €) | — | 9.25 | 0.196 (n=269) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 73831579 | cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.000446 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0121 €) | — | 6.50 | 0.358 (n=684) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 73831579 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 23.006440 USDC | 0.017142 USDC | 0.000000 USDC | 0.004458 USDC | 0.012684 USDC (0.0117 €) | — | 5.51 | 0.358 (n=684) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 73831579 | cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→cbBTC | 0.000409 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0100 €) | — | 5.87 | 0.358 (n=684) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 73831579 | USDC→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 18.533810 USDC | 0.014968 USDC | 0.000000 USDC | 0.004458 USDC | 0.010510 USDC (0.0097 €) | — | 5.67 | 0.358 (n=684) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 73831579 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.006769 WETH | 0.000008 WETH | 0.000000 WETH | 0.000003 WETH | 0.000005 WETH (0.0073 €) | 0.000005 WETH | 7.97 | 0.358 (n=684) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 73831579 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 9.835675 USDC | 0.012376 USDC | 0.000000 USDC | 0.004458 USDC | 0.007918 USDC (0.0073 €) | — | 8.05 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73831579 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.006722 WETH | 0.000008 WETH | 0.000000 WETH | 0.000003 WETH | 0.000005 WETH (0.0072 €) | 0.000005 WETH | 7.96 | 0.244 (n=1405) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 73831579 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 9.856120 USDC | 0.012304 USDC | 0.000000 USDC | 0.004458 USDC | 0.007846 USDC (0.0072 €) | — | 7.96 | 0.244 (n=1405) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 73831579 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.006509 WETH | 0.000008 WETH | 0.000000 WETH | 0.000003 WETH | 0.000005 WETH (0.0065 €) | 0.000005 WETH | 7.42 | 0.358 (n=684) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 73831579 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 9.517300 USDC | 0.011545 USDC | 0.000000 USDC | 0.004458 USDC | 0.007087 USDC (0.0065 €) | — | 7.45 | 0.358 (n=684) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 73831579 | cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000293 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0063 €) | — | 5.12 | 0.244 (n=1405) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 73831579 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 14.126543 USDC | 0.011221 USDC | 0.000000 USDC | 0.004458 USDC | 0.006763 USDC (0.0062 €) | — | 4.79 | 0.244 (n=1405) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 73831579 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.004655 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0014 €) | — | 2.16 | 0.374 (n=696) | REJECTED | p_lower_below_threshold(0.37<0.75) |
| 73831579 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 6.809129 USDC | 0.005936 USDC | 0.000000 USDC | 0.004458 USDC | 0.001478 USDC (0.0014 €) | — | 2.17 | 0.374 (n=696) | REJECTED | p_lower_below_threshold(0.37<0.75) |
| 73831579 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 5.540545 USDC | 0.005623 USDC | 0.000000 USDC | 0.004458 USDC | 0.001165 USDC (0.0011 €) | — | 2.10 | 0.374 (n=696) | REJECTED | p_lower_below_threshold(0.37<0.75) |
| 73831579 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.003832 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0011 €) | — | 2.07 | 0.374 (n=696) | REJECTED | p_lower_below_threshold(0.37<0.75) |
| 73831579 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.004450 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0008 €) | — | 1.30 | 0.296 (n=1786) | REJECTED | below_safety_margin(579420352214<889913172902), p_lower_below_threshold(0.30<0.75) |
| 73831579 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 6.381793 USDC | 0.005309 USDC | 0.000000 USDC | 0.004458 USDC | 0.000851 USDC (0.0008 €) | — | 1.33 | 0.296 (n=1786) | REJECTED | below_safety_margin(851<1276), p_lower_below_threshold(0.30<0.75) |
| 73831579 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[sushiswap_v3]→WETH | 0.004240 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0005 €) | — | 0.95 | 0.374 (n=696) | REJECTED | below_safety_margin(404701231595<847924110452), p_lower_below_threshold(0.37<0.75) |
| 73831579 | USDC→[sushiswap_v3]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 6.145825 USDC | 0.005052 USDC | 0.000000 USDC | 0.004458 USDC | 0.000594 USDC (0.0005 €) | — | 0.97 | 0.374 (n=696) | REJECTED | below_safety_margin(594<1229), p_lower_below_threshold(0.37<0.75) |

## Fiabilité et décision
- Observations ghost : 9384 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
