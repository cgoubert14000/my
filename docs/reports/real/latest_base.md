# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-15T02:44:52+00:00 ; durée 295.38 min ; blocs 70472947 → 70561567 (30805 vus)

## Connexion
- Requêtes RPC : 248445 ; erreurs : 65 ; latence p50/p95 : 158.5/743.4 ms
- Rafraîchissements d'état : 30805 ; âge des données au dernier bloc : 3.16 s ; changements de frais LP observés (pools à frais dynamiques) : 12970
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 30542 ; cycles déclenchés par événement : 10937 ; avance médiane sur le rafraîchissement multicall : 185 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,389.11 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 376 pools, 225 jetons, 10668 routes
- Par DEX : uniswap_v3 112, aerodrome 152, aerodrome_slipstream 77, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 129 (rejetés 2) → 534 jetons ; pools candidats 3502 (énumérés 228, par paires 0), mesurés 378, sous le plancher de 10000.0 $ : 2 → gardés 376 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1422.967018, 'cbBTC': 46434.091086, 'AERO': 0.328148}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,542,220 | 1,389.107865 | 70561581 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,745,014 | 0.030523 | 70561581 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,904,016 | 0.030491 | 70561581 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 8600 | 5,801,056 | 65.927323 | 70561581 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,160,613 | 0.000022 | 70561581 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,939,471 | 1,385.161964 | 70561581 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,809,662 | 0.030517 | 70561581 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,394,350 | 0.999145 | 70561581 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,354,735 | 1,385.714376 | 70561581 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,281,426 | 3.156354 | 70561581 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,127,355 | 39,889.018837 | 70561581 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 169 | 1,667,823 | 1,385.613962 | 70561581 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,618,192 | 0.000022 | 70561581 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,289,010 | 1,176,053.017419 | 70561581 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,235,078 | 0.030505 | 70561581 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,093,394 | 66.074251 | 70561581 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,091,507 | 0.865632 | 70561581 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,069,674 | 15.854711 | 70561581 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | USDC/VVV | 3000 | 1,056,063 | 0.047424 | 70561581 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,040,093 | 89.824481 | 70561581 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,018,049 | 1,388.893984 | 70561581 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 978,069 | 0.000000 | 70561581 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 532 | 925,937 | 0.000022 | 70561581 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 905,878 | 0.005847 | 70561581 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 829,287 | 460.834834 | 70561581 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 766,227 | 15,115.736356 | 70561581 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 747,936 | 4,381.232017 | 70561581 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | USDC/SAPIEN | 4595 | 727,588 | 25.683071 | 70561581 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 715,087 | 32,831,221.200744 | 70561581 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 689,017 | 0.000000 | 70561581 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 674,463 | 0.000022 | 70561581 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | ELSA/USDC | 100 | 641,646 | 0.107057 | 70561581 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | USDC/NOCK | 3000 | 640,549 | 84.950747 | 70561581 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 631,887 | 567,695.357434 | 70561581 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | QUID/USDC | 100 | 616,310 | 0.034799 | 70561581 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 608,429 | 22,530,887.996596 | 70561581 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 587,619 | 0.001605 | 70561581 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 575,028 | 0.009331 | 70561581 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 530,452 | 1,104.077438 | 70561581 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 483,578 | 0.286920 | 70561581 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 469,837 | 0.799504 | 70561581 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 467,207 | 4,262,238.848208 | 70561581 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 441,650 | 0.024446 | 70561581 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 406,602 | 1,385.568811 | 70561581 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 401,201 | 4,352.116076 | 70561581 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4091 | 391,660 | 564,154.977669 | 70561581 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/USDC | 3000 | 357,032 | 1,388.984876 | 70561581 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 344,643 | 367.703639 | 70561581 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 327,334 | 2.201613 | 70561581 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 318,899 | 0.000007 | 70561581 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 307,343 | 1.002154 | 70561581 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 305,266 | 0.038749 | 70561581 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | cbBTC/EDGE | 7000 | 301,084 | 727,907.937189 | 70561581 | `0x594b83709464A83F37aC77E69DDD447a8A33c0EE` |
| aerodrome | USDC/MAI (stable) | 3000 | 296,273 | 1.391627 | 70561581 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 284,243 | 0.030523 | 70561581 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | WETH/SPX | 10000 | 278,030 | 6,105.969924 | 70561581 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 265,531 | 3,032,061.417289 | 70561581 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 257,242 | 31.155059 | 70561581 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,984 | 0.701605 | 70561581 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | WETH/VVV | 8409 | 250,535 | 65.966469 | 70561581 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 41741 ; routes examinées : 445292988 ; candidats optimisés : 378940 ; net attendu > 0 : 369 ; dernier cycle 1226.3 ms
- Rejets (moteur) : {'spread_below_threshold': 432132315, 'liquidity_below_min': 7614496, 'unquotable': 767156, 'negative_expected_net': 378571, 'borrow_bound_too_small': 44468, 'cycle_budget_exhausted': 2679}
- Enregistrements de la session : 143283 ; net attendu > 0 : 369 ; simulés (eth_call de la vraie tx) : 26 (ok 20, échec 6) ; étiquettes ghost N+1 : 6/26 positives
- Décisions : {'REJECTED': 143283} ; motifs de rejet : {'below_safety_margin': 175, 'negative_expected_net': 142914, 'p_lower_below_threshold': 365, 'reliability_not_demonstrated': 4, 'sim_below_estimate': 3, 'simulation_failed': 6}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 70541667 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.209312 WETH | 0.000113 WETH | 0.000000 WETH | 0.000003 WETH | 0.000110 WETH (0.1402 €) | — | 5.24 | 0.243 (n=1398) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.24<0.75) |
| 70541667 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 289.729228 USDC | 0.156337 USDC | 0.000000 USDC | 0.004181 USDC | 0.152156 USDC (0.1400 €) | — | 5.25 | 0.243 (n=1398) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 70541667 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.006137 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000003 cbBTC (0.1399 €) | — | 5.44 | 0.243 (n=1398) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 70541667 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.173421 WETH | 0.000101 WETH | 0.000000 WETH | 0.000002 WETH | 0.000099 WETH (0.1262 €) | — | 5.69 | 0.096 (n=131) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.10<0.75) |
| 70541667 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 240.662987 USDC | 0.140165 USDC | 0.000000 USDC | 0.003124 USDC | 0.137041 USDC (0.1261 €) | — | 5.69 | 0.096 (n=131) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 70541667 | WETH→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.191517 WETH | 0.000100 WETH | 0.000000 WETH | 0.000003 WETH | 0.000097 WETH (0.1235 €) | — | 5.04 | 0.243 (n=1398) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.24<0.75) |
| 70541667 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 275.212547 USDC | 0.138281 USDC | 0.000000 USDC | 0.004181 USDC | 0.134100 USDC (0.1234 €) | — | 4.87 | 0.243 (n=1398) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 70541667 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→cbBTC | 0.005639 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000003 cbBTC (0.1232 €) | — | 5.21 | 0.243 (n=1398) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 70541667 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.179928 WETH | 0.000091 WETH | 0.000000 WETH | 0.000003 WETH | 0.000088 WETH (0.1120 €) | — | 4.87 | 0.243 (n=1398) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 70541667 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 236.604170 USDC | 0.125709 USDC | 0.000000 USDC | 0.004181 USDC | 0.121528 USDC (0.1118 €) | — | 5.14 | 0.243 (n=1398) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 70541667 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.005056 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000003 cbBTC (0.1114 €) | — | 5.26 | 0.243 (n=1398) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 70541667 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.081820 WETH | 0.000051 WETH | 0.000000 WETH | 0.000003 WETH | 0.000048 WETH (0.0614 €) | — | 5.87 | 0.243 (n=1398) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 70541667 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 112.670980 USDC | 0.070897 USDC | 0.000000 USDC | 0.004391 USDC | 0.066506 USDC (0.0612 €) | — | 5.90 | 0.243 (n=1398) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 70541667 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→cbBTC | 0.002429 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0612 €) | — | 6.01 | 0.243 (n=1398) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 70486228 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.046449 WETH | 0.000050 WETH | 0.000000 WETH | 0.000003 WETH | 0.000047 WETH (0.0601 €) | 0.000019 WETH | 10.06 | 0.071 (n=225) | REJECTED | sim_below_estimate(22589517041545<50215030524401), p_lower_below_threshold(0.07<0.75) |
| 70486228 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 64.613797 USDC | 0.070187 USDC | 0.000000 USDC | 0.004894 USDC | 0.065293 USDC (0.0601 €) | — | 10.11 | 0.071 (n=225) | REJECTED | p_lower_below_threshold(0.07<0.75) |
| 70486228 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.048252 WETH | 0.000050 WETH | 0.000000 WETH | 0.000003 WETH | 0.000047 WETH (0.0600 €) | 0.000026 WETH | 9.67 | 0.071 (n=225) | REJECTED | sim_below_estimate(29127108958036<50164299872232), p_lower_below_threshold(0.07<0.75) |
| 70486228 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 67.371780 USDC | 0.070111 USDC | 0.000000 USDC | 0.004894 USDC | 0.065217 USDC (0.0600 €) | — | 9.68 | 0.071 (n=225) | REJECTED | p_lower_below_threshold(0.07<0.75) |
| 70486228 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.045749 WETH | 0.000046 WETH | 0.000000 WETH | 0.000003 WETH | 0.000042 WETH (0.0545 €) | 0.000026 WETH | 9.26 | 0.149 (n=74) | REJECTED | sim_below_estimate(29157180693976<45865465580534), p_lower_below_threshold(0.15<0.75) |
| 70486228 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 64.043956 USDC | 0.064109 USDC | 0.000000 USDC | 0.004894 USDC | 0.059215 USDC (0.0545 €) | — | 9.25 | 0.149 (n=74) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 70541667 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.153185 WETH | 0.000038 WETH | 0.000000 WETH | 0.000002 WETH | 0.000036 WETH (0.0458 €) | — | 2.34 | 0.125 (n=410) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 70541667 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 211.376383 USDC | 0.052895 USDC | 0.000000 USDC | 0.003124 USDC | 0.049771 USDC (0.0458 €) | — | 2.35 | 0.125 (n=410) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 70541667 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.154723 WETH | 0.000033 WETH | 0.000000 WETH | 0.000003 WETH | 0.000030 WETH (0.0388 €) | — | 1.96 | 0.294 (n=1773) | REJECTED | below_safety_margin(30363298118414<30944647695542), p_lower_below_threshold(0.29<0.75) |
| 70541667 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 224.680343 USDC | 0.046114 USDC | 0.000000 USDC | 0.004181 USDC | 0.041933 USDC (0.0386 €) | — | 1.87 | 0.294 (n=1773) | REJECTED | below_safety_margin(41933<44936), p_lower_below_threshold(0.29<0.75) |
| 70541667 | cbBTC→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.004445 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0385 €) | — | 2.07 | 0.294 (n=1773) | REJECTED | p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9300 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ✅ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
