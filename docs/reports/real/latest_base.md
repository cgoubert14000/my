# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-11T15:41:45+00:00 ; durée 218.77 min ; blocs 69000840 → 69066631 (17675 vus)

## Connexion
- Requêtes RPC : 152795 ; erreurs : 85 ; latence p50/p95 : 345.1/1,028.2 ms
- Rafraîchissements d'état : 17675 ; âge des données au dernier bloc : 4.41 s ; changements de frais LP observés (pools à frais dynamiques) : 9073
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 17762 ; cycles déclenchés par événement : 7072 ; avance médiane sur le rafraîchissement multicall : 292 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,432.27 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 229 jetons, 10914 routes
- Par DEX : uniswap_v3 110, aerodrome 154, aerodrome_slipstream 81, pancakeswap_v3 29, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 132 (rejetés 2) → 537 jetons ; pools candidats 3543 (énumérés 234, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1460.860313, 'cbBTC': 46873.989955, 'AERO': 0.331066}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,945,194 | 1,432.273574 | 69066646 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,836,750 | 0.030873 | 69066646 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,026,403 | 64.984915 | 69066646 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,878,928 | 0.030921 | 69066646 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,213,940 | 0.000022 | 69066646 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,175,635 | 1,434.799213 | 69066646 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,957,980 | 0.030885 | 69066646 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,477,267 | 1,434.746508 | 69066646 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,441,413 | 0.997988 | 69066646 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,345,928 | 3.005589 | 69066646 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,153,237 | 41,393.271147 | 69066646 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 247 | 1,721,247 | 1,434.926515 | 69066646 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,612,821 | 0.000022 | 69066646 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,323,119 | 1,186,651.666329 | 69066646 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,313,387 | 0.030924 | 69066646 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,112,536 | 65.401184 | 69066646 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,088,290 | 15.157002 | 69066646 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | USDC/VVV | 3000 | 1,072,622 | 0.045385 | 69066646 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,041,768 | 89.535981 | 69066646 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,033,401 | 1,431.292221 | 69066646 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,025,813 | 0.000000 | 69066646 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 991,741 | 0.861275 | 69066646 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | USDC/cbBTC | 592 | 944,028 | 0.000022 | 69066646 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 873,161 | 0.005413 | 69066646 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 856,476 | 457.654908 | 69066646 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 803,021 | 4,303.174907 | 69066646 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 786,790 | 14,812.996453 | 69066646 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 740,471 | 32,452,881.491623 | 69066646 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 683,468 | 0.000022 | 69066646 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | DRB/WETH | 10000 | 682,520 | 0.000000 | 69066646 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 659,525 | 547,239.765819 | 69066646 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 644,535 | 0.011583 | 69066646 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | ELSA/USDC | 100 | 644,246 | 0.108038 | 69066646 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4715 | 641,046 | 29.912299 | 69066646 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/TOSHI | 10000 | 640,129 | 22,596,617.090599 | 69066646 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 639,546 | 85.217475 | 69066646 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 630,093 | 0.036067 | 69066646 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 597,843 | 0.001599 | 69066646 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 506,222 | 1,129.381284 | 69066646 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 483,932 | 0.801173 | 69066646 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 482,530 | 4,245,312.975818 | 69066646 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 479,916 | 0.000003 | 69066646 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 479,045 | 0.281818 | 69066646 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 451,063 | 0.025235 | 69066646 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/USDC | 3000 | 450,706 | 1,435.058480 | 69066646 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/USDT | 11 | 435,681 | 1.001761 | 69066646 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 425,106 | 1,434.960522 | 69066646 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 417,824 | 4,327.617483 | 69066646 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4055 | 411,519 | 545,940.466618 | 69066646 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 351,952 | 2.009780 | 69066646 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 338,732 | 385.065679 | 69066646 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 334,883 | 0.000007 | 69066646 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 309,800 | 0.039909 | 69066646 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 306,292 | 1.358419 | 69066646 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 285,991 | 6,134.984158 | 69066646 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 280,747 | 2,890,024.297131 | 69066646 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/USDT | 100 | 265,516 | 1.001680 | 69066646 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome_slipstream | WETH/VVV | 2742 | 258,432 | 64.968954 | 69066646 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,389 | 31.349678 | 69066646 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,892 | 0.701169 | 69066646 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 24746 ; routes examinées : 270077844 ; candidats optimisés : 86277 ; net attendu > 0 : 20 ; dernier cycle 1378.5 ms
- Rejets (moteur) : {'spread_below_threshold': 260957676, 'liquidity_below_min': 5767034, 'negative_expected_net': 86257, 'borrow_bound_too_small': 25090, 'cycle_budget_exhausted': 1150}
- Enregistrements de la session : 2272 ; net attendu > 0 : 20 ; simulés (eth_call de la vraie tx) : 3 (ok 3, échec 0) ; étiquettes ghost N+1 : 3/3 positives
- Décisions : {'REJECTED': 2272} ; motifs de rejet : {'below_safety_margin': 16, 'negative_expected_net': 2252, 'p_lower_below_threshold': 16, 'reliability_not_demonstrated': 4, 'sim_below_estimate': 3, 'simulated_net_nonpositive': 2}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 69053108 | WETH→[aerodrome]→LCAP→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.011985 WETH | 0.000007 WETH | 0.000000 WETH | 0.000004 WETH | 0.000003 WETH (0.0042 €) | -0.000000 WETH | 2.69 | 0.281 (n=255) | REJECTED | sim_below_estimate(4046747216233<7405428598790), simulated_net_nonpositive, p_lower_below_threshold(0.28<0.75) |
| 69053108 | USDC→[uniswap_v3]→WETH→[aerodrome]→LCAP→[aerodrome]→USDC | 16.967310 USDC | 0.010479 USDC | 0.000000 USDC | 0.005937 USDC | 0.004542 USDC (0.0042 €) | -0.000210 USDC | 2.68 | 0.281 (n=255) | REJECTED | sim_below_estimate(5727<10479), simulated_net_nonpositive, p_lower_below_threshold(0.28<0.75) |
| 69053108 | WETH→[aerodrome]→LCAP→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.012056 WETH | 0.000007 WETH | 0.000000 WETH | 0.000004 WETH | 0.000003 WETH (0.0041 €) | 0.000001 WETH | 2.58 | 0.253 (n=104) | REJECTED | sim_below_estimate(4911555764531<7293472300255), p_lower_below_threshold(0.25<0.75) |
| 69053108 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→LCAP→[aerodrome]→USDC | 17.024713 USDC | 0.010320 USDC | 0.000000 USDC | 0.005937 USDC | 0.004383 USDC (0.0040 €) | — | 2.57 | 0.253 (n=104) | REJECTED | p_lower_below_threshold(0.25<0.75) |
| 69053108 | WETH→[uniswap_v2]→USDC→[pancakeswap_v3]→WETH | 0.043370 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0036 €) | — | 0.64 | 0.156 (n=2) | REJECTED | below_safety_margin(2795928475299<8673975491186), reliability_not_demonstrated |
| 69053108 | USDC→[pancakeswap_v3]→WETH→[uniswap_v2]→USDC | 61.065571 USDC | 0.008162 USDC | 0.000000 USDC | 0.004217 USDC | 0.003945 USDC (0.0036 €) | — | 0.65 | 0.156 (n=2) | REJECTED | below_safety_margin(3945<12213), reliability_not_demonstrated |
| 69053108 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.028077 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0026 €) | — | 0.71 | 0.110 (n=33) | REJECTED | below_safety_margin(1982001785636<5615393339536), p_lower_below_threshold(0.11<0.75) |
| 69053108 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 39.483455 USDC | 0.007380 USDC | 0.000000 USDC | 0.004588 USDC | 0.002792 USDC (0.0026 €) | — | 0.71 | 0.110 (n=33) | REJECTED | below_safety_margin(2792<7896), p_lower_below_threshold(0.11<0.75) |
| 69053108 | WETH→[uniswap_v2]→USDC→[uniswap_v3]→WETH | 0.030968 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0021 €) | — | 0.52 | 0.001 (n=8) | REJECTED | below_safety_margin(1614331201090<6193553120645), reliability_not_demonstrated |
| 69053108 | WETH→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.024247 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0021 €) | — | 0.66 | 0.248 (n=35) | REJECTED | below_safety_margin(1606514038138<4849360975440), p_lower_below_threshold(0.25<0.75) |
| 69053108 | USDC→[uniswap_v3]→WETH→[uniswap_v2]→USDC | 43.949791 USDC | 0.006491 USDC | 0.000000 USDC | 0.004217 USDC | 0.002274 USDC (0.0021 €) | — | 0.52 | 0.001 (n=8) | REJECTED | below_safety_margin(2274<8789), reliability_not_demonstrated |
| 69053108 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 33.969467 USDC | 0.006850 USDC | 0.000000 USDC | 0.004588 USDC | 0.002262 USDC (0.0021 €) | — | 0.67 | 0.248 (n=35) | REJECTED | below_safety_margin(2262<6793), p_lower_below_threshold(0.25<0.75) |
| 69053108 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.014998 WETH | 0.000005 WETH | 0.000000 WETH | 0.000004 WETH | 0.000001 WETH (0.0012 €) | — | 0.59 | 0.281 (n=255) | REJECTED | below_safety_margin(882587945840<2999507681689), p_lower_below_threshold(0.28<0.75) |
| 69053108 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 21.161844 USDC | 0.007466 USDC | 0.000000 USDC | 0.006234 USDC | 0.001232 USDC (0.0011 €) | — | 0.58 | 0.281 (n=255) | REJECTED | below_safety_margin(1232<4232), p_lower_below_threshold(0.28<0.75) |
| 69053108 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.015549 WETH | 0.000005 WETH | 0.000000 WETH | 0.000004 WETH | 0.000001 WETH (0.0011 €) | — | 0.53 | 0.367 (n=174) | REJECTED | below_safety_margin(823132648683<3109822546147), p_lower_below_threshold(0.37<0.75) |
| 69053108 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 21.648776 USDC | 0.007382 USDC | 0.000000 USDC | 0.006234 USDC | 0.001148 USDC (0.0011 €) | — | 0.53 | 0.367 (n=174) | REJECTED | below_safety_margin(1148<4329), p_lower_below_threshold(0.37<0.75) |
| 69053108 | WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.014383 WETH | 0.000005 WETH | 0.000000 WETH | 0.000005 WETH | 0.000000 WETH (0.0002 €) | — | 0.08 | 0.294 (n=1769) | REJECTED | below_safety_margin(119080173257<2876580996122), p_lower_below_threshold(0.29<0.75) |
| 69053108 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC | 20.415504 USDC | 0.006682 USDC | 0.000000 USDC | 0.006531 USDC | 0.000151 USDC (0.0001 €) | — | 0.07 | 0.294 (n=1769) | REJECTED | below_safety_margin(151<4083), p_lower_below_threshold(0.29<0.75) |
| 69053108 | WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.014913 WETH | 0.000005 WETH | 0.000000 WETH | 0.000005 WETH | 0.000000 WETH (0.0001 €) | — | 0.03 | 0.294 (n=1769) | REJECTED | below_safety_margin(49078332372<2982614644395), p_lower_below_threshold(0.29<0.75) |
| 69053108 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC | 20.933278 USDC | 0.006582 USDC | 0.000000 USDC | 0.006531 USDC | 0.000051 USDC (0.0000 €) | — | 0.02 | 0.294 (n=1769) | REJECTED | below_safety_margin(51<4186), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9233 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
