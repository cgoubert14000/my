# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T13:01:26+00:00 ; durée 109.42 min ; blocs 66393684 → 66426525 (5190 vus)

## Connexion
- Requêtes RPC : 51428 ; erreurs : 0 ; latence p50/p95 : 491.2/1,516.0 ms
- Rafraîchissements d'état : 5190 ; âge des données au dernier bloc : 6.8 s ; changements de frais LP observés (pools à frais dynamiques) : 8618
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 18548 ; cycles déclenchés par événement : 3124 ; avance médiane sur le rafraîchissement multicall : 312 ms
- Gaz : base fee 0.022908 gwei ; prix ETH (pool le plus profond) : 1,273.32 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 371 pools, 226 jetons, 11120 routes
- Par DEX : uniswap_v3 107, aerodrome 154, aerodrome_slipstream 75, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3556 (énumérés 229, par paires 0), mesurés 374, sous le plancher de 10000.0 $ : 3 → gardés 371 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1396.051571, 'cbBTC': 43979.871466, 'AERO': 0.302309}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 64,767,230 | 1,273.317547 | 66426525 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,494,968 | 0.030832 | 66426525 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 5,641,549 | 58.782520 | 66426525 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,272,950 | 0.030887 | 66426525 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 3,902,311 | 1,274.915471 | 66426525 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,869,657 | 0.000024 | 66426525 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,625,272 | 0.030837 | 66426525 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,289,969 | 3.501484 | 66426525 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,229,910 | 1,275.792632 | 66426525 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,147,970 | 1.000033 | 66426525 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 1,875,636 | 43,119.268254 | 66426525 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 534 | 1,630,913 | 1,275.900655 | 66426525 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,462,921 | 0.853447 | 66426525 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2665 | 1,308,956 | 0.030874 | 66426525 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,199,060 | 1,141,986.578549 | 66426525 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,082,271 | 15.365930 | 66426525 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,040,789 | 89.704424 | 66426525 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | WETH/VVV | 10000 | 982,051 | 59.080606 | 66426525 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 972,813 | 0.000000 | 66426525 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 968,222 | 0.046113 | 66426525 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 954,278 | 1,273.517080 | 66426525 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 896,973 | 0.000024 | 66426525 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/cbBTC | 3000 | 835,660 | 0.000024 | 66426525 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | CLANKER/WETH | 10000 | 811,049 | 0.005684 | 66426525 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 765,995 | 441.561619 | 66426525 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 708,526 | 14,282.841380 | 66426525 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 694,485 | 4,468.964752 | 66426525 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 677,394 | 0.000024 | 66426525 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/doginme | 10000 | 670,496 | 30,526,303.998785 | 66426525 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 656,029 | 99.565325 | 66426525 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | XDP/USDC | 100 | 615,469 | 0.010808 | 66426525 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | DRB/WETH | 10000 | 603,824 | 0.000000 | 66426525 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 589,432 | 539,003.309744 | 66426525 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 575,904 | 22,119,709.991312 | 66426525 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 573,675 | 0.031234 | 66426525 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 562,165 | 1,273.120942 | 66426525 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 550,101 | 0.001708 | 66426525 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 532,806 | 0.078015 | 66426525 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4655 | 487,535 | 40.899456 | 66426525 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 429,349 | 0.809476 | 66426525 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 423,570 | 4,326,958.655099 | 66426525 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| pancakeswap_v3 | WETH/USDC | 500 | 419,475 | 1,275.666741 | 66426525 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | TIG/USDC | 10000 | 379,965 | 0.182127 | 66426525 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | WETH/USDC | 10000 | 378,126 | 1,272.833127 | 66426525 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| aerodrome | WETH/AERO | 10000 | 376,964 | 4,496.571373 | 66426525 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 373,096 | 0.019289 | 66426525 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 369,406 | 1,009.320735 | 66426525 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome_slipstream | WETH/BRETT | 4115 | 367,994 | 534,977.612895 | 66426525 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | USDC/MAI (stable) | 3000 | 339,640 | 1.391350 | 66426525 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 331,291 | 0.030833 | 66426525 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | AWE/USDC | 3000 | 293,668 | 0.035861 | 66426525 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | WETH/UNI | 10000 | 293,084 | 362.250669 | 66426525 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 289,368 | 0.000007 | 66426525 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 289,101 | 1.689133 | 66426525 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/USDT | 100 | 284,766 | 1.006134 | 66426525 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | USDC/REPPO | 3000 | 265,301 | 158.468400 | 66426525 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| uniswap_v3 | WETH/DEGEN | 3000 | 263,051 | 2,472,413.387632 | 66426525 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 257,221 | 31.160352 | 66426525 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | WETH/SPX | 10000 | 256,393 | 6,032.926152 | 66426525 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,656 | 0.699655 | 66426525 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 8313 ; routes examinées : 92440560 ; candidats optimisés : 57861 ; net attendu > 0 : 81 ; dernier cycle 1957.9 ms
- Rejets (moteur) : {'spread_below_threshold': 87227392, 'liquidity_below_min': 3570383, 'borrow_bound_too_small': 121412, 'negative_expected_net': 57780, 'unquotable': 9878, 'cycle_budget_exhausted': 2698}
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
