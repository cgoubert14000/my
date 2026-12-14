# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-14T09:12:11+00:00 ; durée 283.35 min ; blocs 70160754 → 70245769 (32531 vus)

## Connexion
- Requêtes RPC : 250727 ; erreurs : 0 ; latence p50/p95 : 183.1/830.2 ms
- Rafraîchissements d'état : 32531 ; âge des données au dernier bloc : 2.63 s ; changements de frais LP observés (pools à frais dynamiques) : 14024
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 36025 ; cycles déclenchés par événement : 14105 ; avance médiane sur le rafraîchissement multicall : 172 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,468.33 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 227 jetons, 11086 routes
- Par DEX : uniswap_v3 114, aerodrome 154, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3505 (énumérés 233, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1471.752279, 'cbBTC': 47222.565265, 'AERO': 0.342257}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,123,606 | 1,468.330058 | 70245769 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,415,706 | 0.031289 | 70245769 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,279,176 | 62.909595 | 70245769 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,987,773 | 0.031350 | 70245769 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,632,523 | 0.000021 | 70245769 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,285,537 | 1,467.739963 | 70245769 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,910,850 | 0.031283 | 70245769 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,526,564 | 1,468.097778 | 70245769 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,469,166 | 0.998747 | 70245769 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,368,468 | 2.937036 | 70245769 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,224,819 | 40,749.236883 | 70245769 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 162 | 1,763,875 | 1,467.916977 | 70245769 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,662,319 | 0.000021 | 70245769 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,352,452 | 1,193,638.612233 | 70245769 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,286,492 | 0.031351 | 70245769 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,151,958 | 62.771486 | 70245769 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,133,080 | 0.042805 | 70245769 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,096,655 | 0.862653 | 70245769 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,083,906 | 15.317275 | 70245769 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,046,537 | 1,468.112437 | 70245769 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,040,703 | 89.719317 | 70245769 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,038,684 | 0.000000 | 70245769 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 962,722 | 0.005886 | 70245769 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 484 | 951,523 | 0.000021 | 70245769 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 875,896 | 462.049832 | 70245769 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | USDC/SAPIEN | 4830 | 827,976 | 21.339680 | 70245769 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/AERO | 3000 | 800,718 | 4,313.036853 | 70245769 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 797,523 | 14,782.318452 | 70245769 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 754,597 | 32,986,603.277143 | 70245769 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 735,536 | 0.000000 | 70245769 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 694,744 | 0.000021 | 70245769 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 670,643 | 560,966.235585 | 70245769 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| aerodrome | USDC/NOCK | 3000 | 666,463 | 78.472849 | 70245769 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 652,856 | 0.110809 | 70245769 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 650,046 | 22,622,180.188258 | 70245769 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 628,675 | 0.035932 | 70245769 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 606,127 | 0.001606 | 70245769 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 578,222 | 0.009428 | 70245769 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 562,011 | 1,077.782647 | 70245769 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 496,651 | 0.799441 | 70245769 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 491,892 | 0.296808 | 70245769 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 488,269 | 4,359,857.960803 | 70245769 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 469,682 | 0.000003 | 70245769 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 463,832 | 0.026237 | 70245769 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 436,059 | 1.001452 | 70245769 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 434,335 | 1,467.464882 | 70245769 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 427,609 | 4,288.761567 | 70245769 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4040 | 416,543 | 559,029.745506 | 70245769 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/USDC | 3000 | 367,071 | 1,470.136151 | 70245769 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 364,290 | 367.082741 | 70245769 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 358,537 | 2.062209 | 70245769 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 337,462 | 0.000007 | 70245769 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | cbBTC/EDGE | 7000 | 323,004 | 671,370.230711 | 70245769 | `0x594b83709464A83F37aC77E69DDD447a8A33c0EE` |
| aerodrome | AWE/USDC | 3000 | 310,785 | 0.040163 | 70245769 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 301,167 | 1.355652 | 70245769 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 299,372 | 0.031289 | 70245769 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | USDC/USDT | 100 | 297,891 | 1.001477 | 70245769 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 291,017 | 6,226.953302 | 70245769 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 282,179 | 3,000,437.545026 | 70245769 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2703 | 271,760 | 62.894048 | 70245769 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 46635 ; routes examinées : 513858272 ; candidats optimisés : 223881 ; net attendu > 0 : 27 ; dernier cycle 1209.8 ms
- Rejets (moteur) : {'spread_below_threshold': 499809995, 'liquidity_below_min': 7768047, 'negative_expected_net': 223854, 'borrow_bound_too_small': 47299, 'unquotable': 1738, 'cycle_budget_exhausted': 1345}
- Enregistrements de la session : 11406 ; net attendu > 0 : 27 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 11406} ; motifs de rejet : {'below_safety_margin': 27, 'negative_expected_net': 11379, 'p_lower_below_threshold': 27}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 70233422 | USDC→[pancakeswap_v3]→ELSA→[uniswap_v3]→USDC | 22.515546 USDC | 0.007039 USDC | 0.000000 USDC | 0.003324 USDC | 0.003715 USDC (0.0034 €) | — | 1.65 | 0.126 (n=407) | REJECTED | below_safety_margin(3715<4503), p_lower_below_threshold(0.13<0.75) |
| 70233423 | USDC→[pancakeswap_v3]→ELSA→[uniswap_v3]→USDC | 22.515546 USDC | 0.007039 USDC | 0.000000 USDC | 0.003324 USDC | 0.003715 USDC (0.0034 €) | — | 1.65 | 0.126 (n=407) | REJECTED | below_safety_margin(3715<4503), p_lower_below_threshold(0.13<0.75) |
| 70233484 | WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.029747 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0031 €) | — | 0.77 | 0.294 (n=1770) | REJECTED | below_safety_margin(2296238599845<5949384481304), p_lower_below_threshold(0.29<0.75) |
| 70233484 | WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.029747 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0031 €) | — | 0.77 | 0.294 (n=1770) | REJECTED | below_safety_margin(2296238599845<5949384481304), p_lower_below_threshold(0.29<0.75) |
| 70233485 | WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.029747 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0031 €) | — | 0.77 | 0.294 (n=1770) | REJECTED | below_safety_margin(2296238599845<5949384481304), p_lower_below_threshold(0.29<0.75) |
| 70233484 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC | 44.045377 USDC | 0.007823 USDC | 0.000000 USDC | 0.004447 USDC | 0.003376 USDC (0.0031 €) | — | 0.77 | 0.294 (n=1770) | REJECTED | below_safety_margin(3376<8809), p_lower_below_threshold(0.29<0.75) |
| 70233484 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC | 44.045377 USDC | 0.007823 USDC | 0.000000 USDC | 0.004447 USDC | 0.003376 USDC (0.0031 €) | — | 0.77 | 0.294 (n=1770) | REJECTED | below_safety_margin(3376<8809), p_lower_below_threshold(0.29<0.75) |
| 70233485 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC | 44.045377 USDC | 0.007823 USDC | 0.000000 USDC | 0.004447 USDC | 0.003376 USDC (0.0031 €) | — | 0.77 | 0.294 (n=1770) | REJECTED | below_safety_margin(3376<8809), p_lower_below_threshold(0.29<0.75) |
| 70233484 | WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.026453 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0022 €) | — | 0.62 | 0.377 (n=687) | REJECTED | below_safety_margin(1638604939424<5290632011254), p_lower_below_threshold(0.38<0.75) |
| 70233484 | WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.026453 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0022 €) | — | 0.62 | 0.377 (n=687) | REJECTED | below_safety_margin(1638604939424<5290632011254), p_lower_below_threshold(0.38<0.75) |
| 70233485 | WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.026453 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0022 €) | — | 0.62 | 0.377 (n=687) | REJECTED | below_safety_margin(1638604939424<5290632011254), p_lower_below_threshold(0.38<0.75) |
| 70233484 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC | 38.254902 USDC | 0.006853 USDC | 0.000000 USDC | 0.004447 USDC | 0.002406 USDC (0.0022 €) | — | 0.63 | 0.377 (n=687) | REJECTED | below_safety_margin(2406<7650), p_lower_below_threshold(0.38<0.75) |
| 70233484 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC | 38.254902 USDC | 0.006853 USDC | 0.000000 USDC | 0.004447 USDC | 0.002406 USDC (0.0022 €) | — | 0.63 | 0.377 (n=687) | REJECTED | below_safety_margin(2406<7650), p_lower_below_threshold(0.38<0.75) |
| 70233485 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC | 38.254902 USDC | 0.006853 USDC | 0.000000 USDC | 0.004447 USDC | 0.002406 USDC (0.0022 €) | — | 0.63 | 0.377 (n=687) | REJECTED | below_safety_margin(2406<7650), p_lower_below_threshold(0.38<0.75) |
| 70234587 | cbBTC→[uniswap_v3]→EURC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.001226 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0022 €) | — | 0.41 | 0.294 (n=1770) | REJECTED | below_safety_margin(5<24), p_lower_below_threshold(0.29<0.75) |
| 70234588 | cbBTC→[uniswap_v3]→EURC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.001226 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0022 €) | — | 0.41 | 0.294 (n=1770) | REJECTED | below_safety_margin(5<24), p_lower_below_threshold(0.29<0.75) |
| 70234588 | cbBTC→[uniswap_v3]→EURC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.001226 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0022 €) | — | 0.41 | 0.294 (n=1770) | REJECTED | below_safety_margin(5<24), p_lower_below_threshold(0.29<0.75) |
| 70234587 | USDC→[pancakeswap_v3]→cbBTC→[uniswap_v3]→EURC→[aerodrome_slipstream]→USDC | 58.488998 USDC | 0.006733 USDC | 0.000000 USDC | 0.004444 USDC | 0.002289 USDC (0.0021 €) | — | 0.39 | 0.294 (n=1770) | REJECTED | below_safety_margin(2289<11697), p_lower_below_threshold(0.29<0.75) |
| 70234588 | USDC→[pancakeswap_v3]→cbBTC→[uniswap_v3]→EURC→[aerodrome_slipstream]→USDC | 58.488998 USDC | 0.006733 USDC | 0.000000 USDC | 0.004449 USDC | 0.002284 USDC (0.0021 €) | — | 0.39 | 0.294 (n=1770) | REJECTED | below_safety_margin(2284<11697), p_lower_below_threshold(0.29<0.75) |
| 70234588 | USDC→[pancakeswap_v3]→cbBTC→[uniswap_v3]→EURC→[aerodrome_slipstream]→USDC | 58.488998 USDC | 0.006733 USDC | 0.000000 USDC | 0.004449 USDC | 0.002284 USDC (0.0021 €) | — | 0.39 | 0.294 (n=1770) | REJECTED | below_safety_margin(2284<11697), p_lower_below_threshold(0.29<0.75) |
| 70233422 | USDC→[pancakeswap_v3]→ELSA→[uniswap_v3]→USDC | 18.163407 USDC | 0.004607 USDC | 0.000000 USDC | 0.003324 USDC | 0.001283 USDC (0.0012 €) | — | 0.71 | 0.126 (n=407) | REJECTED | below_safety_margin(1283<3632), p_lower_below_threshold(0.13<0.75) |
| 70233484 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.016080 WETH | 0.000002 WETH | 0.000000 WETH | 0.000002 WETH | 0.000000 WETH (0.0000 €) | — | 0.01 | 0.107 (n=34) | REJECTED | below_safety_margin(13603384332<3216095621621), p_lower_below_threshold(0.11<0.75) |
| 70233484 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.016080 WETH | 0.000002 WETH | 0.000000 WETH | 0.000002 WETH | 0.000000 WETH (0.0000 €) | — | 0.01 | 0.107 (n=34) | REJECTED | below_safety_margin(13603384332<3216095621621), p_lower_below_threshold(0.11<0.75) |
| 70233485 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.016080 WETH | 0.000002 WETH | 0.000000 WETH | 0.000002 WETH | 0.000000 WETH (0.0000 €) | — | 0.01 | 0.107 (n=34) | REJECTED | below_safety_margin(13603384332<3216095621621), p_lower_below_threshold(0.11<0.75) |
| 70233484 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 23.505318 USDC | 0.003129 USDC | 0.000000 USDC | 0.003118 USDC | 0.000011 USDC (0.0000 €) | — | 0.00 | 0.107 (n=34) | REJECTED | below_safety_margin(11<4701), p_lower_below_threshold(0.11<0.75) |

## Fiabilité et décision
- Observations ghost : 9252 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
