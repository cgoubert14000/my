# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-04T13:09:10+00:00 ; durée 61.11 min ; blocs 65978517 → 65996859 (6323 vus)

## Connexion
- Requêtes RPC : 49155 ; erreurs : 10 ; latence p50/p95 : 196.9/1,010.8 ms
- Rafraîchissements d'état : 6323 ; âge des données au dernier bloc : 3.49 s ; changements de frais LP observés (pools à frais dynamiques) : 3942
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 21401 ; cycles déclenchés par événement : 4242 ; avance médiane sur le rafraîchissement multicall : 206 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,576.68 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 392 pools, 237 jetons, 11064 routes
- Par DEX : uniswap_v3 114, aerodrome 161, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 9, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 138 (rejetés 2) → 543 jetons ; pools candidats 3557 (énumérés 240, par paires 0), mesurés 394, sous le plancher de 10000.0 $ : 2 → gardés 392 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1564.700023, 'cbBTC': 51064.075234, 'AERO': 0.354851}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 99,320,116 | 1,576.680650 | 65996859 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 24,334,896 | 0.030391 | 65996859 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,797,203 | 0.030361 | 65996859 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,410,361 | 69.801897 | 65996859 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 5,403,395 | 1,575.512985 | 65996859 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,498,498 | 0.000019 | 65996859 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,680,610 | 0.030387 | 65996859 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,906,385 | 1,574.966632 | 65996859 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,734,267 | 0.997202 | 65996859 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,646,729 | 2.768349 | 65996859 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,247,202 | 46,057.264726 | 65996859 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| uniswap_v3 | USDC/cbBTC | 3000 | 2,075,470 | 0.000019 | 65996859 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/USDC | 131 | 2,014,595 | 1,575.004840 | 65996859 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,666,811 | 0.030349 | 65996859 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,465,154 | 0.849844 | 65996859 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,414,617 | 1,257,995.128490 | 65996859 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,221,995 | 11.424713 | 65996859 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 424 | 1,172,420 | 0.000019 | 65996859 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,164,744 | 0.000000 | 65996859 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,130,428 | 70.301611 | 65996859 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,048,413 | 0.044324 | 65996859 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,048,363 | 88.413029 | 65996859 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 1,033,508 | 0.005817 | 65996859 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 963,823 | 0.000019 | 65996859 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 954,408 | 423.980185 | 65996859 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v2 | WETH/USDC | 3000 | 946,121 | 1,576.918406 | 65996859 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 896,716 | 13,941.680527 | 65996859 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 891,391 | 4,367.142739 | 65996859 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 828,791 | 30,904,649.719144 | 65996859 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 748,495 | 0.000000 | 65996859 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 733,543 | 531,766.394615 | 65996859 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 713,803 | 22,038,292.537861 | 65996859 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 692,993 | 991.407304 | 65996859 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 687,057 | 90.775617 | 65996859 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 682,101 | 0.001665 | 65996859 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 644,468 | 0.011779 | 65996859 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 633,697 | 0.036428 | 65996859 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 626,848 | 1,577.857847 | 65996859 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 591,034 | 32.179688 | 65996859 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 555,419 | 1,575.583394 | 65996859 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| pancakeswap_v3 | ELSA/USDC | 100 | 542,691 | 0.080201 | 65996859 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 533,861 | 0.802738 | 65996859 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 505,063 | 4,658,161.982854 | 65996859 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 472,215 | 4,362.975422 | 65996859 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 459,620 | 0.025937 | 65996859 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 458,301 | 535,561.407914 | 65996859 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/USDC | 10000 | 449,823 | 1,576.126509 | 65996859 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| uniswap_v2 | WETH/NPC | 3000 | 434,406 | 169,247.374925 | 65996859 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| uniswap_v3 | TIG/USDC | 10000 | 425,333 | 0.230971 | 65996859 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | WETH/cbZEC | 10000 | 385,326 | 1.699772 | 65996859 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | WETH/MORPHO | 3166 | 378,030 | 991.655874 | 65996859 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 363,027 | 0.000007 | 65996859 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/UNI | 10000 | 349,958 | 367.181491 | 65996859 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/USDC | 100 | 345,051 | 1,574.963569 | 65996859 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/MAI (stable) | 3000 | 339,694 | 1.455542 | 65996859 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 326,232 | 0.044255 | 65996859 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 321,044 | 5,899.628374 | 65996859 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 316,785 | 2,606,951.046417 | 65996859 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 306,228 | 131.554814 | 65996859 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome_slipstream | WETH/VVV | 2886 | 285,401 | 69.674813 | 65996859 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 10564 ; routes examinées : 116880096 ; candidats optimisés : 63784 ; net attendu > 0 : 36 ; dernier cycle 1502.6 ms
- Rejets (moteur) : {'spread_below_threshold': 114013403, 'liquidity_below_min': 1727466, 'negative_expected_net': 63748, 'borrow_bound_too_small': 11089, 'cycle_budget_exhausted': 943}
- Enregistrements de la session : 2026 ; net attendu > 0 : 36 ; simulés (eth_call de la vraie tx) : 3 (ok 3, échec 0) ; étiquettes ghost N+1 : 3/3 positives
- Décisions : {'REJECTED': 2026} ; motifs de rejet : {'below_safety_margin': 24, 'negative_expected_net': 1990, 'p_lower_below_threshold': 36}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 65990383 | WETH→[aerodrome_slipstream]→USDT→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.002459 WETH | 0.000001 WETH | 0.000000 WETH | 0.000001 WETH | 0.000001 WETH (0.0010 €) | 0.000001 WETH | 2.82 | 0.360 (n=664) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 65990383 | WETH→[aerodrome_slipstream]→USDT→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.002459 WETH | 0.000001 WETH | 0.000000 WETH | 0.000001 WETH | 0.000001 WETH (0.0010 €) | 0.000001 WETH | 2.82 | 0.282 (n=1692) | REJECTED | p_lower_below_threshold(0.28<0.75) |
| 65990383 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDT→[aerodrome_slipstream]→USDC | 3.886696 USDC | 0.001948 USDC | 0.000000 USDC | 0.000851 USDC | 0.001097 USDC (0.0010 €) | — | 2.82 | 0.360 (n=664) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 65990383 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDT→[aerodrome_slipstream]→USDC | 3.887972 USDC | 0.001948 USDC | 0.000000 USDC | 0.000851 USDC | 0.001097 USDC (0.0010 €) | — | 2.82 | 0.282 (n=1692) | REJECTED | p_lower_below_threshold(0.28<0.75) |
| 65990383 | WETH→[aerodrome_slipstream]→USDT→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.002395 WETH | 0.000001 WETH | 0.000000 WETH | 0.000001 WETH | 0.000001 WETH (0.0009 €) | 0.000001 WETH | 2.52 | 0.282 (n=1692) | REJECTED | p_lower_below_threshold(0.28<0.75) |
| 65990383 | WETH→[aerodrome_slipstream]→USDT→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.002395 WETH | 0.000001 WETH | 0.000000 WETH | 0.000001 WETH | 0.000001 WETH (0.0009 €) | — | 2.51 | 0.282 (n=1692) | REJECTED | p_lower_below_threshold(0.28<0.75) |
| 65990383 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDT→[pancakeswap_v3]→USDC | 3.746765 USDC | 0.001804 USDC | 0.000000 USDC | 0.000851 USDC | 0.000953 USDC (0.0009 €) | — | 2.54 | 0.282 (n=1692) | REJECTED | p_lower_below_threshold(0.28<0.75) |
| 65990383 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDT→[pancakeswap_v3]→USDC | 3.745494 USDC | 0.001803 USDC | 0.000000 USDC | 0.000851 USDC | 0.000952 USDC (0.0009 €) | — | 2.54 | 0.282 (n=1692) | REJECTED | p_lower_below_threshold(0.28<0.75) |
| 65990383 | WETH→[aerodrome_slipstream]→USDT→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.002379 WETH | 0.000001 WETH | 0.000000 WETH | 0.000001 WETH | 0.000001 WETH (0.0009 €) | — | 2.46 | 0.360 (n=664) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 65990383 | WETH→[aerodrome_slipstream]→USDT→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.002379 WETH | 0.000001 WETH | 0.000000 WETH | 0.000001 WETH | 0.000001 WETH (0.0009 €) | — | 2.46 | 0.282 (n=1692) | REJECTED | p_lower_below_threshold(0.28<0.75) |
| 65990383 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDT→[uniswap_v3]→USDC | 3.705976 USDC | 0.001776 USDC | 0.000000 USDC | 0.000851 USDC | 0.000925 USDC (0.0009 €) | — | 2.50 | 0.360 (n=664) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 65990383 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDT→[uniswap_v3]→USDC | 3.688224 USDC | 0.001776 USDC | 0.000000 USDC | 0.000851 USDC | 0.000925 USDC (0.0009 €) | — | 2.51 | 0.282 (n=1692) | REJECTED | p_lower_below_threshold(0.28<0.75) |
| 65990224 | WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.004684 WETH | 0.000001 WETH | 0.000000 WETH | 0.000001 WETH | 0.000000 WETH (0.0007 €) | — | 1.05 | 0.282 (n=1692) | REJECTED | below_safety_margin(489970877426<936861366962), p_lower_below_threshold(0.28<0.75) |
| 65990224 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC | 7.358383 USDC | 0.001626 USDC | 0.000000 USDC | 0.000851 USDC | 0.000775 USDC (0.0007 €) | — | 1.05 | 0.282 (n=1692) | REJECTED | below_safety_margin(775<1471), p_lower_below_threshold(0.28<0.75) |
| 65990224 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC | 7.089151 USDC | 0.001508 USDC | 0.000000 USDC | 0.000851 USDC | 0.000657 USDC (0.0006 €) | — | 0.93 | 0.360 (n=664) | REJECTED | below_safety_margin(657<1417), p_lower_below_threshold(0.36<0.75) |
| 65990224 | WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.004475 WETH | 0.000001 WETH | 0.000000 WETH | 0.000001 WETH | 0.000000 WETH (0.0006 €) | — | 0.93 | 0.360 (n=664) | REJECTED | below_safety_margin(414701497200<895098879924), p_lower_below_threshold(0.36<0.75) |
| 65990224 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDT→[pancakeswap_v3]→USDC | 6.489249 USDC | 0.001259 USDC | 0.000000 USDC | 0.000851 USDC | 0.000408 USDC (0.0004 €) | — | 0.63 | 0.282 (n=1692) | REJECTED | below_safety_margin(408<1297), p_lower_below_threshold(0.28<0.75) |
| 65990224 | WETH→[uniswap_v3]→USDT→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.004198 WETH | 0.000001 WETH | 0.000000 WETH | 0.000001 WETH | 0.000000 WETH (0.0004 €) | — | 0.61 | 0.282 (n=1692) | REJECTED | below_safety_margin(257256855053<839587111051), p_lower_below_threshold(0.28<0.75) |
| 65990224 | WETH→[uniswap_v3]→USDT→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.004045 WETH | 0.000001 WETH | 0.000000 WETH | 0.000001 WETH | 0.000000 WETH (0.0003 €) | — | 0.57 | 0.282 (n=1692) | REJECTED | below_safety_margin(228570822015<809038790364), p_lower_below_threshold(0.28<0.75) |
| 65990224 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDT→[uniswap_v3]→USDC | 6.405949 USDC | 0.001213 USDC | 0.000000 USDC | 0.000851 USDC | 0.000362 USDC (0.0003 €) | — | 0.57 | 0.282 (n=1692) | REJECTED | below_safety_margin(362<1281), p_lower_below_threshold(0.28<0.75) |
| 65990224 | WETH→[uniswap_v3]→USDT→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.003939 WETH | 0.000001 WETH | 0.000000 WETH | 0.000001 WETH | 0.000000 WETH (0.0003 €) | — | 0.49 | 0.282 (n=1692) | REJECTED | below_safety_margin(193515761289<787877251565), p_lower_below_threshold(0.28<0.75) |
| 65990224 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDT→[pancakeswap_v3]→USDC | 6.107781 USDC | 0.001157 USDC | 0.000000 USDC | 0.000851 USDC | 0.000306 USDC (0.0003 €) | — | 0.50 | 0.282 (n=1692) | REJECTED | below_safety_margin(306<1221), p_lower_below_threshold(0.28<0.75) |
| 65990383 | WETH→[aerodrome_slipstream]→USDT→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.001880 WETH | 0.000001 WETH | 0.000000 WETH | 0.000001 WETH | 0.000000 WETH (0.0002 €) | — | 0.89 | 0.360 (n=664) | REJECTED | below_safety_margin(167082782922<376041381959), p_lower_below_threshold(0.36<0.75) |
| 65990224 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDT→[uniswap_v3]→USDC | 5.969197 USDC | 0.001114 USDC | 0.000000 USDC | 0.000851 USDC | 0.000263 USDC (0.0002 €) | — | 0.44 | 0.360 (n=664) | REJECTED | below_safety_margin(263<1193), p_lower_below_threshold(0.36<0.75) |
| 65990383 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDT→[aerodrome_slipstream]→USDC | 2.884786 USDC | 0.001114 USDC | 0.000000 USDC | 0.000851 USDC | 0.000263 USDC (0.0002 €) | — | 0.91 | 0.360 (n=664) | REJECTED | below_safety_margin(263<576), p_lower_below_threshold(0.36<0.75) |

## Fiabilité et décision
- Observations ghost : 8823 ; taux observé 0.235 ; borne inférieure crédible (0.9) 0.229 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 22.9% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
