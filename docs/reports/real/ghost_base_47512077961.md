# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T13:10:36+00:00 ; durée 118.58 min ; blocs 66393684 → 66429246 (5619 vus)

## Connexion
- Requêtes RPC : 55234 ; erreurs : 0 ; latence p50/p95 : 543.9/2,225.8 ms
- Rafraîchissements d'état : 5619 ; âge des données au dernier bloc : 12.76 s ; changements de frais LP observés (pools à frais dynamiques) : 9561
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 18548 ; cycles déclenchés par événement : 3124 ; avance médiane sur le rafraîchissement multicall : 312 ms
- Gaz : base fee 0.031900 gwei ; prix ETH (pool le plus profond) : 1,236.93 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 371 pools, 226 jetons, 11120 routes
- Par DEX : uniswap_v3 107, aerodrome 154, aerodrome_slipstream 75, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3556 (énumérés 229, par paires 0), mesurés 374, sous le plancher de 10000.0 $ : 3 → gardés 371 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1396.051571, 'cbBTC': 43979.871466, 'AERO': 0.302309}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 62,944,489 | 1,238.905446 | 66429278 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,018,028 | 0.030680 | 66429278 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 5,503,832 | 58.268831 | 66429278 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,137,088 | 0.030703 | 66429278 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,789,780 | 0.000025 | 66429278 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,765,435 | 1,241.790864 | 66429278 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,558,378 | 0.030690 | 66429278 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,263,927 | 3.579435 | 66429278 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,168,511 | 1,241.933034 | 66429278 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,095,968 | 1.000035 | 66429278 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 1,830,364 | 42,727.624194 | 66429278 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 1487 | 1,579,765 | 1,239.273404 | 66429278 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,464,585 | 0.853447 | 66429278 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2565 | 1,275,377 | 0.030622 | 66429278 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,164,792 | 1,141,986.578549 | 66429278 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,077,702 | 15.538156 | 66429278 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,040,697 | 89.720333 | 66429278 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | WETH/VVV | 10000 | 955,185 | 57.972627 | 66429278 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 954,480 | 0.047091 | 66429278 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 944,794 | 0.000000 | 66429278 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 940,778 | 1,238.742947 | 66429278 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 877,290 | 0.000025 | 66429278 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/cbBTC | 3000 | 815,577 | 0.000025 | 66429278 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | CLANKER/WETH | 10000 | 790,666 | 0.005708 | 66429278 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 754,080 | 0.000025 | 66429278 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 745,141 | 438.650559 | 66429278 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 692,238 | 14,301.989085 | 66429278 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 677,953 | 4,420.918772 | 66429278 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome | USDC/NOCK | 3000 | 655,114 | 99.843803 | 66429278 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/doginme | 10000 | 654,846 | 30,245,623.738382 | 66429278 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 616,418 | 0.010834 | 66429278 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | DRB/WETH | 10000 | 586,892 | 0.000000 | 66429278 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 573,740 | 535,923.875169 | 66429278 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | QUID/USDC | 100 | 573,090 | 0.031101 | 66429278 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 569,002 | 21,489,482.873143 | 66429278 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | WETH/USDC | 3000 | 554,076 | 1,234.501740 | 66429278 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 535,736 | 0.001696 | 66429278 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 531,793 | 0.077748 | 66429278 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4630 | 486,307 | 41.043129 | 66429278 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 416,831 | 0.808351 | 66429278 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 410,478 | 4,348,077.428219 | 66429278 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| pancakeswap_v3 | WETH/USDC | 500 | 408,915 | 1,240.623617 | 66429278 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | TIG/USDC | 10000 | 378,411 | 0.180640 | 66429278 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 371,443 | 0.019167 | 66429278 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/USDC | 10000 | 367,922 | 1,243.885733 | 66429278 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| aerodrome | WETH/AERO | 10000 | 367,310 | 4,443.053571 | 66429278 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/MORPHO | 3000 | 360,883 | 996.745500 | 66429278 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 358,549 | 532,516.204685 | 66429278 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | USDC/MAI (stable) | 3000 | 339,640 | 1.391350 | 66429278 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 293,608 | 0.035846 | 66429278 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | WETH/UNI | 10000 | 286,819 | 358.423028 | 66429278 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | USDC/USDT | 100 | 283,419 | 1.013803 | 66429278 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 282,771 | 0.000007 | 66429278 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 282,514 | 1.656727 | 66429278 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/REPPO | 3000 | 262,578 | 160.635098 | 66429278 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| uniswap_v3 | WETH/DEGEN | 3000 | 258,023 | 2,424,696.192936 | 66429278 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 257,221 | 31.160352 | 66429278 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,656 | 0.699655 | 66429278 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome | WETH/SPX | 10000 | 250,354 | 5,970.999906 | 66429278 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | SPS/USDC | 3000 | 246,975 | 0.002693 | 66429278 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 8742 ; routes examinées : 97211040 ; candidats optimisés : 60635 ; net attendu > 0 : 321 ; dernier cycle 2832.2 ms
- Rejets (moteur) : {'spread_below_threshold': 91484086, 'liquidity_below_min': 3843161, 'borrow_bound_too_small': 121849, 'negative_expected_net': 60314, 'unquotable': 9878, 'cycle_budget_exhausted': 3551}
- Enregistrements de la session : 5211 ; net attendu > 0 : 67 ; simulés (eth_call de la vraie tx) : 3 (ok 3, échec 0) ; étiquettes ghost N+1 : 0/3 positives
- Décisions : {'REJECTED': 5211} ; motifs de rejet : {'below_safety_margin': 53, 'negative_expected_net': 5144, 'p_lower_below_threshold': 58, 'reliability_not_demonstrated': 9, 'sim_below_estimate': 2, 'stale_data': 4}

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
