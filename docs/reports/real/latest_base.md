# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-14T22:53:14+00:00 ; durée 63.73 min ; blocs 70472947 → 70492073 (6885 vus)

## Connexion
- Requêtes RPC : 54524 ; erreurs : 25 ; latence p50/p95 : 204.4/837.6 ms
- Rafraîchissements d'état : 6885 ; âge des données au dernier bloc : 4.0 s ; changements de frais LP observés (pools à frais dynamiques) : 3681
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 4497 ; cycles déclenchés par événement : 1686 ; avance médiane sur le rafraîchissement multicall : 203 ms
- Gaz : base fee 0.008344 gwei ; prix ETH (pool le plus profond) : 1,377.28 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 376 pools, 225 jetons, 10668 routes
- Par DEX : uniswap_v3 112, aerodrome 152, aerodrome_slipstream 77, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 129 (rejetés 2) → 534 jetons ; pools candidats 3502 (énumérés 228, par paires 0), mesurés 378, sous le plancher de 10000.0 $ : 2 → gardés 376 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1422.967018, 'cbBTC': 46434.091086, 'AERO': 0.328148}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,502,586 | 1,377.284378 | 70492085 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,378,261 | 0.030360 | 70492085 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,879,313 | 0.030400 | 70492085 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 8600 | 5,815,516 | 64.527644 | 70492085 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,125,886 | 0.000022 | 70492085 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,020,890 | 1,376.241219 | 70492085 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,794,755 | 0.030366 | 70492085 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,392,513 | 1,375.862549 | 70492085 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 223 | 2,387,038 | 0.998489 | 70492085 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,294,251 | 3.121169 | 70492085 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,111,444 | 39,806.088811 | 70492085 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 255 | 1,653,068 | 1,375.846040 | 70492085 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,616,146 | 0.000022 | 70492085 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,278,038 | 1,176,053.017419 | 70492085 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2515 | 1,227,638 | 0.030397 | 70492085 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,091,517 | 0.865616 | 70492085 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,082,018 | 64.619915 | 70492085 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,071,384 | 15.788293 | 70492085 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | USDC/VVV | 3000 | 1,068,283 | 0.046651 | 70492085 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,040,093 | 89.824481 | 70492085 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,013,692 | 1,377.080473 | 70492085 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 974,215 | 0.000000 | 70492085 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 508 | 923,238 | 0.000022 | 70492085 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 899,747 | 0.005860 | 70492085 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 823,430 | 457.856067 | 70492085 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 764,137 | 15,067.426715 | 70492085 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 752,277 | 4,292.224618 | 70492085 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | USDC/SAPIEN | 4525 | 710,958 | 26.500575 | 70492085 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 708,936 | 32,839,267.947733 | 70492085 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 672,926 | 0.000022 | 70492085 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | DRB/WETH | 10000 | 669,716 | 0.000000 | 70492085 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome | USDC/NOCK | 3000 | 654,457 | 81.378478 | 70492085 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 629,677 | 559,364.391339 | 70492085 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 629,369 | 0.103139 | 70492085 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 626,585 | 0.035737 | 70492085 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 606,055 | 22,354,249.823308 | 70492085 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 584,067 | 0.001596 | 70492085 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 573,006 | 0.009269 | 70492085 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 527,482 | 1,081.260152 | 70492085 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 484,757 | 0.288315 | 70492085 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 465,838 | 0.799504 | 70492085 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 460,015 | 4,321,840.492537 | 70492085 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 444,913 | 0.024707 | 70492085 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 403,554 | 1,376.214057 | 70492085 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 401,734 | 4,316.348938 | 70492085 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4061 | 391,314 | 558,138.560330 | 70492085 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | CRV/cbBTC | 3000 | 376,073 | 0.000003 | 70492085 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/USDC | 3000 | 355,509 | 1,377.186342 | 70492085 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 339,644 | 370.915101 | 70492085 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 321,627 | 0.000007 | 70492085 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 321,619 | 2.194354 | 70492085 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/USDT | 100 | 307,313 | 1.002229 | 70492085 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | cbBTC/EDGE | 7000 | 306,895 | 699,965.152356 | 70492085 | `0x594b83709464A83F37aC77E69DDD447a8A33c0EE` |
| aerodrome | AWE/USDC | 3000 | 305,562 | 0.038824 | 70492085 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 296,273 | 1.391627 | 70492085 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 282,594 | 0.030359 | 70492085 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | WETH/SPX | 10000 | 275,538 | 6,111.513143 | 70492085 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 269,518 | 2,900,517.944330 | 70492085 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 257,187 | 31.168388 | 70492085 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | WETH/VVV | 8436 | 253,641 | 64.521351 | 70492085 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 8570 ; routes examinées : 91424760 ; candidats optimisés : 70290 ; net attendu > 0 : 124 ; dernier cycle 1226.7 ms
- Rejets (moteur) : {'spread_below_threshold': 88626081, 'liquidity_below_min': 1438571, 'unquotable': 147082, 'negative_expected_net': 70166, 'borrow_bound_too_small': 9582, 'cycle_budget_exhausted': 1342}
- Enregistrements de la session : 5430 ; net attendu > 0 : 124 ; simulés (eth_call de la vraie tx) : 3 (ok 3, échec 0) ; étiquettes ghost N+1 : 3/3 positives
- Décisions : {'REJECTED': 5430} ; motifs de rejet : {'below_safety_margin': 20, 'negative_expected_net': 5306, 'p_lower_below_threshold': 122, 'reliability_not_demonstrated': 2, 'sim_below_estimate': 3}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 70486228 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.046449 WETH | 0.000050 WETH | 0.000000 WETH | 0.000003 WETH | 0.000047 WETH (0.0601 €) | 0.000019 WETH | 10.06 | 0.071 (n=225) | REJECTED | sim_below_estimate(22589517041545<50215030524401), p_lower_below_threshold(0.07<0.75) |
| 70486228 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 64.613797 USDC | 0.070187 USDC | 0.000000 USDC | 0.004894 USDC | 0.065293 USDC (0.0601 €) | — | 10.11 | 0.071 (n=225) | REJECTED | p_lower_below_threshold(0.07<0.75) |
| 70486228 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.048252 WETH | 0.000050 WETH | 0.000000 WETH | 0.000003 WETH | 0.000047 WETH (0.0600 €) | 0.000026 WETH | 9.67 | 0.071 (n=225) | REJECTED | sim_below_estimate(29127108958036<50164299872232), p_lower_below_threshold(0.07<0.75) |
| 70486228 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 67.371780 USDC | 0.070111 USDC | 0.000000 USDC | 0.004894 USDC | 0.065217 USDC (0.0600 €) | — | 9.68 | 0.071 (n=225) | REJECTED | p_lower_below_threshold(0.07<0.75) |
| 70486228 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.045749 WETH | 0.000046 WETH | 0.000000 WETH | 0.000003 WETH | 0.000042 WETH (0.0545 €) | 0.000026 WETH | 9.26 | 0.149 (n=74) | REJECTED | sim_below_estimate(29157180693976<45865465580534), p_lower_below_threshold(0.15<0.75) |
| 70486228 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 64.043956 USDC | 0.064109 USDC | 0.000000 USDC | 0.004894 USDC | 0.059215 USDC (0.0545 €) | — | 9.25 | 0.149 (n=74) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 70486228 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 45.897930 USDC | 0.035611 USDC | 0.000000 USDC | 0.004894 USDC | 0.030717 USDC (0.0283 €) | — | 6.69 | 0.333 (n=262) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 70486228 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.032770 WETH | 0.000025 WETH | 0.000000 WETH | 0.000003 WETH | 0.000022 WETH (0.0283 €) | — | 6.70 | 0.333 (n=262) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 70486228 | WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.019013 WETH | 0.000020 WETH | 0.000000 WETH | 0.000004 WETH | 0.000017 WETH (0.0215 €) | — | 8.78 | 0.141 (n=177) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 70486228 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC | 26.414929 USDC | 0.028455 USDC | 0.000000 USDC | 0.005125 USDC | 0.023330 USDC (0.0215 €) | — | 8.83 | 0.141 (n=177) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 70486228 | WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.021991 WETH | 0.000020 WETH | 0.000000 WETH | 0.000004 WETH | 0.000016 WETH (0.0204 €) | — | 7.21 | 0.359 (n=679) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 70486228 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC | 30.633348 USDC | 0.027532 USDC | 0.000000 USDC | 0.005380 USDC | 0.022152 USDC (0.0204 €) | — | 7.23 | 0.359 (n=679) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 70486228 | WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.018864 WETH | 0.000019 WETH | 0.000000 WETH | 0.000004 WETH | 0.000016 WETH (0.0202 €) | — | 8.31 | 0.141 (n=177) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 70486228 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC | 26.259086 USDC | 0.027041 USDC | 0.000000 USDC | 0.005125 USDC | 0.021916 USDC (0.0202 €) | — | 8.35 | 0.141 (n=177) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 70486228 | WETH→[uniswap_v3]→TIG→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.025032 WETH | 0.000019 WETH | 0.000000 WETH | 0.000004 WETH | 0.000015 WETH (0.0192 €) | — | 5.95 | 0.359 (n=679) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 70486228 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→TIG→[aerodrome_slipstream]→USDC | 34.823976 USDC | 0.025938 USDC | 0.000000 USDC | 0.005125 USDC | 0.020813 USDC (0.0191 €) | — | 5.98 | 0.359 (n=679) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 70486228 | WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.021991 WETH | 0.000019 WETH | 0.000000 WETH | 0.000004 WETH | 0.000015 WETH (0.0190 €) | — | 6.73 | 0.359 (n=679) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 70486228 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC | 30.455313 USDC | 0.026063 USDC | 0.000000 USDC | 0.005380 USDC | 0.020683 USDC (0.0190 €) | — | 6.79 | 0.359 (n=679) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 70486228 | WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.018069 WETH | 0.000018 WETH | 0.000000 WETH | 0.000004 WETH | 0.000014 WETH (0.0182 €) | — | 7.82 | 0.244 (n=1395) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 70486228 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC | 25.055408 USDC | 0.024878 USDC | 0.000000 USDC | 0.005125 USDC | 0.019753 USDC (0.0182 €) | — | 7.88 | 0.244 (n=1395) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 70486228 | WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.020709 WETH | 0.000017 WETH | 0.000000 WETH | 0.000004 WETH | 0.000013 WETH (0.0167 €) | — | 6.28 | 0.244 (n=1395) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 70486228 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC | 28.925642 USDC | 0.023544 USDC | 0.000000 USDC | 0.005380 USDC | 0.018164 USDC (0.0167 €) | — | 6.28 | 0.244 (n=1395) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 70486228 | WETH→[aerodrome]→LCAP→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.016043 WETH | 0.000013 WETH | 0.000000 WETH | 0.000003 WETH | 0.000010 WETH (0.0127 €) | — | 6.13 | 0.192 (n=356) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 70486228 | USDC→[uniswap_v3]→WETH→[aerodrome]→LCAP→[aerodrome]→USDC | 22.314534 USDC | 0.018414 USDC | 0.000000 USDC | 0.004662 USDC | 0.013752 USDC (0.0127 €) | — | 6.16 | 0.192 (n=356) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 70486228 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 10.095530 USDC | 0.017637 USDC | 0.000000 USDC | 0.004894 USDC | 0.012743 USDC (0.0117 €) | — | 12.62 | 0.071 (n=225) | REJECTED | p_lower_below_threshold(0.07<0.75) |

## Fiabilité et décision
- Observations ghost : 9277 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
