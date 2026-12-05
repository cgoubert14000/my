# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T04:01:26+00:00 ; durée 262.95 min ; blocs 66185642 → 66264551 (24539 vus)

## Connexion
- Requêtes RPC : 189577 ; erreurs : 2 ; latence p50/p95 : 572.7/1,185.1 ms
- Rafraîchissements d'état : 24539 ; âge des données au dernier bloc : 5.93 s ; changements de frais LP observés (pools à frais dynamiques) : 24829
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 96621 ; cycles déclenchés par événement : 18760 ; avance médiane sur le rafraîchissement multicall : 277 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,388.73 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 369 pools, 227 jetons, 10514 routes
- Par DEX : uniswap_v3 107, aerodrome 156, aerodrome_slipstream 73, pancakeswap_v3 23, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3529 (énumérés 230, par paires 0), mesurés 374, sous le plancher de 10000.0 $ : 5 → gardés 369 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1403.510066, 'cbBTC': 44439.295172, 'AERO': 0.308198}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 70,794,905 | 1,388.727581 | 66264525 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,857,341 | 0.031485 | 66264551 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,884,955 | 0.031509 | 66264525 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 5,871,652 | 64.548059 | 66264547 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 4,781,672 | 1,385.483210 | 66264525 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,059,326 | 0.000023 | 66264525 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,841,013 | 0.031499 | 66264534 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,550,135 | 1,385.761284 | 66264551 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,440,762 | 3.248402 | 66264525 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,261,461 | 1.000075 | 66264525 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,002,374 | 45,002.696417 | 66264525 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 278 | 1,781,968 | 1,385.704566 | 66264549 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,410,470 | 0.031511 | 66264525 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,280,098 | 1,191,837.466890 | 66264525 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,096,393 | 14.860711 | 66264525 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,085,962 | 64.099468 | 66264525 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,058,471 | 0.000000 | 66264525 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,040,948 | 89.677145 | 66264525 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 995,372 | 1,387.990522 | 66264525 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | USDC/VVV | 3000 | 962,896 | 0.046582 | 66264525 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 955,657 | 0.000023 | 66264529 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 871,932 | 0.005584 | 66264525 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| uniswap_v3 | USDC/cbBTC | 3000 | 855,198 | 0.000023 | 66264525 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 835,143 | 441.531561 | 66264525 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 819,511 | 0.000023 | 66264551 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/AERO | 3000 | 773,950 | 4,514.875905 | 66264525 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 762,490 | 14,036.485677 | 66264525 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 724,701 | 31,621,344.391721 | 66264525 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 690,316 | 89.920591 | 66264525 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 656,747 | 0.000000 | 66264525 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 639,542 | 547,009.154841 | 66264525 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 620,257 | 22,596,030.084855 | 66264525 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 607,399 | 0.010539 | 66264549 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | WETH/USDC | 3000 | 587,461 | 1,388.848637 | 66264547 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 581,686 | 0.001675 | 66264525 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 581,568 | 0.031863 | 66264525 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 543,250 | 0.080224 | 66264525 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4540 | 510,724 | 38.660157 | 66264525 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 482,300 | 1,385.649991 | 66264525 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/wstETH | 3000 | 470,402 | 0.802136 | 66264525 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 453,038 | 4,505,989.263202 | 66264549 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 408,765 | 4,514.650979 | 66264525 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/USDC | 10000 | 407,972 | 1,384.611531 | 66264525 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| uniswap_v3 | WETH/MORPHO | 3000 | 402,789 | 1,007.441491 | 66264525 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | FLOCK/USDC | 3000 | 398,208 | 0.021144 | 66264525 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4043 | 398,159 | 545,303.235022 | 66264525 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | TIG/USDC | 10000 | 390,912 | 0.193148 | 66264525 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/NPC | 3000 | 388,352 | 164,429.310381 | 66264525 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| aerodrome | USDC/MAI (stable) | 3000 | 348,858 | 1.361254 | 66264525 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/cbZEC | 10000 | 323,273 | 1.641979 | 66264525 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 311,240 | 372.538358 | 66264525 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 311,028 | 0.000007 | 66264525 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 298,448 | 0.037038 | 66264525 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 279,251 | 6,049.375005 | 66264525 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 274,654 | 2,692,377.500721 | 66264525 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 274,474 | 151.578376 | 66264525 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| uniswap_v3 | WETH/USDC | 100 | 266,220 | 1,385.975695 | 66264549 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome_slipstream | WETH/VVV | 2784 | 263,835 | 64.548932 | 66264525 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | USDC/USDT | 100 | 263,176 | 1.002397 | 66264525 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | DOLA/USDC (stable) | 3000 | 257,755 | 0.719107 | 66264525 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 43298 ; routes examinées : 455109004 ; candidats optimisés : 164842 ; net attendu > 0 : 341 ; dernier cycle 116.0 ms
- Rejets (moteur) : {'spread_below_threshold': 425633082, 'liquidity_below_min': 17088656, 'negative_expected_net': 164501, 'borrow_bound_too_small': 96603, 'cycle_budget_exhausted': 2264}
- Enregistrements de la session : 7720 ; net attendu > 0 : 232 ; simulés (eth_call de la vraie tx) : 9 (ok 9, échec 0) ; étiquettes ghost N+1 : 9/9 positives
- Décisions : {'REJECTED': 7720} ; motifs de rejet : {'below_safety_margin': 83, 'negative_expected_net': 7488, 'p_lower_below_threshold': 214, 'reliability_not_demonstrated': 18, 'sim_below_estimate': 3}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66212565 | cbBTC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.014692 cbBTC | 0.000044 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000043 cbBTC (1.7563 €) | — | 29.57 | 0.000 (n=25) | REJECTED | reliability_not_demonstrated |
| 66212565 | WETH→[aerodrome_slipstream]→cbBTC→[uniswap_v3]→WETH | 0.468800 WETH | 0.001404 WETH | 0.000000 WETH | 0.000029 WETH | 0.001375 WETH (1.7554 €) | 0.001286 WETH | 29.33 | 0.000 (n=25) | REJECTED | sim_below_estimate(1315167177001663<1403822823463710), reliability_not_demonstrated |
| 66212565 | cbBTC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.014154 cbBTC | 0.000036 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000035 cbBTC (1.4196 €) | — | 24.81 | 0.000 (n=25) | REJECTED | reliability_not_demonstrated |
| 66212565 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→WETH | 0.458648 WETH | 0.001134 WETH | 0.000000 WETH | 0.000023 WETH | 0.001111 WETH (1.4188 €) | 0.001025 WETH | 24.23 | 0.000 (n=25) | REJECTED | sim_below_estimate(1047514461831054<1134205058199198), reliability_not_demonstrated |
| 66212565 | USDC→[pancakeswap_v3]→cbBTC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 226.563724 USDC | 0.891347 USDC | 0.000000 USDC | 0.039801 USDC | 0.851546 USDC (0.7834 €) | — | 37.59 | 0.087 (n=68) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 66212565 | cbBTC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.005018 cbBTC | 0.000019 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000018 cbBTC (0.7484 €) | — | 36.83 | 0.087 (n=68) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 66223981 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 1,206.497266 USDC | 0.699604 USDC | 0.000000 USDC | 0.008131 USDC | 0.691473 USDC (0.6362 €) | — | 5.73 | 0.094 (n=125) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 66223981 | cbBTC→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.027841 cbBTC | 0.000016 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000016 cbBTC (0.6361 €) | — | 5.74 | 0.094 (n=125) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 66212565 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC→[uniswap_v3]→WETH | 0.117974 WETH | 0.000330 WETH | 0.000000 WETH | 0.000029 WETH | 0.000302 WETH (0.3851 €) | 0.000317 WETH | 25.57 | 0.087 (n=68) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 66201562 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.141995 WETH | 0.000088 WETH | 0.000000 WETH | 0.000011 WETH | 0.000076 WETH (0.0992 €) | 0.000076 WETH | 5.38 | 0.235 (n=1351) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66201562 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.004408 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0990 €) | — | 5.42 | 0.235 (n=1351) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66201562 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 203.869278 USDC | 0.123760 USDC | 0.000000 USDC | 0.016220 USDC | 0.107540 USDC (0.0989 €) | — | 5.27 | 0.235 (n=1351) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66201562 | cbBTC→[aerodrome_slipstream]→AERO→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.002287 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0941 €) | — | 9.92 | 0.161 (n=251) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66201562 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→AERO→[uniswap_v3]→USDC | 111.310521 USDC | 0.118456 USDC | 0.000000 USDC | 0.016220 USDC | 0.102236 USDC (0.0941 €) | — | 9.18 | 0.161 (n=251) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66201562 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 138.905098 USDC | 0.101754 USDC | 0.000000 USDC | 0.012274 USDC | 0.089480 USDC (0.0823 €) | — | 6.44 | 0.080 (n=523) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 66201562 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.002848 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0820 €) | — | 6.95 | 0.080 (n=523) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 66201562 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.095453 WETH | 0.000059 WETH | 0.000000 WETH | 0.000011 WETH | 0.000048 WETH (0.0623 €) | 0.000048 WETH | 5.02 | 0.124 (n=12) | REJECTED | reliability_not_demonstrated |
| 66201562 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.002846 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0617 €) | — | 5.24 | 0.124 (n=12) | REJECTED | reliability_not_demonstrated |
| 66201562 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 137.068323 USDC | 0.083638 USDC | 0.000000 USDC | 0.016928 USDC | 0.066710 USDC (0.0614 €) | — | 4.87 | 0.124 (n=12) | REJECTED | reliability_not_demonstrated |
| 66201562 | cbBTC→[pancakeswap_v3]→WETH→[uniswap_v2]→USDC→[pancakeswap_v3]→cbBTC | 0.002915 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0477 €) | — | 3.94 | 0.156 (n=2) | REJECTED | reliability_not_demonstrated |
| 66201562 | WETH→[uniswap_v2]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.083908 WETH | 0.000047 WETH | 0.000000 WETH | 0.000010 WETH | 0.000036 WETH (0.0474 €) | 0.000036 WETH | 4.35 | 0.156 (n=2) | REJECTED | reliability_not_demonstrated |
| 66201562 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[uniswap_v2]→USDC | 116.806093 USDC | 0.066252 USDC | 0.000000 USDC | 0.014772 USDC | 0.051480 USDC (0.0474 €) | — | 4.41 | 0.156 (n=2) | REJECTED | reliability_not_demonstrated |
| 66201562 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC | 0.002435 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0456 €) | — | 4.52 | 0.200 (n=144) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 66201562 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.078912 WETH | 0.000046 WETH | 0.000000 WETH | 0.000011 WETH | 0.000035 WETH (0.0453 €) | — | 4.42 | 0.200 (n=144) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 66201562 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 114.962216 USDC | 0.064553 USDC | 0.000000 USDC | 0.015576 USDC | 0.048977 USDC (0.0451 €) | — | 4.26 | 0.200 (n=144) | REJECTED | p_lower_below_threshold(0.20<0.75) |

## Fiabilité et décision
- Observations ghost : 8998 ; taux observé 0.243 ; borne inférieure crédible (0.9) 0.237 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.7% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
