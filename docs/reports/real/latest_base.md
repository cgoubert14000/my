# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-24T19:25:51+00:00 ; durée 243.53 min ; blocs 74676795 → 74749849 (27606 vus)

## Connexion
- Requêtes RPC : 208117 ; erreurs : 0 ; latence p50/p95 : 239.0/946.7 ms
- Rafraîchissements d'état : 27606 ; âge des données au dernier bloc : 6.34 s ; changements de frais LP observés (pools à frais dynamiques) : 10440
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 546 ; cycles déclenchés par événement : 173 ; avance médiane sur le rafraîchissement multicall : 157 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,540.12 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 220 jetons, 11474 routes
- Par DEX : uniswap_v3 119, aerodrome 147, aerodrome_slipstream 77, pancakeswap_v3 27, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3470 (énumérés 223, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1578.471671, 'cbBTC': 49356.497258, 'AERO': 0.395786}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,092,082 | 1,540.119908 | 74749863 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 24,750,109 | 0.031735 | 74749863 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,571,660 | 46.733657 | 74749863 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,530,158 | 0.031787 | 74749863 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,843,839 | 1,537.951902 | 74749863 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,330,679 | 0.000021 | 74749863 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,707,523 | 1,538.013783 | 74749863 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,614,615 | 0.031720 | 74749863 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,552,954 | 0.999526 | 74749863 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,430,058 | 2.537190 | 74749863 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,180,602 | 46,662.149288 | 74749863 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,836,912 | 1,538.005535 | 74749863 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,814,016 | 0.000021 | 74749863 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,356,701 | 0.865048 | 74749863 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,318,879 | 46.802245 | 74749863 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,314,215 | 0.031800 | 74749863 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,300,504 | 1,420,211.587682 | 74749863 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,282,278 | 0.030198 | 74749863 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,072,656 | 1,540.271805 | 74749863 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,070,991 | 15.814702 | 74749863 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,060,585 | 86.386955 | 74749863 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,047,706 | 0.000000 | 74749863 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 508 | 986,839 | 0.000021 | 74749863 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 982,986 | 0.005626 | 74749863 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 915,276 | 464.736182 | 74749863 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | DRB/WETH | 10000 | 874,689 | 0.000000 | 74749863 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/AERO | 3000 | 849,085 | 3,909.926118 | 74749863 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 830,400 | 14,630.213033 | 74749863 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 810,678 | 30,792,211.976088 | 74749863 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4505 | 802,763 | 22.757182 | 74749863 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 716,636 | 0.000021 | 74749863 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 697,845 | 574,377.513846 | 74749863 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 682,738 | 0.012997 | 74749863 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 675,707 | 22,374,426.092533 | 74749863 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 648,018 | 0.037733 | 74749863 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/MORPHO | 3000 | 644,864 | 1,011.388620 | 74749863 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 631,403 | 0.001629 | 74749863 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | TIG/USDC | 10000 | 595,532 | 0.433358 | 74749863 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | USDC/NOCK | 3000 | 589,618 | 100.260782 | 74749863 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 585,672 | 0.089824 | 74749863 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 521,409 | 0.797874 | 74749863 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 517,005 | 4,288,872.075813 | 74749863 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 510,882 | 1.001053 | 74749863 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | CRV/cbBTC | 3000 | 505,907 | 0.000003 | 74749863 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 475,579 | 0.027105 | 74749863 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 461,094 | 3,930.910839 | 74749863 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 432,587 | 573,176.549732 | 74749863 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 420,862 | 1,537.951872 | 74749863 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 400,930 | 351.157559 | 74749863 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 11 | 385,520 | 1.001102 | 74749863 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| uniswap_v3 | WETH/cbZEC | 10000 | 376,391 | 2.026978 | 74749863 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | WETH/USDC | 3000 | 369,547 | 1,541.946454 | 74749863 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 362,643 | 0.000008 | 74749863 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 321,368 | 0.325907 | 74749863 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | AWE/USDC | 3000 | 317,283 | 0.041860 | 74749863 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,385 | 1.351522 | 74749863 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | EURC/USDC | 500 | 293,371 | 1.071273 | 74749863 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | WETH/SPX | 10000 | 288,269 | 5,899.143081 | 74749863 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 286,141 | 3,250,301.012136 | 74749863 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 283,120 | 0.031727 | 74749863 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 27778 ; routes examinées : 318724772 ; candidats optimisés : 147531 ; net attendu > 0 : 119 ; dernier cycle 1754.0 ms
- Rejets (moteur) : {'spread_below_threshold': 309626510, 'liquidity_below_min': 4915943, 'negative_expected_net': 147412, 'borrow_bound_too_small': 34584, 'cycle_budget_exhausted': 3418}
- Enregistrements de la session : 17018 ; net attendu > 0 : 119 ; simulés (eth_call de la vraie tx) : 3 (ok 3, échec 0) ; étiquettes ghost N+1 : 3/3 positives
- Décisions : {'REJECTED': 17018} ; motifs de rejet : {'below_safety_margin': 66, 'negative_expected_net': 16899, 'p_lower_below_threshold': 103, 'reliability_not_demonstrated': 16}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 74684504 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.032593 WETH | 0.000025 WETH | 0.000000 WETH | 0.000003 WETH | 0.000022 WETH (0.0325 €) | 0.000022 WETH | 6.88 | 0.196 (n=363) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 74684504 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 51.076937 USDC | 0.039857 USDC | 0.000000 USDC | 0.004617 USDC | 0.035240 USDC (0.0324 €) | — | 6.90 | 0.196 (n=363) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 74684504 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.031358 WETH | 0.000023 WETH | 0.000000 WETH | 0.000003 WETH | 0.000020 WETH (0.0285 €) | 0.000020 WETH | 6.28 | 0.331 (n=266) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 74684504 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 49.236086 USDC | 0.035814 USDC | 0.000000 USDC | 0.004859 USDC | 0.030955 USDC (0.0285 €) | — | 6.29 | 0.331 (n=266) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 74684504 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.029100 WETH | 0.000021 WETH | 0.000000 WETH | 0.000003 WETH | 0.000018 WETH (0.0264 €) | 0.000018 WETH | 6.26 | 0.331 (n=266) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 74684504 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 45.581791 USDC | 0.033227 USDC | 0.000000 USDC | 0.004617 USDC | 0.028610 USDC (0.0263 €) | — | 6.28 | 0.331 (n=266) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 74684504 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.028708 WETH | 0.000019 WETH | 0.000000 WETH | 0.000003 WETH | 0.000016 WETH (0.0230 €) | — | 5.55 | 0.196 (n=363) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 74684504 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 45.047544 USDC | 0.029632 USDC | 0.000000 USDC | 0.004617 USDC | 0.025015 USDC (0.0230 €) | — | 5.55 | 0.196 (n=363) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 74684504 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[sushiswap_v3]→WETH | 0.024559 WETH | 0.000018 WETH | 0.000000 WETH | 0.000003 WETH | 0.000015 WETH (0.0213 €) | — | 6.00 | 0.196 (n=363) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 74684504 | USDC→[sushiswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 38.405949 USDC | 0.027777 USDC | 0.000000 USDC | 0.004617 USDC | 0.023160 USDC (0.0213 €) | — | 6.03 | 0.196 (n=363) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 74684504 | WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.023873 WETH | 0.000018 WETH | 0.000000 WETH | 0.000003 WETH | 0.000014 WETH (0.0207 €) | — | 5.99 | 0.356 (n=688) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 74684504 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC | 37.486419 USDC | 0.027557 USDC | 0.000000 USDC | 0.005079 USDC | 0.022478 USDC (0.0207 €) | — | 6.00 | 0.356 (n=688) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 74684504 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC | 35.846701 USDC | 0.024309 USDC | 0.000000 USDC | 0.005079 USDC | 0.019230 USDC (0.0177 €) | — | 5.36 | 0.244 (n=1410) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 74684504 | WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.023014 WETH | 0.000015 WETH | 0.000000 WETH | 0.000003 WETH | 0.000012 WETH (0.0175 €) | — | 5.25 | 0.244 (n=1410) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 74684504 | WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.021492 WETH | 0.000015 WETH | 0.000000 WETH | 0.000003 WETH | 0.000011 WETH (0.0165 €) | — | 5.31 | 0.244 (n=1410) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 74684504 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC | 33.663628 USDC | 0.023019 USDC | 0.000000 USDC | 0.005079 USDC | 0.017940 USDC (0.0165 €) | — | 5.33 | 0.244 (n=1410) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 74684504 | WETH→[aerodrome]→LCAP→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.016468 WETH | 0.000014 WETH | 0.000000 WETH | 0.000003 WETH | 0.000011 WETH (0.0162 €) | — | 6.78 | 0.196 (n=363) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 74684504 | USDC→[uniswap_v3]→WETH→[aerodrome]→LCAP→[aerodrome]→USDC | 25.627998 USDC | 0.021928 USDC | 0.000000 USDC | 0.004397 USDC | 0.017531 USDC (0.0161 €) | — | 6.84 | 0.196 (n=363) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 74684504 | WETH→[aerodrome]→LCAP→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.015611 WETH | 0.000012 WETH | 0.000000 WETH | 0.000003 WETH | 0.000010 WETH (0.0140 €) | — | 6.18 | 0.220 (n=152) | REJECTED | p_lower_below_threshold(0.22<0.75) |
| 74684504 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→LCAP→[aerodrome]→USDC | 24.373266 USDC | 0.019543 USDC | 0.000000 USDC | 0.004397 USDC | 0.015146 USDC (0.0139 €) | — | 6.21 | 0.220 (n=152) | REJECTED | p_lower_below_threshold(0.22<0.75) |
| 74684504 | WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.020762 WETH | 0.000013 WETH | 0.000000 WETH | 0.000003 WETH | 0.000009 WETH (0.0136 €) | — | 4.51 | 0.356 (n=688) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 74684504 | WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC→[sushiswap_v3]→WETH | 0.018822 WETH | 0.000013 WETH | 0.000000 WETH | 0.000003 WETH | 0.000009 WETH (0.0135 €) | — | 4.97 | 0.356 (n=688) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 74684504 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC | 32.343470 USDC | 0.019796 USDC | 0.000000 USDC | 0.005079 USDC | 0.014717 USDC (0.0135 €) | — | 4.55 | 0.356 (n=688) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 74684504 | USDC→[sushiswap_v3]→WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC | 29.355693 USDC | 0.019782 USDC | 0.000000 USDC | 0.005079 USDC | 0.014703 USDC (0.0135 €) | — | 5.01 | 0.356 (n=688) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 74684504 | WETH→[aerodrome]→LCAP→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.015091 WETH | 0.000012 WETH | 0.000000 WETH | 0.000003 WETH | 0.000009 WETH (0.0135 €) | — | 6.17 | 0.220 (n=152) | REJECTED | p_lower_below_threshold(0.22<0.75) |

## Fiabilité et décision
- Observations ghost : 9430 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
