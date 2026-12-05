# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T13:04:31+00:00 ; durée 112.5 min ; blocs 66393684 → 66427431 (5339 vus)

## Connexion
- Requêtes RPC : 52773 ; erreurs : 0 ; latence p50/p95 : 333.3/1,775.1 ms
- Rafraîchissements d'état : 5339 ; âge des données au dernier bloc : 10.81 s ; changements de frais LP observés (pools à frais dynamiques) : 9009
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 18548 ; cycles déclenchés par événement : 3124 ; avance médiane sur le rafraîchissement multicall : 312 ms
- Gaz : base fee 0.024528 gwei ; prix ETH (pool le plus profond) : 1,270.79 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 371 pools, 226 jetons, 11120 routes
- Par DEX : uniswap_v3 107, aerodrome 154, aerodrome_slipstream 75, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3556 (énumérés 229, par paires 0), mesurés 374, sous le plancher de 10000.0 $ : 3 → gardés 371 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1396.051571, 'cbBTC': 43979.871466, 'AERO': 0.302309}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 64,607,286 | 1,270.665601 | 66427464 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,541,821 | 0.030641 | 66427464 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 5,654,667 | 58.278315 | 66427464 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,279,347 | 0.030692 | 66427464 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,885,653 | 0.000024 | 66427464 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,864,995 | 1,268.712524 | 66427464 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,630,541 | 0.030652 | 66427464 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,286,648 | 3.514376 | 66427464 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,223,387 | 1,268.834803 | 66427464 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,157,739 | 1.000033 | 66427464 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 1,873,720 | 43,036.358915 | 66427464 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 518 | 1,622,143 | 1,268.701765 | 66427464 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,462,921 | 0.853447 | 66427464 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2750 | 1,311,218 | 0.030689 | 66427464 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,196,683 | 1,141,986.578549 | 66427464 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,082,871 | 15.348575 | 66427464 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,040,789 | 89.704424 | 66427464 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | WETH/VVV | 10000 | 981,127 | 58.666815 | 66427464 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 972,852 | 0.045813 | 66427464 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 971,468 | 0.000000 | 66427464 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 953,344 | 1,271.445901 | 66427464 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 484 | 900,760 | 0.000024 | 66427464 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/cbBTC | 3000 | 839,241 | 0.000024 | 66427464 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | CLANKER/WETH | 10000 | 810,166 | 0.005690 | 66427464 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 775,476 | 0.000024 | 66427464 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 765,294 | 438.750017 | 66427464 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 711,342 | 14,315.207651 | 66427464 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 692,614 | 4,460.456089 | 66427464 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 669,415 | 30,495,078.846471 | 66427464 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 656,011 | 99.570981 | 66427464 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | XDP/USDC | 100 | 616,030 | 0.010827 | 66427464 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | DRB/WETH | 10000 | 603,088 | 0.000000 | 66427464 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 589,448 | 535,923.875169 | 66427464 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 577,011 | 21,973,146.755376 | 66427464 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 573,930 | 0.031254 | 66427464 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 561,608 | 1,271.401125 | 66427464 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 552,072 | 0.001705 | 66427464 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 533,869 | 0.077998 | 66427464 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4540 | 487,486 | 40.904355 | 66427464 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 428,352 | 0.810028 | 66427464 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 425,993 | 4,261,048.714320 | 66427464 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| pancakeswap_v3 | WETH/USDC | 500 | 419,734 | 1,268.793164 | 66427464 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | TIG/USDC | 10000 | 379,928 | 0.182090 | 66427464 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | WETH/USDC | 10000 | 377,416 | 1,272.833127 | 66427464 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| aerodrome | WETH/AERO | 10000 | 376,043 | 4,495.580679 | 66427464 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 374,036 | 0.019334 | 66427464 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 369,311 | 1,005.592785 | 66427464 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome_slipstream | WETH/BRETT | 4151 | 368,366 | 532,516.204685 | 66427464 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | USDC/MAI (stable) | 3000 | 339,640 | 1.391350 | 66427464 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/UNI | 10000 | 294,357 | 359.133335 | 66427464 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | AWE/USDC | 3000 | 293,668 | 0.035861 | 66427464 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 289,364 | 0.000007 | 66427464 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 288,605 | 1.687477 | 66427464 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/USDT | 100 | 284,483 | 1.007049 | 66427464 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | USDC/REPPO | 3000 | 265,301 | 158.468400 | 66427464 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| uniswap_v3 | WETH/DEGEN | 3000 | 263,343 | 2,457,067.430918 | 66427464 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 257,221 | 31.160352 | 66427464 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | WETH/SPX | 10000 | 255,884 | 6,032.926152 | 66427464 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,656 | 0.699655 | 66427464 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | WETH/VVV | 2892 | 247,630 | 58.291221 | 66427464 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 8462 ; routes examinées : 94097440 ; candidats optimisés : 58953 ; net attendu > 0 : 81 ; dernier cycle 1957.9 ms
- Rejets (moteur) : {'spread_below_threshold': 88716905, 'liquidity_below_min': 3662799, 'borrow_bound_too_small': 121561, 'negative_expected_net': 58872, 'unquotable': 9878, 'cycle_budget_exhausted': 2698}
- Enregistrements de la session : 5210 ; net attendu > 0 : 67 ; simulés (eth_call de la vraie tx) : 3 (ok 3, échec 0) ; étiquettes ghost N+1 : 0/3 positives
- Décisions : {'REJECTED': 5210} ; motifs de rejet : {'below_safety_margin': 53, 'negative_expected_net': 5143, 'p_lower_below_threshold': 58, 'reliability_not_demonstrated': 9, 'sim_below_estimate': 2, 'stale_data': 4}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66408024 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 211.166118 USDC | 0.073591 USDC | 0.000000 USDC | 0.004281 USDC | 0.069310 USDC (0.0638 €) | — | 3.28 | 0.170 (n=13) | REJECTED | reliability_not_demonstrated |
| 66408024 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.004713 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0637 €) | — | 3.39 | 0.170 (n=13) | REJECTED | reliability_not_demonstrated |
| 66408024 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.149917 WETH | 0.000053 WETH | 0.000000 WETH | 0.000003 WETH | 0.000050 WETH (0.0635 €) | 0.000032 WETH | 3.35 | 0.170 (n=13) | REJECTED | sim_below_estimate(34979879707731<53387092631820), reliability_not_demonstrated |
| 66408024 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.004881 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0621 €) | — | 3.20 | 0.170 (n=13) | REJECTED | reliability_not_demonstrated |
| 66408024 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 229.200497 USDC | 0.071573 USDC | 0.000000 USDC | 0.004281 USDC | 0.067292 USDC (0.0619 €) | — | 2.94 | 0.145 (n=53) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66408024 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.153947 WETH | 0.000052 WETH | 0.000000 WETH | 0.000003 WETH | 0.000049 WETH (0.0618 €) | 0.000029 WETH | 3.18 | 0.170 (n=13) | REJECTED | sim_below_estimate(32212766038114<52019738191759), reliability_not_demonstrated |
| 66408024 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.260632 WETH | 0.000049 WETH | 0.000000 WETH | 0.000002 WETH | 0.000046 WETH (0.0586 €) | — | 1.78 | 0.310 (n=23) | REJECTED | below_safety_margin(46345817564094<52126422002216), reliability_not_demonstrated |
| 66408024 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.008017 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0585 €) | — | 1.83 | 0.310 (n=23) | REJECTED | below_safety_margin(147<160), reliability_not_demonstrated |
| 66408024 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 109.017512 USDC | 0.047081 USDC | 0.000000 USDC | 0.004699 USDC | 0.042382 USDC (0.0390 €) | — | 3.89 | 0.237 (n=1354) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66408024 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.079372 WETH | 0.000034 WETH | 0.000000 WETH | 0.000003 WETH | 0.000031 WETH (0.0389 €) | 0.000024 WETH | 3.88 | 0.237 (n=1354) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66408024 | USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 113.438854 USDC | 0.043343 USDC | 0.000000 USDC | 0.004281 USDC | 0.039062 USDC (0.0359 €) | — | 3.44 | 0.237 (n=1354) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66408024 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH | 0.082472 WETH | 0.000031 WETH | 0.000000 WETH | 0.000003 WETH | 0.000028 WETH (0.0358 €) | — | 3.44 | 0.237 (n=1354) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66408024 | USDC→[pancakeswap_v3]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 86.895847 USDC | 0.038380 USDC | 0.000000 USDC | 0.004281 USDC | 0.034099 USDC (0.0314 €) | — | 3.92 | 0.237 (n=1354) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66408024 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→USDT→[uniswap_v3]→WETH | 0.063335 WETH | 0.000028 WETH | 0.000000 WETH | 0.000003 WETH | 0.000025 WETH (0.0313 €) | — | 3.91 | 0.237 (n=1354) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66408024 | USDC→[uniswap_v2]→WETH→[pancakeswap_v3]→USDC | 90.739671 USDC | 0.020400 USDC | 0.000000 USDC | 0.002781 USDC | 0.017619 USDC (0.0162 €) | — | 1.94 | 0.156 (n=2) | REJECTED | below_safety_margin(17619<18147), reliability_not_demonstrated |
| 66408024 | WETH→[pancakeswap_v3]→USDC→[uniswap_v2]→WETH | 0.066479 WETH | 0.000015 WETH | 0.000000 WETH | 0.000002 WETH | 0.000013 WETH (0.0162 €) | — | 1.92 | 0.156 (n=2) | REJECTED | below_safety_margin(12791152277259<13295708484462), reliability_not_demonstrated |
| 66408053 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002164 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0139 €) | — | 1.62 | 0.145 (n=53) | REJECTED | below_safety_margin(35<43), p_lower_below_threshold(0.14<0.75) |
| 66408053 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002164 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0139 €) | — | 1.62 | 0.145 (n=53) | REJECTED | below_safety_margin(35<43), p_lower_below_threshold(0.14<0.75) |
| 66408053 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.068578 WETH | 0.000014 WETH | 0.000000 WETH | 0.000003 WETH | 0.000011 WETH (0.0139 €) | — | 1.61 | 0.145 (n=53) | REJECTED | below_safety_margin(11024278074904<13715672086077), p_lower_below_threshold(0.14<0.75) |
| 66408053 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.068578 WETH | 0.000014 WETH | 0.000000 WETH | 0.000003 WETH | 0.000011 WETH (0.0139 €) | — | 1.61 | 0.145 (n=53) | REJECTED | below_safety_margin(11024278074904<13715672086077), p_lower_below_threshold(0.14<0.75) |
| 66408053 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 97.692735 USDC | 0.019654 USDC | 0.000000 USDC | 0.004515 USDC | 0.015139 USDC (0.0139 €) | — | 1.55 | 0.145 (n=53) | REJECTED | below_safety_margin(15139<19538), p_lower_below_threshold(0.14<0.75) |
| 66408053 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 97.692735 USDC | 0.019654 USDC | 0.000000 USDC | 0.004515 USDC | 0.015139 USDC (0.0139 €) | — | 1.55 | 0.145 (n=53) | REJECTED | below_safety_margin(15139<19538), p_lower_below_threshold(0.14<0.75) |
| 66408053 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002354 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0127 €) | — | 1.36 | 0.145 (n=53) | REJECTED | below_safety_margin(32<47), p_lower_below_threshold(0.14<0.75) |
| 66408053 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002354 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0127 €) | — | 1.36 | 0.145 (n=53) | REJECTED | below_safety_margin(32<47), p_lower_below_threshold(0.14<0.75) |
| 66408053 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 121.088433 USDC | 0.018338 USDC | 0.000000 USDC | 0.004515 USDC | 0.013823 USDC (0.0127 €) | — | 1.14 | 0.145 (n=53) | REJECTED | below_safety_margin(13823<24217), p_lower_below_threshold(0.14<0.75) |

## Fiabilité et décision
- Observations ghost : 9012 ; taux observé 0.243 ; borne inférieure crédible (0.9) 0.238 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.8% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
