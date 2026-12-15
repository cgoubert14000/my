# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-15T00:06:03+00:00 ; durée 136.56 min ; blocs 70472947 → 70513927 (14465 vus)

## Connexion
- Requêtes RPC : 114365 ; erreurs : 63 ; latence p50/p95 : 277.4/829.3 ms
- Rafraîchissements d'état : 14465 ; âge des données au dernier bloc : 2.83 s ; changements de frais LP observés (pools à frais dynamiques) : 6804
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 10011 ; cycles déclenchés par événement : 3799 ; avance médiane sur le rafraîchissement multicall : 225 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,383.91 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 376 pools, 225 jetons, 10668 routes
- Par DEX : uniswap_v3 112, aerodrome 152, aerodrome_slipstream 77, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 129 (rejetés 2) → 534 jetons ; pools candidats 3502 (énumérés 228, par paires 0), mesurés 378, sous le plancher de 10000.0 $ : 2 → gardés 376 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1422.967018, 'cbBTC': 46434.091086, 'AERO': 0.328148}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,462,505 | 1,383.912506 | 70513927 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,751,978 | 0.030255 | 70513927 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,905,191 | 0.030331 | 70513927 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 8600 | 5,856,333 | 64.245215 | 70513927 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,156,107 | 0.000022 | 70513927 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,925,470 | 1,383.288596 | 70513927 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,811,068 | 0.030256 | 70513927 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,408,856 | 1,383.295666 | 70513927 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 229 | 2,406,481 | 0.999144 | 70513927 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,303,507 | 3.096136 | 70513927 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,121,248 | 39,819.487415 | 70513927 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 115 | 1,661,302 | 1,383.462902 | 70513927 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,624,578 | 0.000022 | 70513927 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,284,189 | 1,176,053.017419 | 70513927 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2530 | 1,235,562 | 0.030312 | 70513927 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,091,517 | 0.865616 | 70513927 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,091,401 | 64.344490 | 70513927 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,076,735 | 0.046577 | 70513927 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,072,309 | 15.752677 | 70513927 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,040,093 | 89.824481 | 70513927 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,016,139 | 1,384.124033 | 70513927 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 974,410 | 0.000000 | 70513927 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 412 | 930,208 | 0.000022 | 70513927 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 910,488 | 0.005909 | 70513927 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 827,995 | 456.437349 | 70513927 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 771,364 | 15,073.150999 | 70513927 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 757,678 | 4,284.318807 | 70513927 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | USDC/SAPIEN | 4720 | 716,397 | 26.228019 | 70513927 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 712,138 | 32,867,139.430670 | 70513927 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 681,853 | 0.000000 | 70513927 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 677,697 | 0.000022 | 70513927 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 651,956 | 82.003998 | 70513927 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 634,653 | 0.036493 | 70513927 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 634,051 | 0.104618 | 70513927 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/BRETT | 10000 | 633,058 | 558,462.645980 | 70513927 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 608,921 | 22,354,249.823308 | 70513927 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 590,622 | 0.001605 | 70513927 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 574,039 | 0.009301 | 70513927 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 527,679 | 1,090.212066 | 70513927 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 483,578 | 0.286919 | 70513927 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 468,079 | 0.799504 | 70513927 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 461,812 | 4,329,656.759819 | 70513927 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 445,288 | 0.024737 | 70513927 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 405,178 | 1,383.369030 | 70513927 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 404,324 | 4,302.468645 | 70513927 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4052 | 393,535 | 558,389.493894 | 70513927 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | CRV/cbBTC | 3000 | 377,478 | 0.000003 | 70513927 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/USDC | 3000 | 356,364 | 1,387.199162 | 70513927 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 343,136 | 368.060683 | 70513927 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 323,193 | 0.000007 | 70513927 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 322,200 | 2.201611 | 70513927 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | cbBTC/EDGE | 7000 | 321,070 | 642,422.038960 | 70513927 | `0x594b83709464A83F37aC77E69DDD447a8A33c0EE` |
| uniswap_v3 | USDC/USDT | 100 | 307,324 | 1.002198 | 70513927 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 305,760 | 0.038874 | 70513927 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 296,273 | 1.391627 | 70513927 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 284,466 | 0.030258 | 70513927 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | WETH/SPX | 10000 | 277,407 | 6,087.627561 | 70513927 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 266,032 | 3,000,203.382203 | 70513927 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 257,189 | 31.167901 | 70513927 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,984 | 0.701605 | 70513927 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 18263 ; routes examinées : 194829684 ; candidats optimisés : 142382 ; net attendu > 0 : 155 ; dernier cycle 304.6 ms
- Rejets (moteur) : {'spread_below_threshold': 188607799, 'liquidity_below_min': 3402056, 'unquotable': 277570, 'negative_expected_net': 142227, 'borrow_bound_too_small': 19430, 'cycle_budget_exhausted': 1342}
- Enregistrements de la session : 18900 ; net attendu > 0 : 155 ; simulés (eth_call de la vraie tx) : 6 (ok 6, échec 0) ; étiquettes ghost N+1 : 3/6 positives
- Décisions : {'REJECTED': 18900} ; motifs de rejet : {'below_safety_margin': 47, 'negative_expected_net': 18745, 'p_lower_below_threshold': 151, 'reliability_not_demonstrated': 4, 'sim_below_estimate': 3}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 70486228 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.046449 WETH | 0.000050 WETH | 0.000000 WETH | 0.000003 WETH | 0.000047 WETH (0.0601 €) | 0.000019 WETH | 10.06 | 0.071 (n=225) | REJECTED | sim_below_estimate(22589517041545<50215030524401), p_lower_below_threshold(0.07<0.75) |
| 70486228 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 64.613797 USDC | 0.070187 USDC | 0.000000 USDC | 0.004894 USDC | 0.065293 USDC (0.0601 €) | — | 10.11 | 0.071 (n=225) | REJECTED | p_lower_below_threshold(0.07<0.75) |
| 70486228 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.048252 WETH | 0.000050 WETH | 0.000000 WETH | 0.000003 WETH | 0.000047 WETH (0.0600 €) | 0.000026 WETH | 9.67 | 0.071 (n=225) | REJECTED | sim_below_estimate(29127108958036<50164299872232), p_lower_below_threshold(0.07<0.75) |
| 70486228 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 67.371780 USDC | 0.070111 USDC | 0.000000 USDC | 0.004894 USDC | 0.065217 USDC (0.0600 €) | — | 9.68 | 0.071 (n=225) | REJECTED | p_lower_below_threshold(0.07<0.75) |
| 70486228 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.045749 WETH | 0.000046 WETH | 0.000000 WETH | 0.000003 WETH | 0.000042 WETH (0.0545 €) | 0.000026 WETH | 9.26 | 0.149 (n=74) | REJECTED | sim_below_estimate(29157180693976<45865465580534), p_lower_below_threshold(0.15<0.75) |
| 70486228 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 64.043956 USDC | 0.064109 USDC | 0.000000 USDC | 0.004894 USDC | 0.059215 USDC (0.0545 €) | — | 9.25 | 0.149 (n=74) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 70501957 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.003157 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0340 €) | 0.000001 cbBTC | 2.57 | 0.294 (n=1770) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 70501957 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 145.488601 USDC | 0.041137 USDC | 0.000000 USDC | 0.004248 USDC | 0.036889 USDC (0.0339 €) | 0.036889 USDC | 2.54 | 0.294 (n=1770) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 70501957 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.104220 WETH | 0.000030 WETH | 0.000000 WETH | 0.000003 WETH | 0.000027 WETH (0.0338 €) | 0.000027 WETH | 2.55 | 0.294 (n=1770) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 70501957 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.004020 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0306 €) | — | 1.82 | 0.125 (n=410) | REJECTED | below_safety_margin(73<80), p_lower_below_threshold(0.13<0.75) |
| 70501957 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 191.276622 USDC | 0.036437 USDC | 0.000000 USDC | 0.003181 USDC | 0.033256 USDC (0.0306 €) | — | 1.74 | 0.125 (n=410) | REJECTED | below_safety_margin(33256<38255), p_lower_below_threshold(0.13<0.75) |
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
| 70501957 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 104.310461 USDC | 0.024671 USDC | 0.000000 USDC | 0.004248 USDC | 0.020423 USDC (0.0188 €) | — | 1.96 | 0.294 (n=1770) | REJECTED | below_safety_margin(20423<20862), p_lower_below_threshold(0.29<0.75) |
| 70501957 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.078752 WETH | 0.000018 WETH | 0.000000 WETH | 0.000003 WETH | 0.000015 WETH (0.0187 €) | — | 1.86 | 0.294 (n=1770) | REJECTED | below_safety_margin(14667905350857<15750378956322), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9280 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
