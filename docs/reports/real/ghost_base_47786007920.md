# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-07T14:39:18+00:00 ; durée 323.92 min ; blocs 67222721 → 67319897 (19503 vus)

## Connexion
- Requêtes RPC : 244596 ; erreurs : 375 ; latence p50/p95 : 195.8/901.7 ms
- Rafraîchissements d'état : 19504 ; âge des données au dernier bloc : 3.33 s ; changements de frais LP observés (pools à frais dynamiques) : 15231
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 31326 ; cycles déclenchés par événement : 7525 ; avance médiane sur le rafraîchissement multicall : 128 ms
- Gaz : base fee 0.013563 gwei ; prix ETH (pool le plus profond) : 1,448.94 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 231 jetons, 11618 routes
- Par DEX : uniswap_v3 110, aerodrome 156, aerodrome_slipstream 83, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 135 (rejetés 2) → 540 jetons ; pools candidats 3538 (énumérés 238, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1509.220582, 'cbBTC': 48639.99559, 'AERO': 0.336762}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,260,625 | 1,448.941652 | 67319897 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 18,780,818 | 0.031230 | 67319897 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,660,939 | 0.031243 | 67319897 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,257,812 | 61.817184 | 67319897 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 4,227,058 | 1,445.792953 | 67319897 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,025,808 | 0.000022 | 67319897 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,914,303 | 0.031237 | 67319897 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,496,897 | 1,446.133742 | 67319897 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,444,822 | 0.997331 | 67319897 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,366,144 | 3.126557 | 67319897 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,131,111 | 43,248.426019 | 67319897 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 123 | 1,842,076 | 1,445.986011 | 67319897 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,432,306 | 0.000022 | 67319897 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,357,945 | 0.853207 | 67319897 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,351,925 | 1,163,230.026468 | 67319897 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,324,562 | 0.031229 | 67319897 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,096,258 | 0.000000 | 67319897 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,093,086 | 14.980060 | 67319897 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,083,426 | 62.020353 | 67319897 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,057,992 | 0.042741 | 67319897 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,038,584 | 1,449.072261 | 67319897 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,035,122 | 90.689298 | 67319897 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 424 | 1,008,317 | 0.000022 | 67319897 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 909,814 | 0.005547 | 67319897 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 873,568 | 438.749263 | 67319897 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 803,177 | 14,062.993765 | 67319897 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 777,743 | 4,526.305264 | 67319897 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 758,213 | 31,299,817.593828 | 67319897 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 711,000 | 0.014137 | 67319897 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 692,736 | 492,732.219697 | 67319897 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 690,851 | 0.000022 | 67319897 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | DRB/WETH | 10000 | 683,041 | 0.000000 | 67319897 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 648,814 | 22,516,087.358030 | 67319897 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 618,036 | 0.001708 | 67319897 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 617,287 | 0.099833 | 67319897 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 599,284 | 0.033329 | 67319897 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4560 | 565,409 | 34.468752 | 67319897 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | USDC/NOCK | 3000 | 528,642 | 81.741238 | 67319897 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 497,990 | 0.305222 | 67319897 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 490,326 | 0.802267 | 67319897 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | WETH/MORPHO | 3000 | 476,845 | 1,203.762844 | 67319897 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 476,453 | 4,447,286.017813 | 67319897 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 472,131 | 1,449.685345 | 67319897 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | WETH/BRETT | 4043 | 439,057 | 495,387.429120 | 67319897 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 428,326 | 1,445.924745 | 67319897 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 424,669 | 4,498.238623 | 67319897 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 423,904 | 0.023051 | 67319897 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/UNI | 10000 | 359,265 | 372.774228 | 67319897 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 344,672 | 1.879631 | 67319897 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 327,513 | 1.386185 | 67319897 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 326,199 | 0.000007 | 67319897 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 309,382 | 0.039801 | 67319897 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 302,966 | 5,594.719145 | 67319897 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 290,134 | 2,786,777.841083 | 67319897 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2706 | 282,392 | 61.850625 | 67319897 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | USDC/USDT | 100 | 272,259 | 1.002395 | 67319897 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/TALNT | 3000 | 256,208 | 31.407038 | 67319897 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,663 | 0.002841 | 67319897 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,752 | 0.700507 | 67319897 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/ADS | 3000 | 235,298 | 5,218.497863 | 67319897 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |

## Recherche d'opportunités
- Cycles : 27028 ; routes examinées : 314011304 ; candidats optimisés : 233557 ; net attendu > 0 : 195 ; dernier cycle 172.0 ms
- Rejets (moteur) : {'spread_below_threshold': 304670574, 'liquidity_below_min': 4832099, 'unquotable': 581328, 'negative_expected_net': 233362, 'borrow_bound_too_small': 32246, 'cycle_budget_exhausted': 23472}
- Enregistrements de la session : 101493 ; net attendu > 0 : 195 ; simulés (eth_call de la vraie tx) : 23 (ok 20, échec 3) ; étiquettes ghost N+1 : 12/14 positives
- Décisions : {'REJECTED': 101493} ; motifs de rejet : {'below_safety_margin': 109, 'negative_expected_net': 101298, 'p_lower_below_threshold': 190, 'reliability_not_demonstrated': 5, 'simulation_failed': 3}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67294444 | cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.028535 cbBTC | 0.000008 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000008 cbBTC (0.3368 €) | — | 2.75 | 0.104 (n=129) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67294444 | USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→USDC | 1,328.073968 USDC | 0.373205 USDC | 0.000000 USDC | 0.008021 USDC | 0.365184 USDC (0.3360 €) | — | 2.75 | 0.104 (n=129) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67294444 | cbBTC→[uniswap_v3]→EURC→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.003413 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0450 €) | — | 3.08 | 0.354 (n=670) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67294444 | USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→EURC→[aerodrome_slipstream]→USDC | 158.818810 USDC | 0.059305 USDC | 0.000000 USDC | 0.010562 USDC | 0.048743 USDC (0.0448 €) | — | 3.07 | 0.354 (n=670) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67294444 | cbBTC→[aerodrome_slipstream]→AERO→[aerodrome]→USDC→[uniswap_v3]→cbBTC | 0.003927 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0433 €) | — | 2.57 | 0.281 (n=255) | REJECTED | p_lower_below_threshold(0.28<0.75) |
| 67294444 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→AERO→[aerodrome]→USDC | 192.532135 USDC | 0.056596 USDC | 0.000000 USDC | 0.009594 USDC | 0.047002 USDC (0.0432 €) | — | 2.44 | 0.281 (n=255) | REJECTED | p_lower_below_threshold(0.28<0.75) |
| 67294444 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 223.570169 USDC | 0.054229 USDC | 0.000000 USDC | 0.007514 USDC | 0.046715 USDC (0.0430 €) | — | 2.09 | 0.104 (n=129) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67294444 | cbBTC→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.004929 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0429 €) | — | 2.03 | 0.104 (n=129) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67294444 | cbBTC→[uniswap_v3]→EURC→[uniswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.003070 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0381 €) | — | 2.90 | 0.374 (n=682) | REJECTED | p_lower_below_threshold(0.37<0.75) |
| 67294444 | USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→EURC→[uniswap_v3]→USDC | 150.052150 USDC | 0.051418 USDC | 0.000000 USDC | 0.010055 USDC | 0.041363 USDC (0.0381 €) | — | 2.76 | 0.374 (n=682) | REJECTED | p_lower_below_threshold(0.37<0.75) |
| 67281980 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.104982 WETH | 0.000034 WETH | 0.000000 WETH | 0.000006 WETH | 0.000028 WETH (0.0375 €) | 0.000028 WETH | 2.65 | 0.119 (n=393) | REJECTED | p_lower_below_threshold(0.12<0.75) |
| 67281980 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 152.438712 USDC | 0.049923 USDC | 0.000000 USDC | 0.009285 USDC | 0.040638 USDC (0.0374 €) | 0.040638 USDC | 2.67 | 0.119 (n=393) | REJECTED | p_lower_below_threshold(0.12<0.75) |
| 67294444 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.003831 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0356 €) | — | 2.17 | 0.123 (n=395) | REJECTED | p_lower_below_threshold(0.12<0.75) |
| 67294444 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 188.844460 USDC | 0.045982 USDC | 0.000000 USDC | 0.007514 USDC | 0.038468 USDC (0.0354 €) | — | 2.04 | 0.123 (n=395) | REJECTED | p_lower_below_threshold(0.12<0.75) |
| 67294444 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.003731 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0313 €) | — | 1.96 | 0.123 (n=395) | REJECTED | below_safety_margin(73<74), p_lower_below_threshold(0.12<0.75) |
| 67294444 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 191.788376 USDC | 0.041477 USDC | 0.000000 USDC | 0.007514 USDC | 0.033963 USDC (0.0312 €) | — | 1.77 | 0.123 (n=395) | REJECTED | below_safety_margin(33963<38357), p_lower_below_threshold(0.12<0.75) |
| 67317407 | cbBTC→[uniswap_v3]→EURC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.001887 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0205 €) | — | 2.54 | 0.290 (n=1748) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 67317407 | USDC→[pancakeswap_v3]→cbBTC→[uniswap_v3]→EURC→[aerodrome_slipstream]→USDC | 87.635566 USDC | 0.027346 USDC | 0.000000 USDC | 0.005536 USDC | 0.021810 USDC (0.0201 €) | 0.021810 USDC | 2.49 | 0.290 (n=1748) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 67294444 | cbBTC→[aerodrome_slipstream]→AERO→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.000973 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0180 €) | — | 4.32 | 0.354 (n=670) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67294444 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→AERO→[aerodrome_slipstream]→USDC | 44.408651 USDC | 0.029327 USDC | 0.000000 USDC | 0.010055 USDC | 0.019272 USDC (0.0177 €) | — | 4.34 | 0.354 (n=670) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67246266 | WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.016845 WETH | 0.000015 WETH | 0.000000 WETH | 0.000004 WETH | 0.000011 WETH (0.0152 €) | — | 6.56 | 0.351 (n=667) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.35<0.75) |
| 67246266 | WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.016845 WETH | 0.000015 WETH | 0.000000 WETH | 0.000004 WETH | 0.000011 WETH (0.0151 €) | 0.000012 WETH | 6.55 | 0.351 (n=667) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67246266 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC | 24.887728 USDC | 0.022823 USDC | 0.000000 USDC | 0.006405 USDC | 0.016418 USDC (0.0151 €) | — | 6.60 | 0.351 (n=667) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67246266 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→TIG→[uniswap_v3]→USDC | 24.887728 USDC | 0.022823 USDC | 0.000000 USDC | 0.006414 USDC | 0.016409 USDC (0.0151 €) | — | 6.59 | 0.351 (n=667) | REJECTED | p_lower_below_threshold(0.35<0.75) |
| 67294444 | cbBTC→[pancakeswap_v3]→WETH→[sushiswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.001244 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0150 €) | — | 2.81 | 0.290 (n=1747) | REJECTED | p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9113 ; taux observé 0.248 ; borne inférieure crédible (0.9) 0.242 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.2% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ✅ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
