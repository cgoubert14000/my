# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-06T14:55:24+00:00 ; durée 279.4 min ; blocs 66808891 → 66892643 (21738 vus)

## Connexion
- Requêtes RPC : 180185 ; erreurs : 5 ; latence p50/p95 : 309.6/1,182.0 ms
- Rafraîchissements d'état : 21738 ; âge des données au dernier bloc : 20.08 s ; changements de frais LP observés (pools à frais dynamiques) : 15064
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 0 ; cycles déclenchés par événement : 0 ; avance médiane sur le rafraîchissement multicall : — ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,429.32 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 376 pools, 225 jetons, 11284 routes
- Par DEX : uniswap_v3 110, aerodrome 154, aerodrome_slipstream 77, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3523 (énumérés 231, par paires 0), mesurés 378, sous le plancher de 10000.0 $ : 2 → gardés 376 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1409.083986, 'cbBTC': 44771.45731, 'AERO': 0.319741}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,016,136 | 1,429.318444 | 66892643 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 18,215,927 | 0.031069 | 66892643 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,586,569 | 0.031009 | 66892643 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,277,779 | 59.845588 | 66892643 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 4,161,650 | 1,426.418720 | 66892643 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,765,976 | 0.000022 | 66892643 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,879,953 | 0.031061 | 66892643 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,421,275 | 0.997935 | 66892643 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,392,132 | 3.077613 | 66892643 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,383,267 | 1,425.928651 | 66892643 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | WETH/KTA | 3000 | 2,097,664 | 43,437.691944 | 66892643 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 216 | 1,797,207 | 1,426.048045 | 66892643 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,468,527 | 0.855455 | 66892643 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,355,014 | 0.000022 | 66892643 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,321,050 | 1,185,465.530077 | 66892643 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,319,139 | 0.031025 | 66892643 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,108,176 | 14.464959 | 66892643 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,100,620 | 0.000000 | 66892643 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,074,408 | 59.835305 | 66892643 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,049,075 | 0.041961 | 66892643 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,035,689 | 1,430.333629 | 66892643 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,035,686 | 90.590639 | 66892643 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 532 | 985,440 | 0.000022 | 66892643 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 929,812 | 0.005769 | 66892643 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 866,164 | 427.141528 | 66892643 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 802,790 | 13,776.250940 | 66892643 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 785,955 | 4,376.621039 | 66892643 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 758,181 | 30,122,766.065699 | 66892643 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 700,408 | 0.000000 | 66892643 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 691,295 | 0.000022 | 66892643 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 683,185 | 493,079.545426 | 66892643 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 671,834 | 0.012711 | 66892643 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | USDC/NOCK | 3000 | 661,154 | 98.027841 | 66892643 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/TOSHI | 10000 | 646,745 | 22,119,833.707622 | 66892643 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 619,053 | 0.001743 | 66892643 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 592,987 | 0.032800 | 66892643 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 583,201 | 0.090009 | 66892643 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 515,592 | 38.258237 | 66892643 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 482,880 | 0.804946 | 66892643 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| aerodrome | WETH/USDC | 3000 | 469,919 | 1,430.152672 | 66892643 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 469,334 | 4,448,239.644485 | 66892643 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 454,192 | 0.259889 | 66892643 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome_slipstream | WETH/BRETT | 4082 | 432,889 | 492,525.830190 | 66892643 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 426,890 | 1,426.646654 | 66892643 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 425,423 | 4,353.915356 | 66892643 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 416,360 | 0.022484 | 66892643 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 415,317 | 1,113.083147 | 66892643 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | WETH/UNI | 10000 | 366,716 | 356.893662 | 66892643 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 353,675 | 1.707056 | 66892643 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 338,033 | 1.355803 | 66892643 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 326,275 | 0.000007 | 66892643 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 308,311 | 1.002209 | 66892643 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 305,125 | 0.038713 | 66892643 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 293,783 | 5,789.871388 | 66892643 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 286,922 | 2,765,788.082726 | 66892643 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2709 | 280,982 | 59.862364 | 66892643 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | USDC/REPPO | 3000 | 279,097 | 147.938978 | 66892643 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome | USDC/TALNT | 3000 | 256,068 | 31.441380 | 66892643 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,804 | 0.700357 | 66892643 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,248 | 0.002809 | 66892643 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 21737 ; routes examinées : 245280308 ; candidats optimisés : 140663 ; net attendu > 0 : 191 ; dernier cycle 1471.4 ms
- Rejets (moteur) : {'spread_below_threshold': 237147694, 'liquidity_below_min': 4508656, 'negative_expected_net': 140472, 'borrow_bound_too_small': 105399, 'cycle_budget_exhausted': 8134}
- Enregistrements de la session : 34390 ; net attendu > 0 : 188 ; simulés (eth_call de la vraie tx) : 11 (ok 11, échec 0) ; étiquettes ghost N+1 : 11/11 positives
- Décisions : {'REJECTED': 34390} ; motifs de rejet : {'below_safety_margin': 58, 'negative_expected_net': 34202, 'p_lower_below_threshold': 173, 'price_impact': 6, 'reliability_not_demonstrated': 15}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66849578 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.035311 cbBTC | 0.000014 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000014 cbBTC (0.6014 €) | — | 4.02 | 0.264 (n=6) | REJECTED | reliability_not_demonstrated |
| 66849578 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 1.140467 WETH | 0.000461 WETH | 0.000000 WETH | 0.000003 WETH | 0.000458 WETH (0.6014 €) | 0.000465 WETH | 4.02 | 0.264 (n=6) | REJECTED | reliability_not_demonstrated |
| 66850201 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.314747 WETH | 0.000109 WETH | 0.000000 WETH | 0.000006 WETH | 0.000103 WETH (0.1367 €) | 0.000103 WETH | 3.28 | 0.240 (n=1364) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66850201 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 449.500489 USDC | 0.156328 USDC | 0.000000 USDC | 0.007986 USDC | 0.148342 USDC (0.1365 €) | — | 3.30 | 0.240 (n=1364) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66850201 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.009272 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000003 cbBTC (0.1365 €) | — | 3.44 | 0.240 (n=1364) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66850201 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.097440 WETH | 0.000071 WETH | 0.000000 WETH | 0.000006 WETH | 0.000066 WETH (0.0869 €) | 0.000066 WETH | 6.73 | 0.350 (n=663) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 66850201 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 139.159200 USDC | 0.102147 USDC | 0.000000 USDC | 0.007986 USDC | 0.094161 USDC (0.0866 €) | — | 6.77 | 0.350 (n=663) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 66850201 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.003039 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0864 €) | — | 6.65 | 0.350 (n=663) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 66849578 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 150.272064 USDC | 0.080030 USDC | 0.000000 USDC | 0.005347 USDC | 0.074683 USDC (0.0687 €) | — | 4.97 | 0.286 (n=19) | REJECTED | reliability_not_demonstrated |
| 66849578 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.003078 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0686 €) | — | 5.26 | 0.286 (n=19) | REJECTED | reliability_not_demonstrated |
| 66849578 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.101828 WETH | 0.000056 WETH | 0.000000 WETH | 0.000004 WETH | 0.000052 WETH (0.0685 €) | 0.000052 WETH | 5.12 | 0.286 (n=19) | REJECTED | reliability_not_demonstrated |
| 66850201 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.093645 WETH | 0.000055 WETH | 0.000000 WETH | 0.000006 WETH | 0.000049 WETH (0.0656 €) | 0.000049 WETH | 5.28 | 0.240 (n=1364) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66850201 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 128.696409 USDC | 0.079168 USDC | 0.000000 USDC | 0.007986 USDC | 0.071182 USDC (0.0655 €) | — | 5.53 | 0.240 (n=1364) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66850201 | cbBTC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.002712 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0654 €) | — | 5.64 | 0.240 (n=1364) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66849683 | USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→USDC | 92.887323 USDC | 0.072168 USDC | 0.000000 USDC | 0.004192 USDC | 0.067976 USDC (0.0625 €) | — | 7.32 | 0.094 (n=125) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 66849683 | cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.001995 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0622 €) | — | 7.32 | 0.094 (n=125) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 66849683 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 76.097886 USDC | 0.071748 USDC | 0.000000 USDC | 0.005609 USDC | 0.066139 USDC (0.0608 €) | — | 8.69 | 0.179 (n=258) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66849683 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[sushiswap_v3]→WETH | 0.052966 WETH | 0.000050 WETH | 0.000000 WETH | 0.000004 WETH | 0.000046 WETH (0.0606 €) | 0.000184 WETH | 8.67 | 0.179 (n=258) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66849683 | cbBTC→[uniswap_v3]→USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001633 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0605 €) | — | 8.70 | 0.179 (n=258) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 66850201 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.084714 WETH | 0.000047 WETH | 0.000000 WETH | 0.000006 WETH | 0.000042 WETH (0.0553 €) | — | 4.93 | 0.350 (n=663) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 66850201 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 123.512801 USDC | 0.068100 USDC | 0.000000 USDC | 0.007986 USDC | 0.060114 USDC (0.0553 €) | — | 4.87 | 0.350 (n=663) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 66850201 | cbBTC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.002495 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0552 €) | — | 5.17 | 0.350 (n=663) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 66849683 | USDC→[sushiswap_v3]→WETH→[uniswap_v3]→cbBTC→[uniswap_v3]→USDC | 71.508320 USDC | 0.062208 USDC | 0.000000 USDC | 0.005609 USDC | 0.056599 USDC (0.0521 €) | — | 7.92 | 0.349 (n=662) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 66849683 | WETH→[uniswap_v3]→cbBTC→[uniswap_v3]→USDC→[sushiswap_v3]→WETH | 0.049109 WETH | 0.000043 WETH | 0.000000 WETH | 0.000004 WETH | 0.000039 WETH (0.0518 €) | 0.000183 WETH | 7.99 | 0.349 (n=662) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 66849683 | cbBTC→[uniswap_v3]→USDC→[sushiswap_v3]→WETH→[uniswap_v3]→cbBTC | 0.001490 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0515 €) | — | 8.12 | 0.130 (n=171) | REJECTED | p_lower_below_threshold(0.13<0.75) |

## Fiabilité et décision
- Observations ghost : 9081 ; taux observé 0.247 ; borne inférieure crédible (0.9) 0.241 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.1% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ❌ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
