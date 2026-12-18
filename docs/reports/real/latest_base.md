# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-18T05:36:19+00:00 ; durée 261.97 min ; blocs 71830395 → 71908990 (19138 vus)

## Connexion
- Requêtes RPC : 179140 ; erreurs : 375 ; latence p50/p95 : 237.8/1,211.6 ms
- Rafraîchissements d'état : 19138 ; âge des données au dernier bloc : 5.08 s ; changements de frais LP observés (pools à frais dynamiques) : 7346
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 24584 ; cycles déclenchés par événement : 7204 ; avance médiane sur le rafraîchissement multicall : 295 ms
- Gaz : base fee 0.005108 gwei ; prix ETH (pool le plus profond) : 1,427.33 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 224 jetons, 11534 routes
- Par DEX : uniswap_v3 116, aerodrome 149, aerodrome_slipstream 82, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 128 (rejetés 2) → 533 jetons ; pools candidats 3500 (énumérés 230, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1449.898538, 'cbBTC': 45185.288373, 'AERO': 0.35437}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,054,748 | 1,427.330696 | 71908990 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,918,747 | 0.031962 | 71908990 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,461,244 | 55.129232 | 71908990 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,769,114 | 0.031971 | 71908990 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,294,930 | 1,430.873437 | 71908990 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,997,702 | 0.000022 | 71908990 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,799,479 | 0.031970 | 71908990 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,462,478 | 1,430.821877 | 71908990 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,370,629 | 2.835399 | 71908990 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,348,803 | 0.999950 | 71908990 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,149,317 | 41,257.977056 | 71908990 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 410 | 1,744,415 | 1,430.782458 | 71908990 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,582,117 | 0.000022 | 71908990 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,324,008 | 1,176,888.094777 | 71908990 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,236,658 | 0.031961 | 71908990 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,230,257 | 55.132280 | 71908990 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,197,372 | 0.038467 | 71908990 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,084,044 | 0.868791 | 71908990 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | USDC/SEND | 3000 | 1,072,945 | 84.408107 | 71908990 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,045,685 | 16.843747 | 71908990 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,032,603 | 1,427.162576 | 71908990 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,001,138 | 0.000000 | 71908990 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 959,024 | 0.000022 | 71908990 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 948,973 | 0.005981 | 71908990 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 860,895 | 441.988689 | 71908990 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 780,633 | 13,835.192572 | 71908990 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 766,148 | 24.117254 | 71908990 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/AERO | 3000 | 763,029 | 4,037.638943 | 71908990 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 744,797 | 31,780,590.431232 | 71908990 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 714,844 | 0.000000 | 71908990 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 653,319 | 0.000022 | 71908990 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 646,015 | 576,319.627598 | 71908990 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 631,553 | 0.103620 | 71908990 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 625,884 | 22,508,932.448605 | 71908990 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 609,279 | 0.034169 | 71908990 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | CRV/cbBTC | 3000 | 603,302 | 0.000003 | 71908990 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | USDC/NOCK | 3000 | 601,456 | 96.352805 | 71908990 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/MORPHO | 3000 | 596,020 | 994.639519 | 71908990 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | XDP/USDC | 100 | 591,761 | 0.009835 | 71908990 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 581,955 | 0.001635 | 71908990 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | USDC/USDT | 100 | 500,635 | 1.001619 | 71908990 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | TIG/USDC | 10000 | 496,555 | 0.302107 | 71908990 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 482,874 | 0.799141 | 71908990 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 481,626 | 4,236,849.968747 | 71908990 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 474,527 | 0.027085 | 71908990 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 423,468 | 4,033.125560 | 71908990 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 402,689 | 1,430.699368 | 71908990 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 399,763 | 574,578.113388 | 71908990 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 11 | 371,042 | 1.001556 | 71908990 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 360,548 | 1,427.280560 | 71908990 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 351,952 | 360.529031 | 71908990 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 337,200 | 0.000008 | 71908990 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 332,729 | 2.193434 | 71908990 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 313,264 | 0.040806 | 71908990 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71908990 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 280,171 | 5,922.258777 | 71908990 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 274,936 | 2,902,290.689565 | 71908990 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 259,252 | 30.673939 | 71908990 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | WETH/VVV | 8409 | 258,008 | 55.220097 | 71908990 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | DOLA/USDC (stable) | 3000 | 250,803 | 0.691327 | 71908990 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 26341 ; routes examinées : 303817094 ; candidats optimisés : 433786 ; net attendu > 0 : 18 ; dernier cycle 1212.8 ms
- Rejets (moteur) : {'spread_below_threshold': 296281222, 'liquidity_below_min': 4738262, 'negative_expected_net': 433768, 'borrow_bound_too_small': 31271, 'cycle_budget_exhausted': 13974}
- Enregistrements de la session : 238537 ; net attendu > 0 : 18 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 238537} ; motifs de rejet : {'below_safety_margin': 18, 'negative_expected_net': 238519, 'p_lower_below_threshold': 18, 'stale_data': 6}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 71895599 | USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 19.148539 USDC | 0.006162 USDC | 0.000000 USDC | 0.004283 USDC | 0.001879 USDC (0.0017 €) | — | 0.98 | 0.294 (n=1777) | REJECTED | below_safety_margin(1879<3829), p_lower_below_threshold(0.29<0.75) |
| 71895600 | USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 19.148539 USDC | 0.006162 USDC | 0.000000 USDC | 0.004283 USDC | 0.001879 USDC (0.0017 €) | — | 0.98 | 0.294 (n=1777) | REJECTED | below_safety_margin(1879<3829), p_lower_below_threshold(0.29<0.75) |
| 71895601 | USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 19.148539 USDC | 0.006162 USDC | 0.000000 USDC | 0.004283 USDC | 0.001879 USDC (0.0017 €) | — | 0.98 | 0.294 (n=1777) | REJECTED | below_safety_margin(1879<3829), p_lower_below_threshold(0.29<0.75) |
| 71895599 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH | 0.013401 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0017 €) | — | 0.98 | 0.294 (n=1777) | REJECTED | below_safety_margin(1317977549894<2680249555570), p_lower_below_threshold(0.29<0.75) |
| 71895600 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH | 0.013401 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0017 €) | — | 0.98 | 0.294 (n=1777) | REJECTED | below_safety_margin(1317977549894<2680249555570), p_lower_below_threshold(0.29<0.75) |
| 71895601 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH | 0.013401 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0017 €) | — | 0.98 | 0.294 (n=1777) | REJECTED | below_safety_margin(1317977549894<2680249555570), p_lower_below_threshold(0.29<0.75) |
| 71895599 | USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 18.067944 USDC | 0.005651 USDC | 0.000000 USDC | 0.004283 USDC | 0.001368 USDC (0.0013 €) | — | 0.76 | 0.294 (n=1777) | REJECTED | below_safety_margin(1368<3613), p_lower_below_threshold(0.29<0.75) |
| 71895600 | USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 18.067944 USDC | 0.005651 USDC | 0.000000 USDC | 0.004283 USDC | 0.001368 USDC (0.0013 €) | — | 0.76 | 0.294 (n=1777) | REJECTED | below_safety_margin(1368<3613), p_lower_below_threshold(0.29<0.75) |
| 71895601 | USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 18.067944 USDC | 0.005651 USDC | 0.000000 USDC | 0.004283 USDC | 0.001368 USDC (0.0013 €) | — | 0.76 | 0.294 (n=1777) | REJECTED | below_safety_margin(1368<3613), p_lower_below_threshold(0.29<0.75) |
| 71895599 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH | 0.012564 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0013 €) | — | 0.76 | 0.294 (n=1777) | REJECTED | below_safety_margin(958848667587<2512758229225), p_lower_below_threshold(0.29<0.75) |
| 71895600 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH | 0.012564 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0013 €) | — | 0.76 | 0.294 (n=1777) | REJECTED | below_safety_margin(958848667587<2512758229225), p_lower_below_threshold(0.29<0.75) |
| 71895601 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH | 0.012564 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0013 €) | — | 0.76 | 0.294 (n=1777) | REJECTED | below_safety_margin(958848667587<2512758229225), p_lower_below_threshold(0.29<0.75) |
| 71851287 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 20.745419 USDC | 0.004779 USDC | 0.000000 USDC | 0.004179 USDC | 0.000600 USDC (0.0006 €) | — | 0.29 | 0.360 (n=177) | REJECTED | below_safety_margin(600<4149), stale_data(4578ms>4000.0), p_lower_below_threshold(0.36<0.75) |
| 71851287 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 20.745419 USDC | 0.004779 USDC | 0.000000 USDC | 0.004179 USDC | 0.000600 USDC (0.0006 €) | — | 0.29 | 0.360 (n=177) | REJECTED | below_safety_margin(600<4149), stale_data(5128ms>4000.0), p_lower_below_threshold(0.36<0.75) |
| 71851287 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.014176 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0005 €) | — | 0.26 | 0.360 (n=177) | REJECTED | below_safety_margin(363248345018<2835190579943), stale_data(4575ms>4000.0), p_lower_below_threshold(0.36<0.75) |
| 71851287 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.014176 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0005 €) | — | 0.26 | 0.360 (n=177) | REJECTED | below_safety_margin(363248345018<2835190579943), stale_data(5125ms>4000.0), p_lower_below_threshold(0.36<0.75) |
| 71851287 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC | 0.000406 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 0.25 | 0.360 (n=177) | REJECTED | below_safety_margin(1<8), stale_data(4581ms>4000.0), p_lower_below_threshold(0.36<0.75) |
| 71851287 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC | 0.000406 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 0.25 | 0.360 (n=177) | REJECTED | below_safety_margin(1<8), stale_data(5131ms>4000.0), p_lower_below_threshold(0.36<0.75) |

## Fiabilité et décision
- Observations ghost : 9337 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
