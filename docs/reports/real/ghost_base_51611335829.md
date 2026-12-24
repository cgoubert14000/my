# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-24T15:46:34+00:00 ; durée 24.25 min ; blocs 74676795 → 74684070 (2582 vus)

## Connexion
- Requêtes RPC : 21296 ; erreurs : 0 ; latence p50/p95 : 194.8/919.3 ms
- Rafraîchissements d'état : 2582 ; âge des données au dernier bloc : 5.6 s ; changements de frais LP observés (pools à frais dynamiques) : 1398
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 546 ; cycles déclenchés par événement : 173 ; avance médiane sur le rafraîchissement multicall : 157 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,580.15 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 220 jetons, 11474 routes
- Par DEX : uniswap_v3 119, aerodrome 147, aerodrome_slipstream 77, pancakeswap_v3 27, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3470 (énumérés 223, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1578.471671, 'cbBTC': 49356.497258, 'AERO': 0.395786}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,249,009 | 1,579.681622 | 74684088 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 25,307,423 | 0.032009 | 74684088 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,729,561 | 47.204922 | 74684088 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,666,395 | 0.032088 | 74684088 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,953,224 | 1,575.719903 | 74684088 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,798,778 | 0.000020 | 74684088 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,764,393 | 1,575.254355 | 74684088 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,675,239 | 0.032020 | 74684088 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,596,940 | 0.999499 | 74684088 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,435,120 | 2.526653 | 74684088 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,252,896 | 46,017.231498 | 74684088 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 278 | 1,875,071 | 1,575.344940 | 74684088 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,833,854 | 0.000020 | 74684088 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,356,539 | 0.865212 | 74684088 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,349,139 | 47.053482 | 74684088 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2515 | 1,348,234 | 0.032072 | 74684088 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,339,536 | 0.029802 | 74684088 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | WETH/FAI | 10000 | 1,331,670 | 1,425,830.768597 | 74684088 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,117,045 | 14.180691 | 74684088 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,086,468 | 1,579.324511 | 74684088 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,066,295 | 0.000000 | 74684088 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,060,721 | 86.364835 | 74684088 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 1,005,168 | 0.005622 | 74684088 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,001,359 | 0.000020 | 74684088 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 938,006 | 466.894233 | 74684088 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | DRB/WETH | 10000 | 920,138 | 0.000000 | 74684088 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/AERO | 3000 | 859,330 | 3,989.042079 | 74684088 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 846,071 | 14,586.458160 | 74684088 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 826,411 | 31,333,548.710255 | 74684088 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4520 | 813,573 | 22.328264 | 74684088 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 727,105 | 0.000020 | 74684088 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 713,674 | 579,897.222779 | 74684088 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 694,252 | 22,310,870.349403 | 74684088 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 686,233 | 0.013123 | 74684088 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 645,413 | 0.037476 | 74684088 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/MORPHO | 3000 | 644,821 | 1,047.668426 | 74684088 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 644,535 | 0.001641 | 74684088 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | TIG/USDC | 10000 | 596,058 | 0.434189 | 74684088 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | USDC/NOCK | 3000 | 592,512 | 99.283594 | 74684088 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 579,178 | 0.088043 | 74684088 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 570,173 | 0.000003 | 74684088 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 534,960 | 0.797874 | 74684088 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 533,097 | 4,245,742.294389 | 74684088 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 515,737 | 1.000754 | 74684088 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 479,681 | 0.027451 | 74684088 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 468,019 | 3,974.825387 | 74684088 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4052 | 441,569 | 576,425.294424 | 74684088 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 430,049 | 1,576.062902 | 74684088 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 411,357 | 351.139870 | 74684088 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 11 | 385,602 | 1.000803 | 74684088 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| uniswap_v3 | WETH/cbZEC | 10000 | 383,164 | 2.048427 | 74684088 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | WETH/USDC | 3000 | 374,318 | 1,579.888978 | 74684088 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 366,993 | 0.000008 | 74684088 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 322,794 | 0.330612 | 74684088 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | AWE/USDC | 3000 | 319,482 | 0.042442 | 74684088 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 297,269 | 5,839.436209 | 74684088 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | EURC/USDC | 500 | 293,313 | 1.071030 | 74684088 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | USDC/MAI (stable) | 3000 | 293,189 | 1.361146 | 74684088 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 291,159 | 3,300,704.256830 | 74684088 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 288,522 | 0.032010 | 74684088 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 2754 ; routes examinées : 31599396 ; candidats optimisés : 29261 ; net attendu > 0 : 48 ; dernier cycle 174.3 ms
- Rejets (moteur) : {'spread_below_threshold': 30713066, 'liquidity_below_min': 508588, 'negative_expected_net': 29213, 'borrow_bound_too_small': 7312, 'cycle_budget_exhausted': 368}
- Enregistrements de la session : 8882 ; net attendu > 0 : 48 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 8882} ; motifs de rejet : {'below_safety_margin': 48, 'negative_expected_net': 8834, 'p_lower_below_threshold': 32, 'reliability_not_demonstrated': 16}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 74683199 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.031097 WETH | 0.000008 WETH | 0.000000 WETH | 0.000002 WETH | 0.000006 WETH (0.0085 €) | — | 1.89 | 0.107 (n=34) | REJECTED | below_safety_margin(5869074241311<6219391751344), p_lower_below_threshold(0.11<0.75) |
| 74683200 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.031097 WETH | 0.000008 WETH | 0.000000 WETH | 0.000002 WETH | 0.000006 WETH (0.0085 €) | — | 1.89 | 0.107 (n=34) | REJECTED | below_safety_margin(5866392801355<6219391751344), p_lower_below_threshold(0.11<0.75) |
| 74683199 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 48.677040 USDC | 0.013122 USDC | 0.000000 USDC | 0.003873 USDC | 0.009249 USDC (0.0085 €) | — | 1.90 | 0.107 (n=34) | REJECTED | below_safety_margin(9249<9735), p_lower_below_threshold(0.11<0.75) |
| 74683200 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 48.677040 USDC | 0.013122 USDC | 0.000000 USDC | 0.003878 USDC | 0.009244 USDC (0.0085 €) | — | 1.90 | 0.107 (n=34) | REJECTED | below_safety_margin(9244<9735), p_lower_below_threshold(0.11<0.75) |
| 74683199 | WETH→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.027129 WETH | 0.000007 WETH | 0.000000 WETH | 0.000002 WETH | 0.000005 WETH (0.0067 €) | — | 1.69 | 0.258 (n=37) | REJECTED | below_safety_margin(4579143837196<5425863266445), p_lower_below_threshold(0.26<0.75) |
| 74683200 | WETH→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.027129 WETH | 0.000007 WETH | 0.000000 WETH | 0.000002 WETH | 0.000005 WETH (0.0067 €) | — | 1.69 | 0.258 (n=37) | REJECTED | below_safety_margin(4576462397240<5425863266445), p_lower_below_threshold(0.26<0.75) |
| 74683199 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 42.684632 USDC | 0.011088 USDC | 0.000000 USDC | 0.003873 USDC | 0.007215 USDC (0.0066 €) | — | 1.69 | 0.258 (n=37) | REJECTED | below_safety_margin(7215<8536), p_lower_below_threshold(0.26<0.75) |
| 74683200 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 42.684632 USDC | 0.011088 USDC | 0.000000 USDC | 0.003878 USDC | 0.007210 USDC (0.0066 €) | — | 1.69 | 0.258 (n=37) | REJECTED | below_safety_margin(7210<8536), p_lower_below_threshold(0.26<0.75) |
| 74683167 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 20.520013 USDC | 0.007121 USDC | 0.000000 USDC | 0.004091 USDC | 0.003030 USDC (0.0028 €) | — | 1.48 | 0.310 (n=23) | REJECTED | below_safety_margin(3030<4104), reliability_not_demonstrated |
| 74683147 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 20.520013 USDC | 0.007121 USDC | 0.000000 USDC | 0.004114 USDC | 0.003007 USDC (0.0028 €) | — | 1.47 | 0.310 (n=23) | REJECTED | below_safety_margin(3007<4104), reliability_not_demonstrated |
| 74683148 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 20.520013 USDC | 0.007121 USDC | 0.000000 USDC | 0.004114 USDC | 0.003007 USDC (0.0028 €) | — | 1.47 | 0.310 (n=23) | REJECTED | below_safety_margin(3007<4104), reliability_not_demonstrated |
| 74683149 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 20.520013 USDC | 0.007121 USDC | 0.000000 USDC | 0.004114 USDC | 0.003007 USDC (0.0028 €) | — | 1.47 | 0.310 (n=23) | REJECTED | below_safety_margin(3007<4104), reliability_not_demonstrated |
| 74683150 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 20.520013 USDC | 0.007121 USDC | 0.000000 USDC | 0.004114 USDC | 0.003007 USDC (0.0028 €) | — | 1.47 | 0.310 (n=23) | REJECTED | below_safety_margin(3007<4104), reliability_not_demonstrated |
| 74683151 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 20.520013 USDC | 0.007121 USDC | 0.000000 USDC | 0.004114 USDC | 0.003007 USDC (0.0028 €) | — | 1.47 | 0.310 (n=23) | REJECTED | below_safety_margin(3007<4104), reliability_not_demonstrated |
| 74683147 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000419 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0027 €) | — | 1.43 | 0.310 (n=23) | REJECTED | below_safety_margin(6<8), reliability_not_demonstrated |
| 74683148 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000419 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0027 €) | — | 1.43 | 0.310 (n=23) | REJECTED | below_safety_margin(6<8), reliability_not_demonstrated |
| 74683149 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000419 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0027 €) | — | 1.43 | 0.310 (n=23) | REJECTED | below_safety_margin(6<8), reliability_not_demonstrated |
| 74683150 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000419 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0027 €) | — | 1.43 | 0.310 (n=23) | REJECTED | below_safety_margin(6<8), reliability_not_demonstrated |
| 74683151 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000419 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0027 €) | — | 1.43 | 0.310 (n=23) | REJECTED | below_safety_margin(6<8), reliability_not_demonstrated |
| 74683167 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000419 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0027 €) | — | 1.43 | 0.310 (n=23) | REJECTED | below_safety_margin(6<8), reliability_not_demonstrated |
| 74683199 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000419 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0023 €) | — | 1.19 | 0.296 (n=1786) | REJECTED | below_safety_margin(5<8), p_lower_below_threshold(0.30<0.75) |
| 74683200 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000419 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0023 €) | — | 1.19 | 0.296 (n=1786) | REJECTED | below_safety_margin(5<8), p_lower_below_threshold(0.30<0.75) |
| 74683199 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 21.578741 USDC | 0.007959 USDC | 0.000000 USDC | 0.005513 USDC | 0.002446 USDC (0.0023 €) | — | 1.13 | 0.296 (n=1786) | REJECTED | below_safety_margin(2446<4315), p_lower_below_threshold(0.30<0.75) |
| 74683200 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 21.578741 USDC | 0.007959 USDC | 0.000000 USDC | 0.005517 USDC | 0.002442 USDC (0.0022 €) | — | 1.13 | 0.296 (n=1786) | REJECTED | below_safety_margin(2442<4315), p_lower_below_threshold(0.30<0.75) |
| 74683199 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.014971 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0022 €) | — | 1.03 | 0.296 (n=1786) | REJECTED | below_safety_margin(1536422221580<2994161525942), p_lower_below_threshold(0.30<0.75) |

## Fiabilité et décision
- Observations ghost : 9427 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
