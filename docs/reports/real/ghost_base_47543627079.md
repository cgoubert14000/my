# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T22:23:15+00:00 ; durée 323.27 min ; blocs 66498083 → 66595063 (20498 vus)

## Connexion
- Requêtes RPC : 186634 ; erreurs : 0 ; latence p50/p95 : 413.4/1,481.4 ms
- Rafraîchissements d'état : 20498 ; âge des données au dernier bloc : 6.87 s ; changements de frais LP observés (pools à frais dynamiques) : 19899
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 34551 ; cycles déclenchés par événement : 8066 ; avance médiane sur le rafraîchissement multicall : 257 ms
- Gaz : base fee 0.005004 gwei ; prix ETH (pool le plus profond) : 1,340.05 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 364 pools, 218 jetons, 11282 routes
- Par DEX : uniswap_v3 108, aerodrome 147, aerodrome_slipstream 76, pancakeswap_v3 25, uniswap_v2 7, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 125 (rejetés 2) → 530 jetons ; pools candidats 3479 (énumérés 223, par paires 0), mesurés 366, sous le plancher de 10000.0 $ : 2 → gardés 364 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1309.965849, 'cbBTC': 43337.446352, 'AERO': 0.294726}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 67,062,906 | 1,340.052085 | 66595082 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 17,093,855 | 0.030689 | 66595082 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,053,395 | 56.545399 | 66595082 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,643,794 | 0.030654 | 66595082 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,946,948 | 0.000023 | 66595082 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,941,499 | 1,336.836378 | 66595082 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,740,775 | 0.030681 | 66595082 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,355,778 | 3.201211 | 66595082 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,319,183 | 1,337.464789 | 66595082 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,299,221 | 0.997699 | 66595082 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 1,994,304 | 42,243.083256 | 66595082 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 177 | 1,697,230 | 1,337.138570 | 66595082 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,462,669 | 0.854833 | 66595082 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,338,878 | 0.000023 | 66595082 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,252,993 | 0.030670 | 66595082 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,251,850 | 1,160,400.082037 | 66595082 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,083,953 | 15.305001 | 66595082 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,040,833 | 89.696914 | 66595082 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,034,479 | 0.000000 | 66595082 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 1,034,111 | 0.042248 | 66595082 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,012,727 | 56.151308 | 66595082 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v2 | WETH/USDC | 3000 | 1,002,648 | 1,340.185689 | 66595082 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 400 | 940,463 | 0.000023 | 66595082 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 848,340 | 0.005663 | 66595082 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 816,426 | 414.088549 | 66595082 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 766,881 | 13,515.096934 | 66595082 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 752,000 | 4,295.360946 | 66595082 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 697,992 | 31,762,921.111001 | 66595082 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 681,529 | 0.000023 | 66595082 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 652,500 | 100.645453 | 66595082 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 637,010 | 0.000000 | 66595082 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 631,280 | 513,144.595853 | 66595082 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 620,479 | 0.010967 | 66595082 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 605,571 | 22,174,300.262499 | 66595082 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 582,806 | 0.001715 | 66595082 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 578,898 | 0.031649 | 66595082 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 549,114 | 1,340.482676 | 66595082 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| pancakeswap_v3 | ELSA/USDC | 100 | 534,961 | 0.078439 | 66595082 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 502,258 | 39.482617 | 66595082 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 452,713 | 0.805933 | 66595082 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 435,049 | 4,545,932.751997 | 66595082 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 414,451 | 1,031.209391 | 66595082 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/AERO | 10000 | 404,445 | 4,317.603736 | 66595082 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 401,897 | 1,336.811725 | 66595082 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4109 | 397,482 | 511,191.268185 | 66595082 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | FLOCK/USDC | 3000 | 387,970 | 0.020371 | 66595082 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | TIG/USDC | 10000 | 387,333 | 0.189117 | 66595082 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | USDC/MAI (stable) | 3000 | 344,970 | 1.352240 | 66595082 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/UNI | 10000 | 343,516 | 355.037260 | 66595082 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 312,787 | 1.566747 | 66595082 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 312,320 | 0.000007 | 66595082 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 299,240 | 0.037234 | 66595082 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 298,085 | 1.002362 | 66595082 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | USDC/REPPO | 3000 | 271,964 | 153.393590 | 66595082 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome | WETH/SPX | 10000 | 270,758 | 5,991.645602 | 66595082 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 263,474 | 2,878,559.639472 | 66595082 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2703 | 262,521 | 56.551042 | 66595082 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 257,388 | 31.119758 | 66595082 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,749 | 0.700098 | 66595082 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 247,630 | 0.002707 | 66595082 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 28563 ; routes examinées : 322247766 ; candidats optimisés : 245809 ; net attendu > 0 : 363 ; dernier cycle 411.7 ms
- Rejets (moteur) : {'spread_below_threshold': 308514430, 'liquidity_below_min': 9505716, 'negative_expected_net': 245446, 'borrow_bound_too_small': 33231, 'cycle_budget_exhausted': 2227}
- Enregistrements de la session : 39698 ; net attendu > 0 : 352 ; simulés (eth_call de la vraie tx) : 18 (ok 13, échec 5) ; étiquettes ghost N+1 : 11/18 positives
- Décisions : {'REJECTED': 39698} ; motifs de rejet : {'below_safety_margin': 204, 'negative_expected_net': 39346, 'p_lower_below_threshold': 322, 'reliability_not_demonstrated': 30, 'sim_below_estimate': 1, 'simulation_failed': 5, 'stale_data': 25}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66505007 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 96.063868 USDC | 0.142576 USDC | 0.000000 USDC | 0.003873 USDC | 0.138703 USDC (0.1276 €) | — | 14.44 | 0.011 (n=124) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 66505007 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.002121 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000003 cbBTC (0.1271 €) | — | 14.76 | 0.011 (n=124) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 66505007 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 81.767370 USDC | 0.095020 USDC | 0.000000 USDC | 0.003873 USDC | 0.091147 USDC (0.0839 €) | — | 11.15 | 0.054 (n=39) | REJECTED | p_lower_below_threshold(0.05<0.75) |
| 66505007 | cbBTC→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.001772 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0837 €) | — | 11.62 | 0.054 (n=39) | REJECTED | p_lower_below_threshold(0.05<0.75) |
| 66505007 | USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→USDC | 79.209170 USDC | 0.086534 USDC | 0.000000 USDC | 0.003873 USDC | 0.082661 USDC (0.0760 €) | — | 10.44 | 0.054 (n=39) | REJECTED | p_lower_below_threshold(0.05<0.75) |
| 66505007 | cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.001746 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0760 €) | — | 10.71 | 0.054 (n=39) | REJECTED | p_lower_below_threshold(0.05<0.75) |
| 66509939 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 162.336122 USDC | 0.061212 USDC | 0.000000 USDC | 0.004561 USDC | 0.056651 USDC (0.0521 €) | — | 3.49 | 0.221 (n=17) | REJECTED | reliability_not_demonstrated |
| 66509939 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.123791 WETH | 0.000045 WETH | 0.000000 WETH | 0.000003 WETH | 0.000042 WETH (0.0521 €) | 0.000042 WETH | 3.36 | 0.221 (n=17) | REJECTED | reliability_not_demonstrated |
| 66509939 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.003434 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0519 €) | — | 3.70 | 0.221 (n=17) | REJECTED | reliability_not_demonstrated |
| 66509939 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 146.659490 USDC | 0.056025 USDC | 0.000000 USDC | 0.004561 USDC | 0.051464 USDC (0.0473 €) | — | 3.51 | 0.221 (n=17) | REJECTED | reliability_not_demonstrated |
| 66509939 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.107425 WETH | 0.000041 WETH | 0.000000 WETH | 0.000003 WETH | 0.000038 WETH (0.0472 €) | 0.000038 WETH | 3.51 | 0.221 (n=17) | REJECTED | reliability_not_demonstrated |
| 66509939 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.003238 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0470 €) | — | 3.55 | 0.221 (n=17) | REJECTED | reliability_not_demonstrated |
| 66507284 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.067624 WETH | 0.000033 WETH | 0.000000 WETH | 0.000005 WETH | 0.000028 WETH (0.0350 €) | 0.000028 WETH | 4.17 | 0.205 (n=145) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 66507284 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC | 0.001955 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0350 €) | — | 4.40 | 0.205 (n=145) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 66507284 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 94.983445 USDC | 0.044754 USDC | 0.000000 USDC | 0.006869 USDC | 0.037885 USDC (0.0349 €) | — | 3.99 | 0.205 (n=145) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 66507284 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.110592 WETH | 0.000033 WETH | 0.000000 WETH | 0.000005 WETH | 0.000028 WETH (0.0347 €) | 0.000028 WETH | 2.52 | 0.137 (n=56) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66507284 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 149.132608 USDC | 0.044807 USDC | 0.000000 USDC | 0.007190 USDC | 0.037617 USDC (0.0346 €) | — | 2.52 | 0.137 (n=56) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66507284 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.003239 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0346 €) | — | 2.62 | 0.137 (n=56) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66498282 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.124217 WETH | 0.000029 WETH | 0.000000 WETH | 0.000003 WETH | 0.000026 WETH (0.0312 €) | 0.000026 WETH | 2.08 | 0.145 (n=53) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66498282 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 161.907071 USDC | 0.038198 USDC | 0.000000 USDC | 0.004392 USDC | 0.033806 USDC (0.0311 €) | 0.033806 USDC | 2.09 | 0.145 (n=53) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66498282 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.003628 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0310 €) | 0.000001 cbBTC | 2.15 | 0.145 (n=53) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66507284 | cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.002373 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0309 €) | — | 3.20 | 0.238 (n=1360) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66507284 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.081706 WETH | 0.000030 WETH | 0.000000 WETH | 0.000005 WETH | 0.000025 WETH (0.0308 €) | 0.000025 WETH | 3.03 | 0.238 (n=1360) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66507284 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 104.548158 USDC | 0.040545 USDC | 0.000000 USDC | 0.007190 USDC | 0.033355 USDC (0.0307 €) | — | 3.19 | 0.238 (n=1360) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66509939 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome]→WETH→[pancakeswap_v3]→cbBTC | 0.001864 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0278 €) | — | 3.65 | 0.203 (n=146) | REJECTED | p_lower_below_threshold(0.20<0.75) |

## Fiabilité et décision
- Observations ghost : 9056 ; taux observé 0.245 ; borne inférieure crédible (0.9) 0.239 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.9% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
