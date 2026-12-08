# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-08T17:03:00+00:00 ; durée 186.56 min ; blocs 67739033 → 67794995 (15685 vus)

## Connexion
- Requêtes RPC : 138207 ; erreurs : 138 ; latence p50/p95 : 359.5/982.2 ms
- Rafraîchissements d'état : 15685 ; âge des données au dernier bloc : 5.04 s ; changements de frais LP observés (pools à frais dynamiques) : 10046
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 36642 ; cycles déclenchés par événement : 10984 ; avance médiane sur le rafraîchissement multicall : 285 ms
- Gaz : base fee 0.005003 gwei ; prix ETH (pool le plus profond) : 1,410.59 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 229 jetons, 11730 routes
- Par DEX : uniswap_v3 113, aerodrome 155, aerodrome_slipstream 80, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3519 (énumérés 234, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1446.950278, 'cbBTC': 47707.199391, 'AERO': 0.309565}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,227,632 | 1,410.589262 | 67795012 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 18,927,026 | 0.030445 | 67795012 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,497,046 | 0.030423 | 67795012 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,041,452 | 62.723226 | 67795012 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,183,938 | 0.000022 | 67795012 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,007,015 | 1,411.567484 | 67795012 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,882,639 | 0.030437 | 67795012 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,435,964 | 1.000001 | 67795012 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,423,619 | 1,410.912502 | 67795012 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,268,895 | 3.334060 | 67795012 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,138,466 | 40,705.956041 | 67795012 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 185 | 1,790,401 | 1,411.201075 | 67795012 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,544,704 | 0.000022 | 67795012 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,546 | 0.855279 | 67795012 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,319,335 | 1,157,604.375078 | 67795012 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,301,519 | 0.030446 | 67795012 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,138,243 | 13.533562 | 67795012 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,064,474 | 63.005401 | 67795012 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,063,541 | 0.000000 | 67795012 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 1,036,407 | 0.044470 | 67795012 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,033,391 | 90.993397 | 67795012 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,024,937 | 1,410.862296 | 67795012 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 580 | 1,009,489 | 0.000022 | 67795012 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 898,299 | 0.005705 | 67795012 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 859,801 | 415.299239 | 67795012 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 811,668 | 13,651.594558 | 67795012 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 736,844 | 31,680,287.785403 | 67795012 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | WETH/AERO | 3000 | 733,284 | 4,703.459062 | 67795012 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | XDP/USDC | 100 | 694,793 | 0.013493 | 67795012 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 689,521 | 0.000022 | 67795012 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 670,975 | 499,619.289630 | 67795012 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 669,047 | 0.000000 | 67795012 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 639,864 | 22,018,091.653694 | 67795012 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 628,014 | 88.375643 | 67795012 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| aerodrome_slipstream | USDC/SAPIEN | 5160 | 620,087 | 30.766716 | 67795012 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | QUID/USDC | 100 | 619,678 | 0.035119 | 67795012 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 618,943 | 0.100209 | 67795012 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 610,597 | 0.001672 | 67795012 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 501,854 | 1,102.285327 | 67795012 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 476,605 | 0.801173 | 67795012 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 472,619 | 0.275224 | 67795012 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 456,637 | 4,590,355.758565 | 67795012 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 452,026 | 1,413.350840 | 67795012 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 440,710 | 0.024436 | 67795012 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4046 | 424,406 | 497,783.872114 | 67795012 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 420,727 | 1,411.509036 | 67795012 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 399,006 | 4,679.653237 | 67795012 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 353,469 | 366.737384 | 67795012 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 339,139 | 1.921592 | 67795012 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,686 | 1.349301 | 67795012 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 326,982 | 1.002266 | 67795012 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 313,710 | 0.040922 | 67795012 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 312,465 | 0.000006 | 67795012 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | WETH/SPX | 10000 | 295,644 | 5,568.384766 | 67795012 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 284,840 | 2,722,845.245200 | 67795012 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2700 | 272,695 | 62.761950 | 67795012 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,701 | 31.286652 | 67795012 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67795012 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,445 | 0.002813 | 67795012 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 229,127 | 0.030446 | 67795012 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 26668 ; routes examinées : 312815640 ; candidats optimisés : 418216 ; net attendu > 0 : 53 ; dernier cycle 1620.0 ms
- Rejets (moteur) : {'spread_below_threshold': 304167346, 'liquidity_below_min': 5407856, 'negative_expected_net': 418163, 'borrow_bound_too_small': 35106, 'cycle_budget_exhausted': 3028}
- Enregistrements de la session : 225750 ; net attendu > 0 : 53 ; simulés (eth_call de la vraie tx) : 6 (ok 6, échec 0) ; étiquettes ghost N+1 : 3/6 positives
- Décisions : {'REJECTED': 225750} ; motifs de rejet : {'below_safety_margin': 26, 'negative_expected_net': 225697, 'p_lower_below_threshold': 49, 'price_impact': 2, 'reliability_not_demonstrated': 4}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67786424 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 56.656653 USDC | 0.405026 USDC | 0.000000 USDC | 0.004393 USDC | 0.400633 USDC (0.3686 €) | — | 70.71 | 0.183 (n=56) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 67786424 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.040093 WETH | 0.000287 WETH | 0.000000 WETH | 0.000003 WETH | 0.000284 WETH (0.3684 €) | 0.000284 WETH | 70.76 | 0.183 (n=56) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 67786424 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 56.450998 USDC | 0.403371 USDC | 0.000000 USDC | 0.004393 USDC | 0.398978 USDC (0.3671 €) | — | 70.68 | 0.097 (n=53) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67786424 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.040052 WETH | 0.000286 WETH | 0.000000 WETH | 0.000003 WETH | 0.000283 WETH (0.3668 €) | 0.000283 WETH | 70.54 | 0.097 (n=53) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67786424 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 56.062885 USDC | 0.401111 USDC | 0.000000 USDC | 0.004393 USDC | 0.396718 USDC (0.3650 €) | — | 70.76 | 0.183 (n=56) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 67786424 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.039777 WETH | 0.000284 WETH | 0.000000 WETH | 0.000003 WETH | 0.000281 WETH (0.3648 €) | 0.000281 WETH | 70.63 | 0.183 (n=56) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 67786424 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 56.307232 USDC | 0.399430 USDC | 0.000000 USDC | 0.004393 USDC | 0.395037 USDC (0.3634 €) | — | 70.16 | 0.097 (n=53) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67786424 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.039873 WETH | 0.000283 WETH | 0.000000 WETH | 0.000003 WETH | 0.000280 WETH (0.3632 €) | — | 70.16 | 0.097 (n=53) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67786424 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 55.904171 USDC | 0.398757 USDC | 0.000000 USDC | 0.004393 USDC | 0.394364 USDC (0.3628 €) | — | 70.54 | 0.097 (n=53) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67786424 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.039636 WETH | 0.000282 WETH | 0.000000 WETH | 0.000003 WETH | 0.000279 WETH (0.3627 €) | — | 70.46 | 0.097 (n=53) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67786424 | WETH→[sushiswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.037814 WETH | 0.000271 WETH | 0.000000 WETH | 0.000003 WETH | 0.000268 WETH (0.3476 €) | — | 70.80 | 0.097 (n=53) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67786424 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[sushiswap_v3]→USDC | 53.319517 USDC | 0.382185 USDC | 0.000000 USDC | 0.004393 USDC | 0.377792 USDC (0.3476 €) | — | 70.85 | 0.097 (n=53) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67786424 | WETH→[aerodrome]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.032897 WETH | 0.000261 WETH | 0.000000 WETH | 0.000003 WETH | 0.000258 WETH (0.3353 €) | — | 78.50 | 0.010 (n=29) | REJECTED | reliability_not_demonstrated |
| 67786424 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[aerodrome]→USDC | 46.423913 USDC | 0.368629 USDC | 0.000000 USDC | 0.004198 USDC | 0.364431 USDC (0.3353 €) | — | 78.50 | 0.010 (n=29) | REJECTED | reliability_not_demonstrated |
| 67786424 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.029944 WETH | 0.000159 WETH | 0.000000 WETH | 0.000003 WETH | 0.000156 WETH (0.2024 €) | — | 52.06 | 0.097 (n=53) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67786424 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 42.110198 USDC | 0.223745 USDC | 0.000000 USDC | 0.004393 USDC | 0.219352 USDC (0.2018 €) | — | 52.09 | 0.097 (n=53) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67786424 | WETH→[uniswap_v2]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.029448 WETH | 0.000156 WETH | 0.000000 WETH | 0.000003 WETH | 0.000153 WETH (0.1987 €) | — | 51.97 | 0.006 (n=1) | REJECTED | reliability_not_demonstrated |
| 67786424 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v2]→USDC | 41.364613 USDC | 0.219259 USDC | 0.000000 USDC | 0.003954 USDC | 0.215305 USDC (0.1981 €) | — | 52.05 | 0.006 (n=1) | REJECTED | reliability_not_demonstrated |
| 67786424 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.018731 WETH | 0.000139 WETH | 0.000000 WETH | 0.000003 WETH | 0.000135 WETH (0.1759 €) | — | 72.33 | 0.097 (n=53) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67786424 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 26.237957 USDC | 0.194262 USDC | 0.000000 USDC | 0.004393 USDC | 0.189869 USDC (0.1747 €) | — | 72.36 | 0.097 (n=53) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67765568 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.145188 WETH | 0.000051 WETH | 0.000000 WETH | 0.000002 WETH | 0.000049 WETH (0.0636 €) | 0.000049 WETH | 3.35 | 0.080 (n=533) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 67765568 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 205.396314 USDC | 0.072469 USDC | 0.000000 USDC | 0.003524 USDC | 0.068945 USDC (0.0634 €) | 0.068945 USDC | 3.36 | 0.080 (n=533) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 67765568 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.068815 WETH | 0.000018 WETH | 0.000000 WETH | 0.000003 WETH | 0.000015 WETH (0.0190 €) | 0.000015 WETH | 2.11 | 0.293 (n=1765) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 67765568 | cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.001982 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0189 €) | — | 2.22 | 0.293 (n=1765) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 67765568 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 92.584707 USDC | 0.025167 USDC | 0.000000 USDC | 0.004713 USDC | 0.020454 USDC (0.0188 €) | — | 2.21 | 0.293 (n=1765) | REJECTED | p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9200 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
