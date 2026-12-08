# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-08T12:43:25+00:00 ; durée 268.99 min ; blocs 67636437 → 67717141 (7189 vus)

## Connexion
- Requêtes RPC : 171766 ; erreurs : 132 ; latence p50/p95 : 177.1/902.1 ms
- Rafraîchissements d'état : 7190 ; âge des données au dernier bloc : 3.28 s ; changements de frais LP observés (pools à frais dynamiques) : 9127
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 83934 ; cycles déclenchés par événement : 18976 ; avance médiane sur le rafraîchissement multicall : 161 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,456.19 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 228 jetons, 11724 routes
- Par DEX : uniswap_v3 112, aerodrome 153, aerodrome_slipstream 81, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 132 (rejetés 2) → 537 jetons ; pools candidats 3517 (énumérés 233, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1439.170083, 'cbBTC': 47566.694799, 'AERO': 0.314484}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,117,238 | 1,456.193376 | 67717131 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,494,919 | 0.030440 | 67717131 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,737,982 | 0.030431 | 67717131 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,223,722 | 62.986521 | 67717136 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,378,273 | 0.000021 | 67717131 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,141,551 | 1,454.032977 | 67717131 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,975,381 | 0.030450 | 67717131 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,516,138 | 0.999884 | 67717131 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,501,007 | 1,454.088749 | 67717135 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,321,930 | 3.199353 | 67717131 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,197,437 | 41,083.436046 | 67717131 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 146 | 1,843,567 | 1,453.942280 | 67717131 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,541,857 | 0.000021 | 67717131 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,365,292 | 1,152,010.012222 | 67717131 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,360,745 | 0.854543 | 67717131 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,347,726 | 0.030413 | 67717131 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,145,558 | 13.322208 | 67717131 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,097,306 | 0.000000 | 67717131 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,095,664 | 62.767317 | 67717131 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,055,403 | 0.043333 | 67717131 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,041,331 | 1,456.316049 | 67717131 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 472 | 1,037,081 | 0.000021 | 67717131 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome | USDC/SEND | 3000 | 1,033,743 | 90.931438 | 67717131 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 925,043 | 0.005642 | 67717131 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 885,460 | 420.491658 | 67717131 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 833,844 | 13,792.268489 | 67717131 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 763,170 | 4,653.237965 | 67717131 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 758,543 | 31,956,085.720531 | 67717131 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 710,315 | 0.000021 | 67717138 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 709,775 | 0.013839 | 67717142 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 693,932 | 497,134.964942 | 67717131 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 690,258 | 0.000000 | 67717131 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 659,328 | 22,087,671.399340 | 67717131 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 644,705 | 0.108417 | 67717131 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | USDC/NOCK | 3000 | 637,835 | 85.675157 | 67717131 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 627,103 | 0.001654 | 67717131 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 618,640 | 0.035025 | 67717131 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4950 | 581,491 | 33.344839 | 67717131 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 524,228 | 1,078.090141 | 67717131 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 492,014 | 0.801173 | 67717131 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 475,480 | 0.278558 | 67717131 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 469,957 | 4,618,533.162005 | 67717131 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 461,486 | 1,458.310361 | 67717136 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 440,916 | 0.024371 | 67717131 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 439,232 | 500,315.989936 | 67717131 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 431,312 | 1,453.969373 | 67717131 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 413,853 | 4,623.090802 | 67717131 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 364,412 | 367.355474 | 67717131 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 353,540 | 1.901239 | 67717131 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,686 | 1.349301 | 67717131 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 324,994 | 0.000007 | 67717131 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 320,390 | 1.002414 | 67717131 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 317,612 | 0.041947 | 67717131 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 305,202 | 5,568.384766 | 67717131 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 291,745 | 2,765,192.774695 | 67717131 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2721 | 280,961 | 63.009406 | 67717131 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,605 | 31.310120 | 67717131 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,583 | 0.002839 | 67717131 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67717131 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/USDC | 100 | 236,715 | 1,454.220979 | 67717142 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |

## Recherche d'opportunités
- Cycles : 26165 ; routes examinées : 306758460 ; candidats optimisés : 476535 ; net attendu > 0 : 241 ; dernier cycle 323.7 ms
- Rejets (moteur) : {'spread_below_threshold': 298531432, 'liquidity_below_min': 4857899, 'negative_expected_net': 476294, 'borrow_bound_too_small': 52416, 'unquotable': 51714, 'pool_quarantined': 18096, 'cycle_budget_exhausted': 10998}
- Enregistrements de la session : 263129 ; net attendu > 0 : 233 ; simulés (eth_call de la vraie tx) : 22 (ok 5, échec 17) ; étiquettes ghost N+1 : 11/19 positives
- Décisions : {'REJECTED': 263129} ; motifs de rejet : {'below_safety_margin': 143, 'negative_expected_net': 262896, 'p_lower_below_threshold': 231, 'reliability_not_demonstrated': 2, 'sim_below_estimate': 3, 'simulation_failed': 17, 'stale_data': 15}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67697726 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 28.542620 USDC | 0.041880 USDC | 0.000000 USDC | 0.004419 USDC | 0.037461 USDC (0.0345 €) | — | 13.12 | 0.186 (n=262) | REJECTED | stale_data(4766ms>4000.0), simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |
| 67697734 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 28.542620 USDC | 0.041880 USDC | 0.000000 USDC | 0.004419 USDC | 0.037461 USDC (0.0345 €) | — | 13.12 | 0.186 (n=262) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |
| 67697726 | cbBTC→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.000606 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0343 €) | — | 12.86 | 0.142 (n=176) | REJECTED | stale_data(4762ms>4000.0), p_lower_below_threshold(0.14<0.75) |
| 67697726 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.000618 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0343 €) | — | 12.63 | 0.186 (n=262) | REJECTED | stale_data(4769ms>4000.0), p_lower_below_threshold(0.19<0.75) |
| 67697734 | cbBTC→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.000606 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0343 €) | — | 12.86 | 0.142 (n=176) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 67697734 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.000618 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0343 €) | — | 12.63 | 0.186 (n=262) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 67697726 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→USDC | 29.022459 USDC | 0.041737 USDC | 0.000000 USDC | 0.004419 USDC | 0.037318 USDC (0.0343 €) | — | 12.86 | 0.142 (n=176) | REJECTED | stale_data(4758ms>4000.0), simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.14<0.75) |
| 67697734 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→USDC | 29.022459 USDC | 0.041737 USDC | 0.000000 USDC | 0.004419 USDC | 0.037318 USDC (0.0343 €) | — | 12.86 | 0.142 (n=176) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.14<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.210146 WETH | 0.000029 WETH | 0.000000 WETH | 0.000003 WETH | 0.000026 WETH (0.0343 €) | — | 1.23 | 0.292 (n=1762) | REJECTED | below_safety_margin(25868212394196<42029266671782), p_lower_below_threshold(0.29<0.75) |
| 67681286 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 298.346936 USDC | 0.041664 USDC | 0.000000 USDC | 0.004383 USDC | 0.037281 USDC (0.0343 €) | — | 1.25 | 0.292 (n=1762) | REJECTED | below_safety_margin(37281<59669), p_lower_below_threshold(0.29<0.75) |
| 67681286 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.005857 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0340 €) | — | 1.33 | 0.292 (n=1762) | REJECTED | below_safety_margin(78<117), p_lower_below_threshold(0.29<0.75) |
| 67697726 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 28.542620 USDC | 0.041280 USDC | 0.000000 USDC | 0.004419 USDC | 0.036861 USDC (0.0339 €) | — | 12.91 | 0.186 (n=262) | REJECTED | stale_data(4773ms>4000.0), simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |
| 67697734 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 28.542620 USDC | 0.041280 USDC | 0.000000 USDC | 0.004419 USDC | 0.036861 USDC (0.0339 €) | — | 12.91 | 0.186 (n=262) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |
| 67697726 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.000606 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0335 €) | — | 12.53 | 0.186 (n=262) | REJECTED | stale_data(4777ms>4000.0), p_lower_below_threshold(0.19<0.75) |
| 67697734 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.000606 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0335 €) | — | 12.53 | 0.186 (n=262) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 67697726 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[uniswap_v3]→USDC | 28.542620 USDC | 0.040028 USDC | 0.000000 USDC | 0.004419 USDC | 0.035609 USDC (0.0328 €) | — | 12.48 | 0.142 (n=176) | REJECTED | stale_data(4781ms>4000.0), p_lower_below_threshold(0.14<0.75) |
| 67697734 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[uniswap_v3]→USDC | 28.542620 USDC | 0.040028 USDC | 0.000000 USDC | 0.004419 USDC | 0.035609 USDC (0.0328 €) | — | 12.48 | 0.142 (n=176) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 67697726 | cbBTC→[uniswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.000606 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0326 €) | — | 12.20 | 0.142 (n=176) | REJECTED | stale_data(4784ms>4000.0), p_lower_below_threshold(0.14<0.75) |
| 67697734 | cbBTC→[uniswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.000606 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0326 €) | — | 12.20 | 0.142 (n=176) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.181475 WETH | 0.000025 WETH | 0.000000 WETH | 0.000003 WETH | 0.000022 WETH (0.0295 €) | — | 1.22 | 0.377 (n=686) | REJECTED | below_safety_margin(22208972638027<36294915198048), p_lower_below_threshold(0.38<0.75) |
| 67681286 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 258.518241 USDC | 0.036398 USDC | 0.000000 USDC | 0.004383 USDC | 0.032015 USDC (0.0295 €) | — | 1.24 | 0.377 (n=686) | REJECTED | below_safety_margin(32015<51703), p_lower_below_threshold(0.38<0.75) |
| 67681286 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.005632 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0292 €) | — | 1.19 | 0.377 (n=686) | REJECTED | below_safety_margin(67<112), p_lower_below_threshold(0.38<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→WETH | 0.201701 WETH | 0.000024 WETH | 0.000000 WETH | 0.000003 WETH | 0.000021 WETH (0.0282 €) | — | 1.05 | 0.377 (n=686) | REJECTED | below_safety_margin(21234105817761<40340269310043), p_lower_below_threshold(0.38<0.75) |
| 67681286 | USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 290.657193 USDC | 0.034889 USDC | 0.000000 USDC | 0.004383 USDC | 0.030506 USDC (0.0281 €) | — | 1.05 | 0.377 (n=686) | REJECTED | below_safety_margin(30506<58131), p_lower_below_threshold(0.38<0.75) |
| 67681286 | cbBTC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.005395 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0279 €) | — | 1.19 | 0.377 (n=686) | REJECTED | below_safety_margin(64<107), p_lower_below_threshold(0.38<0.75) |

## Fiabilité et décision
- Observations ghost : 9194 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
