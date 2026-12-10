# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-10T01:54:52+00:00 ; durée 70.06 min ; blocs 68365533 → 68386537 (4102 vus)

## Connexion
- Requêtes RPC : 39397 ; erreurs : 0 ; latence p50/p95 : 558.6/1,674.5 ms
- Rafraîchissements d'état : 4102 ; âge des données au dernier bloc : 9.34 s ; changements de frais LP observés (pools à frais dynamiques) : 2558
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 6344 ; cycles déclenchés par événement : 2281 ; avance médiane sur le rafraîchissement multicall : 283 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,471.70 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 388 pools, 231 jetons, 11514 routes
- Par DEX : uniswap_v3 116, aerodrome 155, aerodrome_slipstream 80, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3513 (énumérés 234, par paires 0), mesurés 390, sous le plancher de 10000.0 $ : 2 → gardés 388 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1501.54978, 'cbBTC': 49949.866971, 'AERO': 0.341123}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,941,004 | 1,471.697591 | 68386568 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,047,354 | 0.030097 | 68386568 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,450,270 | 59.890607 | 68386568 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,182,006 | 0.030036 | 68386568 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,252,962 | 1,471.348658 | 68386568 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,148,469 | 0.000020 | 68386568 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,998,264 | 0.030107 | 68386568 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,574,288 | 0.997753 | 68386568 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,568,227 | 1,471.713991 | 68386568 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,394,199 | 2.970151 | 68386568 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,241,599 | 40,325.761495 | 68386568 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 138 | 1,784,718 | 1,471.724790 | 68386568 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,582,605 | 0.000020 | 68386568 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,372,709 | 1,163,990.601986 | 68386568 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,366,352 | 0.030050 | 68386568 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,223 | 0.854531 | 68386568 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,163,064 | 60.254795 | 68386568 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,105,468 | 0.040743 | 68386568 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,100,692 | 14.713267 | 68386568 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,070,479 | 0.000000 | 68386568 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 448 | 1,055,029 | 0.000020 | 68386568 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v2 | WETH/USDC | 3000 | 1,047,274 | 1,471.764277 | 68386568 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,042,208 | 89.460428 | 68386568 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 882,911 | 450.508712 | 68386568 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | CLANKER/WETH | 10000 | 882,489 | 0.005307 | 68386568 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 825,434 | 14,986.020240 | 68386568 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 812,809 | 4,377.062814 | 68386568 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 762,259 | 32,237,443.658978 | 68386568 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 728,887 | 0.000000 | 68386568 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 715,729 | 0.000020 | 68386568 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 679,387 | 0.012742 | 68386568 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 675,011 | 554,144.745175 | 68386568 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 664,872 | 22,186,235.268707 | 68386568 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 652,867 | 81.775232 | 68386568 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 635,609 | 0.105232 | 68386568 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 634,931 | 0.001623 | 68386568 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 627,849 | 0.035858 | 68386568 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4520 | 579,072 | 33.786044 | 68386568 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 502,497 | 1,179.458895 | 68386568 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 497,252 | 0.801173 | 68386568 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | CRV/cbBTC | 3000 | 488,989 | 0.000003 | 68386568 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 485,663 | 4,420,183.664955 | 68386568 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 480,481 | 0.284083 | 68386568 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 460,642 | 1,473.288440 | 68386568 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 443,671 | 0.024654 | 68386568 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 438,199 | 1,471.230631 | 68386568 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | USDC/USDT | 8 | 434,885 | 1.001396 | 68386568 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/AERO | 10000 | 428,830 | 4,405.402368 | 68386568 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4064 | 419,661 | 550,513.768740 | 68386568 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 363,698 | 1.898623 | 68386568 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 353,330 | 386.461585 | 68386568 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 345,021 | 0.000007 | 68386568 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 311,969 | 0.040469 | 68386568 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 303,803 | 1.377805 | 68386568 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 302,237 | 5,799.715212 | 68386568 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/USDT | 100 | 296,300 | 1.001388 | 68386568 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/DEGEN | 3000 | 287,782 | 2,901,709.957665 | 68386568 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2706 | 287,550 | 59.919221 | 68386568 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 279,822 | 0.030097 | 68386568 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/TALNT | 3000 | 256,161 | 31.418579 | 68386568 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 6382 ; routes examinées : 73482348 ; candidats optimisés : 31905 ; net attendu > 0 : 28 ; dernier cycle 286.6 ms
- Rejets (moteur) : {'spread_below_threshold': 71167368, 'liquidity_below_min': 1394452, 'negative_expected_net': 31877, 'borrow_bound_too_small': 7279, 'cycle_budget_exhausted': 245}
- Enregistrements de la session : 6527 ; net attendu > 0 : 28 ; simulés (eth_call de la vraie tx) : 2 (ok 2, échec 0) ; étiquettes ghost N+1 : 0/2 positives
- Décisions : {'REJECTED': 6527} ; motifs de rejet : {'below_safety_margin': 26, 'negative_expected_net': 6499, 'p_lower_below_threshold': 28, 'price_impact': 2, 'stale_data': 25}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 68386157 | WETH→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.050982 WETH | 0.000008 WETH | 0.000000 WETH | 0.000003 WETH | 0.000005 WETH (0.0068 €) | — | 0.98 | 0.293 (n=1767) | REJECTED | below_safety_margin(5016144709844<10196320719208), stale_data(4821ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 68386157 | cbBTC→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001455 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0067 €) | — | 1.03 | 0.293 (n=1767) | REJECTED | below_safety_margin(15<29), stale_data(4836ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 68386157 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 77.026836 USDC | 0.011965 USDC | 0.000000 USDC | 0.004693 USDC | 0.007272 USDC (0.0067 €) | — | 0.94 | 0.293 (n=1767) | REJECTED | below_safety_margin(7272<15405), stale_data(4829ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 68386157 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.045634 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0028 €) | — | 0.46 | 0.293 (n=1767) | REJECTED | below_safety_margin(2088753048069<9126758637569), stale_data(4921ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 68386157 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 56.677262 USDC | 0.007644 USDC | 0.000000 USDC | 0.004693 USDC | 0.002951 USDC (0.0027 €) | — | 0.52 | 0.293 (n=1767) | REJECTED | below_safety_margin(2951<11335), stale_data(4914ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 68386157 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.000976 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0027 €) | — | 0.61 | 0.293 (n=1767) | REJECTED | below_safety_margin(6<19), stale_data(4929ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 68383953 | WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.005376 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0023 €) | 0.000002 WETH | 3.21 | 0.245 (n=1391) | REJECTED | stale_data(4207ms>4000.0), p_lower_below_threshold(0.24<0.75) |
| 68383953 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC | 7.915995 USDC | 0.007158 USDC | 0.000000 USDC | 0.004628 USDC | 0.002530 USDC (0.0023 €) | 0.002530 USDC | 3.20 | 0.245 (n=1391) | REJECTED | stale_data(4202ms>4000.0), p_lower_below_threshold(0.24<0.75) |
| 68386157 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 47.878816 USDC | 0.007153 USDC | 0.000000 USDC | 0.004693 USDC | 0.002460 USDC (0.0023 €) | — | 0.51 | 0.293 (n=1767) | REJECTED | below_safety_margin(2460<9575), p_lower_below_threshold(0.29<0.75) |
| 68386157 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001419 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0022 €) | — | 0.35 | 0.293 (n=1767) | REJECTED | below_safety_margin(5<28), p_lower_below_threshold(0.29<0.75) |
| 68386157 | cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001736 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0022 €) | — | 0.29 | 0.293 (n=1767) | REJECTED | below_safety_margin(5<34), stale_data(5001ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 68386157 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.034335 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0022 €) | — | 0.47 | 0.293 (n=1767) | REJECTED | below_safety_margin(1619018101046<6866962661313), p_lower_below_threshold(0.29<0.75) |
| 68386157 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 72.025548 USDC | 0.007018 USDC | 0.000000 USDC | 0.004693 USDC | 0.002325 USDC (0.0021 €) | — | 0.32 | 0.293 (n=1767) | REJECTED | below_safety_margin(2325<14405), stale_data(4993ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 68386157 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.052156 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0020 €) | — | 0.29 | 0.293 (n=1767) | REJECTED | below_safety_margin(1494002043190<10431219556121), stale_data(4985ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 68386156 | WETH→[uniswap_v3]→AERO→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.018691 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0016 €) | — | 0.63 | 0.377 (n=687) | REJECTED | below_safety_margin(1185607541017<3738245625248), stale_data(4267ms>4000.0), p_lower_below_threshold(0.38<0.75) |
| 68386157 | WETH→[uniswap_v3]→AERO→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.018691 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0016 €) | — | 0.63 | 0.377 (n=687) | REJECTED | below_safety_margin(1185607541017<3738245625248), stale_data(4695ms>4000.0), p_lower_below_threshold(0.38<0.75) |
| 68386156 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→AERO→[uniswap_v3]→USDC | 27.138811 USDC | 0.006433 USDC | 0.000000 USDC | 0.004693 USDC | 0.001740 USDC (0.0016 €) | — | 0.64 | 0.377 (n=687) | REJECTED | below_safety_margin(1740<5427), stale_data(4274ms>4000.0), p_lower_below_threshold(0.38<0.75) |
| 68386157 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→AERO→[uniswap_v3]→USDC | 27.138811 USDC | 0.006433 USDC | 0.000000 USDC | 0.004693 USDC | 0.001740 USDC (0.0016 €) | — | 0.64 | 0.377 (n=687) | REJECTED | below_safety_margin(1740<5427), stale_data(4701ms>4000.0), p_lower_below_threshold(0.38<0.75) |
| 68386157 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.039285 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0015 €) | — | 0.28 | 0.106 (n=135) | REJECTED | below_safety_margin(1093969355685<7856906655177), stale_data(5007ms>4000.0), p_lower_below_threshold(0.11<0.75) |
| 68386157 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 57.822442 USDC | 0.005172 USDC | 0.000000 USDC | 0.003565 USDC | 0.001607 USDC (0.0015 €) | — | 0.28 | 0.106 (n=135) | REJECTED | below_safety_margin(1607<11564), stale_data(5013ms>4000.0), p_lower_below_threshold(0.11<0.75) |
| 68383953 | WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.004840 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0011 €) | — | 1.62 | 0.377 (n=687) | REJECTED | below_safety_margin(785002009621<968005136120), stale_data(4283ms>4000.0), p_lower_below_threshold(0.38<0.75) |
| 68383953 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC | 7.124775 USDC | 0.005775 USDC | 0.000000 USDC | 0.004628 USDC | 0.001147 USDC (0.0011 €) | — | 1.61 | 0.377 (n=687) | REJECTED | below_safety_margin(1147<1424), stale_data(4288ms>4000.0), p_lower_below_threshold(0.38<0.75) |
| 68386157 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→USDC | 27.851526 USDC | 0.005741 USDC | 0.000000 USDC | 0.004693 USDC | 0.001048 USDC (0.0010 €) | — | 0.38 | 0.377 (n=687) | REJECTED | below_safety_margin(1048<5570), stale_data(4733ms>4000.0), p_lower_below_threshold(0.38<0.75) |
| 68386157 | cbBTC→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000526 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0009 €) | — | 0.38 | 0.377 (n=687) | REJECTED | below_safety_margin(2<10), stale_data(4726ms>4000.0), p_lower_below_threshold(0.38<0.75) |
| 68386157 | WETH→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.021743 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0008 €) | — | 0.27 | 0.377 (n=687) | REJECTED | below_safety_margin(580446837948<4348695910996), stale_data(4719ms>4000.0), p_lower_below_threshold(0.38<0.75) |

## Fiabilité et décision
- Observations ghost : 9226 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
