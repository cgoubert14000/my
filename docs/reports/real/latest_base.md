# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-22T19:22:19+00:00 ; durée 182.19 min ; blocs 73830123 → 73884730 (8805 vus)

## Connexion
- Requêtes RPC : 93406 ; erreurs : 5 ; latence p50/p95 : 396.6/1,636.4 ms
- Rafraîchissements d'état : 8805 ; âge des données au dernier bloc : 12.71 s ; changements de frais LP observés (pools à frais dynamiques) : 4315
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 6291 ; cycles déclenchés par événement : 2245 ; avance médiane sur le rafraîchissement multicall : 498 ms
- Gaz : base fee 0.005001 gwei ; prix ETH (pool le plus profond) : 1,472.65 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 374 pools, 219 jetons, 11480 routes
- Par DEX : uniswap_v3 114, aerodrome 146, aerodrome_slipstream 80, pancakeswap_v3 25, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3477 (énumérés 224, par paires 0), mesurés 376, sous le plancher de 10000.0 $ : 2 → gardés 374 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1469.113101, 'cbBTC': 45307.586215, 'AERO': 0.378091}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,265,870 | 1,472.653786 | 73884766 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,438,908 | 0.032573 | 73884766 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,912,507 | 51.268036 | 73884766 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,243,728 | 0.032513 | 73884766 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,648,107 | 0.000022 | 73884766 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,579,501 | 1,472.770732 | 73884766 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,516,483 | 0.032564 | 73884766 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,505,418 | 1,473.360135 | 73884766 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,375,489 | 1.000003 | 73884766 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,373,306 | 2.665717 | 73884766 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,179,182 | 42,722.616659 | 73884766 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 200 | 1,759,662 | 1,473.145550 | 73884766 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,669,620 | 0.000022 | 73884766 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,356,354 | 0.866555 | 73884766 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,304,368 | 1,290,827.984935 | 73884766 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,260,670 | 51.237170 | 73884766 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,236,815 | 0.032526 | 73884766 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,230,211 | 0.035006 | 73884766 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,062,784 | 86.029857 | 73884766 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,048,469 | 1,472.639187 | 73884766 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,012,859 | 18.382505 | 73884766 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 975,786 | 0.000000 | 73884766 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 929,671 | 0.005591 | 73884766 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 544 | 928,415 | 0.000022 | 73884766 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 869,967 | 475.268061 | 73884766 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 806,423 | 3,921.517053 | 73884766 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 779,855 | 0.000000 | 73884766 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 774,260 | 14,602.262527 | 73884766 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 770,880 | 31,389,241.499767 | 73884766 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4525 | 747,516 | 25.116660 | 73884766 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | XDP/USDC | 100 | 663,956 | 0.012305 | 73884766 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 661,671 | 588,934.923597 | 73884766 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 659,667 | 0.000022 | 73884766 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | QUID/USDC | 100 | 651,802 | 0.038121 | 73884766 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 623,732 | 23,849,750.697695 | 73884766 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 617,179 | 974.075241 | 73884766 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 595,628 | 0.001671 | 73884766 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 592,330 | 99.344916 | 73884766 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 579,799 | 0.088330 | 73884766 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 558,036 | 0.000003 | 73884766 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 542,275 | 0.360608 | 73884766 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 522,734 | 1.001528 | 73884766 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 498,597 | 0.797874 | 73884766 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 490,170 | 4,357,397.350091 | 73884766 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 444,202 | 0.024575 | 73884766 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 441,214 | 3,894.909665 | 73884766 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 410,551 | 1,472.700986 | 73884766 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 408,122 | 593,118.374643 | 73884766 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 385,230 | 347.657133 | 73884766 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 8 | 384,307 | 1.001459 | 73884766 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 365,280 | 1,475.622849 | 73884766 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 341,133 | 0.000008 | 73884766 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 316,698 | 0.041706 | 73884766 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,959 | 1.362143 | 73884766 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/cbZEC | 10000 | 298,756 | 2.462972 | 73884766 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/DEGEN | 3000 | 279,815 | 3,110,922.709165 | 73884766 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | EURC/USDC | 500 | 274,147 | 1.070945 | 73884766 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | WETH/SPX | 10000 | 272,008 | 6,057.802468 | 73884766 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 264,947 | 0.032574 | 73884766 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/TALNT | 3000 | 261,635 | 30.117737 | 73884766 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 11049 ; routes examinées : 126842520 ; candidats optimisés : 665612 ; net attendu > 0 : 203 ; dernier cycle 341.4 ms
- Rejets (moteur) : {'spread_below_threshold': 123877137, 'liquidity_below_min': 1824763, 'negative_expected_net': 665409, 'unquotable': 186472, 'borrow_bound_too_small': 29605, 'cycle_budget_exhausted': 4103}
- Enregistrements de la session : 645578 ; net attendu > 0 : 203 ; simulés (eth_call de la vraie tx) : 26 (ok 17, échec 9) ; étiquettes ghost N+1 : 4/25 positives
- Décisions : {'REJECTED': 645578} ; motifs de rejet : {'below_safety_margin': 89, 'negative_expected_net': 645375, 'p_lower_below_threshold': 199, 'reliability_not_demonstrated': 4, 'simulation_failed': 9, 'stale_data': 30}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 73853498 | USDC→[uniswap_v3]→ICNT→[pancakeswap_v3]→USDC | 188.512758 USDC | 0.338719 USDC | 0.000000 USDC | 0.004189 USDC | 0.334530 USDC (0.3078 €) | 0.334530 USDC | 17.75 | 0.011 (n=126) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 73853498 | USDC→[uniswap_v3]→ICNT→[pancakeswap_v3]→USDC | 188.512758 USDC | 0.338719 USDC | 0.000000 USDC | 0.004189 USDC | 0.334530 USDC (0.3078 €) | — | 17.75 | 0.011 (n=126) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.01<0.75) |
| 73875604 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.376829 WETH | 0.000120 WETH | 0.000000 WETH | 0.000002 WETH | 0.000118 WETH (0.1598 €) | 0.000118 WETH | 3.13 | 0.086 (n=540) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 73884108 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.013626 WETH | 0.000035 WETH | 0.000000 WETH | 0.000003 WETH | 0.000032 WETH (0.0431 €) | 0.000032 WETH | 23.33 | 0.137 (n=74) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 73884108 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 20.004180 USDC | 0.051188 USDC | 0.000000 USDC | 0.004436 USDC | 0.046752 USDC (0.0430 €) | — | 23.37 | 0.137 (n=74) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 73884108 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.013488 WETH | 0.000034 WETH | 0.000000 WETH | 0.000003 WETH | 0.000031 WETH (0.0417 €) | 0.000031 WETH | 22.80 | 0.087 (n=78) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 73884108 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 19.744278 USDC | 0.049663 USDC | 0.000000 USDC | 0.004436 USDC | 0.045227 USDC (0.0416 €) | — | 22.91 | 0.087 (n=78) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 73884108 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.013416 WETH | 0.000034 WETH | 0.000000 WETH | 0.000003 WETH | 0.000031 WETH (0.0414 €) | 0.000031 WETH | 22.77 | 0.087 (n=78) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 73884108 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 19.617123 USDC | 0.049363 USDC | 0.000000 USDC | 0.004436 USDC | 0.044927 USDC (0.0413 €) | — | 22.90 | 0.087 (n=78) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 73884108 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.012493 WETH | 0.000030 WETH | 0.000000 WETH | 0.000003 WETH | 0.000027 WETH (0.0372 €) | — | 21.97 | 0.014 (n=152) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 73884108 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 18.313741 USDC | 0.044576 USDC | 0.000000 USDC | 0.004233 USDC | 0.040343 USDC (0.0371 €) | — | 22.03 | 0.014 (n=152) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 73884108 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.012194 WETH | 0.000028 WETH | 0.000000 WETH | 0.000003 WETH | 0.000025 WETH (0.0338 €) | — | 20.46 | 0.137 (n=74) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 73884108 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.012248 WETH | 0.000028 WETH | 0.000000 WETH | 0.000003 WETH | 0.000025 WETH (0.0338 €) | — | 20.37 | 0.087 (n=78) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 73884108 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 17.879942 USDC | 0.041111 USDC | 0.000000 USDC | 0.004436 USDC | 0.036675 USDC (0.0337 €) | — | 20.51 | 0.137 (n=74) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 73884108 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 17.952837 USDC | 0.041103 USDC | 0.000000 USDC | 0.004436 USDC | 0.036667 USDC (0.0337 €) | — | 20.42 | 0.087 (n=78) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 73884108 | WETH→[sushiswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.011900 WETH | 0.000027 WETH | 0.000000 WETH | 0.000003 WETH | 0.000024 WETH (0.0331 €) | — | 20.51 | 0.087 (n=78) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 73884108 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[sushiswap_v3]→USDC | 17.523887 USDC | 0.040303 USDC | 0.000000 USDC | 0.004436 USDC | 0.035867 USDC (0.0330 €) | — | 20.47 | 0.087 (n=78) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 73848561 | WETH→[aerodrome]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.012063 WETH | 0.000024 WETH | 0.000000 WETH | 0.000003 WETH | 0.000022 WETH (0.0291 €) | — | 17.89 | 0.079 (n=236) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.08<0.75) |
| 73844140 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.011673 WETH | 0.000025 WETH | 0.000000 WETH | 0.000003 WETH | 0.000021 WETH (0.0289 €) | 0.000021 WETH | 18.29 | 0.196 (n=269) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 73844140 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.011604 WETH | 0.000025 WETH | 0.000000 WETH | 0.000003 WETH | 0.000021 WETH (0.0289 €) | 0.000021 WETH | 18.39 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73844140 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 17.025433 USDC | 0.036173 USDC | 0.000000 USDC | 0.004881 USDC | 0.031292 USDC (0.0288 €) | — | 18.38 | 0.196 (n=269) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 73844140 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 16.971656 USDC | 0.036158 USDC | 0.000000 USDC | 0.004881 USDC | 0.031277 USDC (0.0288 €) | — | 18.43 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73831579 | cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000582 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0263 €) | — | 10.82 | 0.196 (n=269) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 73844140 | WETH→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.011028 WETH | 0.000022 WETH | 0.000000 WETH | 0.000003 WETH | 0.000019 WETH (0.0259 €) | 0.000019 WETH | 17.35 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 73831579 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→USDC | 30.337755 USDC | 0.032507 USDC | 0.000000 USDC | 0.004458 USDC | 0.028049 USDC (0.0258 €) | — | 9.25 | 0.196 (n=269) | REJECTED | p_lower_below_threshold(0.20<0.75) |

## Fiabilité et décision
- Observations ghost : 9406 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
