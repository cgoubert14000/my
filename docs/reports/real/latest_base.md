# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-07T14:45:24+00:00 ; durée 330.01 min ; blocs 67222721 → 67321725 (19598 vus)

## Connexion
- Requêtes RPC : 248307 ; erreurs : 375 ; latence p50/p95 : 192.5/875.4 ms
- Rafraîchissements d'état : 19599 ; âge des données au dernier bloc : 3.35 s ; changements de frais LP observés (pools à frais dynamiques) : 15575
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 31326 ; cycles déclenchés par événement : 7525 ; avance médiane sur le rafraîchissement multicall : 128 ms
- Gaz : base fee 0.016847 gwei ; prix ETH (pool le plus profond) : 1,453.04 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 231 jetons, 11618 routes
- Par DEX : uniswap_v3 110, aerodrome 156, aerodrome_slipstream 83, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 135 (rejetés 2) → 540 jetons ; pools candidats 3538 (énumérés 238, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1509.220582, 'cbBTC': 48639.99559, 'AERO': 0.336762}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,422,303 | 1,453.038803 | 67321725 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 18,846,302 | 0.031206 | 67321725 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,694,805 | 0.031243 | 67321725 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,271,095 | 61.904185 | 67321725 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 4,232,637 | 1,456.578895 | 67321725 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,036,146 | 0.000021 | 67321725 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,924,075 | 0.031204 | 67321725 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,503,331 | 1,456.306255 | 67321725 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,453,572 | 0.997331 | 67321725 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,366,144 | 3.126557 | 67321725 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,136,429 | 43,277.097178 | 67321725 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 425 | 1,846,830 | 1,456.758396 | 67321725 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,436,375 | 0.000021 | 67321725 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,357,945 | 0.853207 | 67321725 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,355,748 | 1,163,230.026468 | 67321725 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,328,885 | 0.031229 | 67321725 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,099,358 | 0.000000 | 67321725 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,094,977 | 14.913872 | 67321725 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,085,917 | 62.020353 | 67321725 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,058,965 | 0.042609 | 67321725 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,040,054 | 1,453.493428 | 67321725 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,035,122 | 90.689298 | 67321725 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,011,521 | 0.000021 | 67321725 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 912,386 | 0.005547 | 67321725 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 876,150 | 438.481535 | 67321725 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 806,008 | 14,059.407930 | 67321725 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 778,175 | 4,530.592849 | 67321725 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 756,929 | 31,696,965.113292 | 67321725 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 708,475 | 0.014041 | 67321725 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 694,695 | 492,732.219697 | 67321725 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 693,170 | 0.000021 | 67321725 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | DRB/WETH | 10000 | 685,377 | 0.000000 | 67321725 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 650,193 | 22,543,202.273557 | 67321725 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 621,402 | 0.101098 | 67321725 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 621,303 | 0.001714 | 67321725 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 599,539 | 0.033351 | 67321725 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4735 | 568,829 | 34.207650 | 67321725 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | USDC/NOCK | 3000 | 528,901 | 81.661339 | 67321725 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 498,042 | 0.305284 | 67321725 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 491,713 | 0.802267 | 67321725 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 477,781 | 4,447,653.757988 | 67321725 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 476,213 | 1,209.613598 | 67321725 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/USDC | 3000 | 472,798 | 1,453.082494 | 67321725 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | WETH/BRETT | 4049 | 440,299 | 495,212.972543 | 67321725 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 429,420 | 1,456.576124 | 67321725 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 425,271 | 4,498.238623 | 67321725 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 425,267 | 0.023156 | 67321725 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/UNI | 10000 | 360,281 | 372.774228 | 67321725 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 345,458 | 1.879631 | 67321725 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 327,513 | 1.386185 | 67321725 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 326,638 | 0.000007 | 67321725 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 309,549 | 0.039844 | 67321725 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 303,823 | 5,594.719145 | 67321725 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 290,499 | 2,795,367.044134 | 67321725 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2724 | 283,041 | 61.957578 | 67321725 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | USDC/USDT | 100 | 272,120 | 1.002395 | 67321725 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/TALNT | 3000 | 256,208 | 31.407038 | 67321725 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,663 | 0.002841 | 67321725 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,752 | 0.700507 | 67321725 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/ADS | 3000 | 235,964 | 5,218.497863 | 67321725 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |

## Recherche d'opportunités
- Cycles : 27123 ; routes examinées : 315115014 ; candidats optimisés : 239556 ; net attendu > 0 : 230 ; dernier cycle 545.1 ms
- Rejets (moteur) : {'spread_below_threshold': 305733923, 'liquidity_below_min': 4855739, 'unquotable': 583418, 'negative_expected_net': 239326, 'borrow_bound_too_small': 32621, 'cycle_budget_exhausted': 23596}
- Enregistrements de la session : 106851 ; net attendu > 0 : 230 ; simulés (eth_call de la vraie tx) : 27 (ok 24, échec 3) ; étiquettes ghost N+1 : 16/18 positives
- Décisions : {'REJECTED': 106851} ; motifs de rejet : {'below_safety_margin': 139, 'negative_expected_net': 106621, 'p_lower_below_threshold': 222, 'reliability_not_demonstrated': 8, 'simulation_failed': 3}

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
- Observations ghost : 9117 ; taux observé 0.248 ; borne inférieure crédible (0.9) 0.243 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.3% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ✅ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
