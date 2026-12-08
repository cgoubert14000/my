# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-08T17:36:54+00:00 ; durée 220.46 min ; blocs 67739033 → 67805168 (18469 vus)

## Connexion
- Requêtes RPC : 164091 ; erreurs : 225 ; latence p50/p95 : 227.8/914.8 ms
- Rafraîchissements d'état : 18469 ; âge des données au dernier bloc : 3.77 s ; changements de frais LP observés (pools à frais dynamiques) : 12115
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 41649 ; cycles déclenchés par événement : 12833 ; avance médiane sur le rafraîchissement multicall : 288 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,420.01 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 229 jetons, 11730 routes
- Par DEX : uniswap_v3 113, aerodrome 155, aerodrome_slipstream 80, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3519 (énumérés 234, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1446.950278, 'cbBTC': 47707.199391, 'AERO': 0.309565}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,690,385 | 1,420.011095 | 67805168 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,086,889 | 0.030349 | 67805168 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,558,519 | 0.030403 | 67805168 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,099,472 | 62.360403 | 67805168 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,214,199 | 0.000021 | 67805168 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,025,083 | 1,423.541119 | 67805168 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,906,630 | 0.030351 | 67805168 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,460,023 | 1.000001 | 67805168 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,437,517 | 1,423.102540 | 67805168 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,277,718 | 3.308281 | 67805168 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,154,654 | 40,634.027213 | 67805168 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 255 | 1,800,497 | 1,423.460637 | 67805168 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,556,261 | 0.000021 | 67805168 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,546 | 0.855279 | 67805168 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,328,295 | 1,157,347.577977 | 67805168 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,312,148 | 0.030391 | 67805168 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,143,610 | 13.378227 | 67805168 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,074,130 | 62.609345 | 67805168 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,065,400 | 0.000000 | 67805168 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 1,045,275 | 0.043839 | 67805168 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,033,391 | 90.993397 | 67805168 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,028,359 | 1,419.800039 | 67805168 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,018,303 | 0.000021 | 67805168 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 904,729 | 0.005708 | 67805168 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 865,308 | 415.943355 | 67805168 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 818,238 | 13,692.607797 | 67805168 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 738,846 | 4,702.787959 | 67805168 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 738,358 | 31,606,960.714919 | 67805168 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 695,759 | 0.000021 | 67805168 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 692,439 | 0.013405 | 67805168 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome_slipstream | USDC/SAPIEN | 4780 | 688,268 | 26.830204 | 67805168 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/BRETT | 10000 | 675,457 | 499,619.289630 | 67805168 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 658,452 | 0.000000 | 67805168 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 644,136 | 22,018,091.653694 | 67805168 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 628,048 | 88.366100 | 67805168 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 619,712 | 0.035122 | 67805168 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 616,429 | 0.001671 | 67805168 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 614,236 | 0.098771 | 67805168 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/MORPHO | 3000 | 501,268 | 1,116.215266 | 67805168 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 479,789 | 0.801173 | 67805168 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 469,390 | 0.271486 | 67805168 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 459,717 | 4,589,757.897324 | 67805168 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 453,533 | 1,421.930608 | 67805168 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 445,074 | 0.024784 | 67805168 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 427,240 | 497,764.158862 | 67805168 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 421,867 | 1,423.377744 | 67805168 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 401,892 | 4,679.653237 | 67805168 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 355,829 | 366.737384 | 67805168 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 341,616 | 1.921592 | 67805168 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,686 | 1.349301 | 67805168 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 327,908 | 1.002266 | 67805168 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 315,062 | 0.000006 | 67805168 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 313,954 | 0.040986 | 67805168 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 297,618 | 5,568.384766 | 67805168 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 286,763 | 2,722,837.335384 | 67805168 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2775 | 275,186 | 62.373903 | 67805168 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,703 | 31.286221 | 67805168 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67805168 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,445 | 0.002813 | 67805168 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 231,061 | 0.030348 | 67805168 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 31301 ; routes examinées : 367160730 ; candidats optimisés : 500148 ; net attendu > 0 : 138 ; dernier cycle 318.8 ms
- Rejets (moteur) : {'spread_below_threshold': 356965315, 'liquidity_below_min': 6470088, 'negative_expected_net': 500010, 'borrow_bound_too_small': 42764, 'cycle_budget_exhausted': 3364}
- Enregistrements de la session : 270977 ; net attendu > 0 : 138 ; simulés (eth_call de la vraie tx) : 7 (ok 7, échec 0) ; étiquettes ghost N+1 : 4/7 positives
- Décisions : {'REJECTED': 270977} ; motifs de rejet : {'below_safety_margin': 110, 'negative_expected_net': 270839, 'p_lower_below_threshold': 116, 'price_impact': 2, 'reliability_not_demonstrated': 22}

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
- Observations ghost : 9201 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
