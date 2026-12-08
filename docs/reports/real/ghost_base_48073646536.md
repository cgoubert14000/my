# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-08T17:24:32+00:00 ; durée 208.09 min ; blocs 67739033 → 67801443 (17459 vus)

## Connexion
- Requêtes RPC : 154329 ; erreurs : 158 ; latence p50/p95 : 276.7/995.9 ms
- Rafraîchissements d'état : 17459 ; âge des données au dernier bloc : 6.62 s ; changements de frais LP observés (pools à frais dynamiques) : 11170
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 39629 ; cycles déclenchés par événement : 12154 ; avance médiane sur le rafraîchissement multicall : 292 ms
- Gaz : base fee 0.005057 gwei ; prix ETH (pool le plus profond) : 1,411.56 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 229 jetons, 11730 routes
- Par DEX : uniswap_v3 113, aerodrome 155, aerodrome_slipstream 80, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3519 (énumérés 234, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1446.950278, 'cbBTC': 47707.199391, 'AERO': 0.309565}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,276,285 | 1,411.577391 | 67801461 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 18,959,325 | 0.030386 | 67801461 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,508,393 | 0.030423 | 67801461 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,058,791 | 62.450213 | 67801461 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,192,949 | 0.000021 | 67801461 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,990,963 | 1,415.262886 | 67801461 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,887,245 | 0.030374 | 67801461 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,441,904 | 1.000001 | 67801461 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,425,532 | 1,415.758205 | 67801461 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,271,690 | 3.324814 | 67801461 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,141,486 | 40,646.938412 | 67801461 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 324 | 1,790,607 | 1,415.392394 | 67801461 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,547,564 | 0.000022 | 67801461 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,546 | 0.855279 | 67801461 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,320,387 | 1,157,347.577977 | 67801461 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,303,473 | 0.030446 | 67801461 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,141,647 | 13.434659 | 67801461 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,067,034 | 62.907469 | 67801461 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,059,059 | 0.000000 | 67801461 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 1,039,976 | 0.044139 | 67801461 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,033,391 | 90.993397 | 67801461 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,025,289 | 1,411.507973 | 67801461 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,011,676 | 0.000021 | 67801461 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 898,916 | 0.005705 | 67801461 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 860,350 | 415.411977 | 67801461 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 813,033 | 13,666.862139 | 67801461 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 739,237 | 31,521,167.554685 | 67801461 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | WETH/AERO | 3000 | 734,860 | 4,704.007375 | 67801461 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | XDP/USDC | 100 | 692,988 | 0.013422 | 67801461 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 691,104 | 0.000021 | 67801461 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 671,436 | 499,619.289630 | 67801461 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 669,457 | 0.000000 | 67801461 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | USDC/SAPIEN | 5705 | 659,743 | 28.366382 | 67801461 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/TOSHI | 10000 | 640,301 | 22,018,091.653694 | 67801461 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 628,128 | 88.343797 | 67801461 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 619,712 | 0.035122 | 67801461 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 614,857 | 0.099004 | 67801461 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 611,949 | 0.001671 | 67801461 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 500,118 | 1,109.750050 | 67801461 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 476,932 | 0.801173 | 67801461 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 472,590 | 0.275190 | 67801461 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 456,980 | 4,589,757.897324 | 67801461 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 452,181 | 1,416.306612 | 67801461 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 442,347 | 0.024566 | 67801461 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 424,697 | 497,783.872114 | 67801461 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 420,994 | 1,415.256528 | 67801461 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 399,633 | 4,679.653237 | 67801461 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 353,711 | 366.737384 | 67801461 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 339,582 | 1.921592 | 67801461 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,686 | 1.349301 | 67801461 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 316,898 | 1.002266 | 67801461 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 313,710 | 0.040922 | 67801461 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 313,239 | 0.000006 | 67801461 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | WETH/SPX | 10000 | 295,847 | 5,568.384766 | 67801461 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 285,056 | 2,722,837.335384 | 67801461 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2745 | 273,374 | 62.445238 | 67801461 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,703 | 31.286221 | 67801461 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67801461 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,445 | 0.002813 | 67801461 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 229,507 | 0.030388 | 67801461 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 29612 ; routes examinées : 347348760 ; candidats optimisés : 454579 ; net attendu > 0 : 65 ; dernier cycle 1431.2 ms
- Rejets (moteur) : {'spread_below_threshold': 337708126, 'liquidity_below_min': 6111699, 'negative_expected_net': 454514, 'borrow_bound_too_small': 40535, 'cycle_budget_exhausted': 3345}
- Enregistrements de la session : 248820 ; net attendu > 0 : 65 ; simulés (eth_call de la vraie tx) : 6 (ok 6, échec 0) ; étiquettes ghost N+1 : 3/6 positives
- Décisions : {'REJECTED': 248820} ; motifs de rejet : {'below_safety_margin': 38, 'negative_expected_net': 248755, 'p_lower_below_threshold': 61, 'price_impact': 2, 'reliability_not_demonstrated': 4}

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
