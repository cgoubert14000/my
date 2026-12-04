# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-04T13:42:49+00:00 ; durée 94.77 min ; blocs 65978517 → 66006948 (9607 vus)

## Connexion
- Requêtes RPC : 75792 ; erreurs : 18 ; latence p50/p95 : 277.3/1,126.3 ms
- Rafraîchissements d'état : 9607 ; âge des données au dernier bloc : 4.55 s ; changements de frais LP observés (pools à frais dynamiques) : 5821
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 28447 ; cycles déclenchés par événement : 5983 ; avance médiane sur le rafraîchissement multicall : 234 ms
- Gaz : base fee 0.005240 gwei ; prix ETH (pool le plus profond) : 1,590.52 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 392 pools, 237 jetons, 11064 routes
- Par DEX : uniswap_v3 114, aerodrome 161, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 9, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 138 (rejetés 2) → 543 jetons ; pools candidats 3557 (énumérés 240, par paires 0), mesurés 394, sous le plancher de 10000.0 $ : 2 → gardés 392 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1564.700023, 'cbBTC': 51064.075234, 'AERO': 0.354851}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 99,984,197 | 1,590.522800 | 66006948 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 24,648,941 | 0.030326 | 66006948 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,814,726 | 0.030361 | 66006948 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,498,924 | 69.110128 | 66006948 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 5,444,117 | 1,590.355954 | 66006948 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,517,683 | 0.000019 | 66006948 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,718,033 | 0.030328 | 66006948 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,919,873 | 1,589.719802 | 66006948 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,764,179 | 0.997202 | 66006948 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,650,738 | 2.759902 | 66006948 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,265,872 | 46,100.302176 | 66006948 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| uniswap_v3 | USDC/cbBTC | 3000 | 2,128,624 | 0.000019 | 66006948 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/USDC | 123 | 2,030,206 | 1,589.743701 | 66006948 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,683,314 | 0.030368 | 66006948 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,459,708 | 0.849779 | 66006948 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,424,717 | 1,262,095.061626 | 66006948 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,229,524 | 11.264915 | 66006948 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 568 | 1,183,926 | 0.000019 | 66006948 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,175,892 | 0.000000 | 66006948 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,144,916 | 69.488472 | 66006948 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,061,927 | 0.043466 | 66006948 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,048,371 | 88.411584 | 66006948 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 1,044,066 | 0.005827 | 66006948 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 973,890 | 0.000019 | 66006948 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 963,089 | 423.282491 | 66006948 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v2 | WETH/USDC | 3000 | 950,274 | 1,589.815552 | 66006948 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 906,354 | 13,944.038073 | 66006948 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 895,306 | 4,386.690112 | 66006948 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 835,844 | 30,927,678.849663 | 66006948 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 754,784 | 0.000000 | 66006948 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 739,859 | 532,018.622072 | 66006948 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 715,842 | 22,263,317.477849 | 66006948 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 699,893 | 987.549519 | 66006948 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 691,251 | 89.677482 | 66006948 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 689,956 | 0.001667 | 66006948 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 645,996 | 0.011831 | 66006948 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 634,513 | 0.036506 | 66006948 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 629,594 | 1,591.197007 | 66006948 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/SAPIEN | 4505 | 593,299 | 32.022690 | 66006948 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 569,003 | 1,590.455083 | 66006948 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| pancakeswap_v3 | ELSA/USDC | 100 | 542,274 | 0.080107 | 66006948 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 538,548 | 0.802738 | 66006948 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 509,478 | 4,658,502.269953 | 66006948 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 475,011 | 4,362.975422 | 66006948 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 462,727 | 0.026190 | 66006948 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 462,210 | 535,561.407914 | 66006948 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/USDC | 10000 | 452,461 | 1,578.390283 | 66006948 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| uniswap_v2 | WETH/NPC | 3000 | 438,489 | 169,046.901075 | 66006948 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| uniswap_v3 | TIG/USDC | 10000 | 425,566 | 0.231223 | 66006948 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | WETH/cbZEC | 10000 | 388,701 | 1.699772 | 66006948 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | WETH/MORPHO | 3166 | 381,861 | 987.670149 | 66006948 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 365,301 | 0.000007 | 66006948 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/UNI | 10000 | 352,849 | 367.395947 | 66006948 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/USDC | 100 | 347,563 | 1,589.818838 | 66006948 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,540 | 1.500333 | 66006948 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 326,560 | 0.044344 | 66006948 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 323,862 | 5,899.628374 | 66006948 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 318,931 | 2,617,156.285033 | 66006948 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 306,206 | 131.567934 | 66006948 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome_slipstream | WETH/VVV | 2739 | 289,374 | 69.127516 | 66006948 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 15589 ; routes examinées : 172476696 ; candidats optimisés : 122770 ; net attendu > 0 : 45 ; dernier cycle 339.7 ms
- Rejets (moteur) : {'spread_below_threshold': 168307208, 'liquidity_below_min': 2474553, 'negative_expected_net': 122725, 'borrow_bound_too_small': 17451, 'cycle_budget_exhausted': 1237}
- Enregistrements de la session : 7709 ; net attendu > 0 : 45 ; simulés (eth_call de la vraie tx) : 3 (ok 3, échec 0) ; étiquettes ghost N+1 : 3/3 positives
- Décisions : {'REJECTED': 7709} ; motifs de rejet : {'below_safety_margin': 33, 'negative_expected_net': 7664, 'p_lower_below_threshold': 45}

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
| 66004331 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 125.224266 USDC | 0.008567 USDC | 0.000000 USDC | 0.007696 USDC | 0.000871 USDC (0.0008 €) | — | 0.07 | 0.160 (n=48) | REJECTED | below_safety_margin(871<25044), p_lower_below_threshold(0.16<0.75) |
| 66004330 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 125.224266 USDC | 0.008567 USDC | 0.000000 USDC | 0.007700 USDC | 0.000867 USDC (0.0008 €) | — | 0.07 | 0.160 (n=48) | REJECTED | below_safety_margin(867<25044), p_lower_below_threshold(0.16<0.75) |
| 66004330 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 125.224266 USDC | 0.008567 USDC | 0.000000 USDC | 0.007700 USDC | 0.000867 USDC (0.0008 €) | — | 0.07 | 0.160 (n=48) | REJECTED | below_safety_margin(867<25044), p_lower_below_threshold(0.16<0.75) |
| 66004331 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.091604 WETH | 0.000005 WETH | 0.000000 WETH | 0.000005 WETH | 0.000001 WETH (0.0007 €) | — | 0.06 | 0.160 (n=48) | REJECTED | below_safety_margin(505944548348<18320711108013), p_lower_below_threshold(0.16<0.75) |
| 66004330 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.091604 WETH | 0.000005 WETH | 0.000000 WETH | 0.000005 WETH | 0.000001 WETH (0.0007 €) | — | 0.05 | 0.160 (n=48) | REJECTED | below_safety_margin(503547799998<18320711108013), p_lower_below_threshold(0.16<0.75) |
| 66004330 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.091604 WETH | 0.000005 WETH | 0.000000 WETH | 0.000005 WETH | 0.000001 WETH (0.0007 €) | — | 0.05 | 0.160 (n=48) | REJECTED | below_safety_margin(503547799998<18320711108013), p_lower_below_threshold(0.16<0.75) |
| 65990224 | WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.004684 WETH | 0.000001 WETH | 0.000000 WETH | 0.000001 WETH | 0.000000 WETH (0.0007 €) | — | 1.05 | 0.282 (n=1692) | REJECTED | below_safety_margin(489970877426<936861366962), p_lower_below_threshold(0.28<0.75) |
| 65990224 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC | 7.358383 USDC | 0.001626 USDC | 0.000000 USDC | 0.000851 USDC | 0.000775 USDC (0.0007 €) | — | 1.05 | 0.282 (n=1692) | REJECTED | below_safety_margin(775<1471), p_lower_below_threshold(0.28<0.75) |
| 65990224 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC | 7.089151 USDC | 0.001508 USDC | 0.000000 USDC | 0.000851 USDC | 0.000657 USDC (0.0006 €) | — | 0.93 | 0.360 (n=664) | REJECTED | below_safety_margin(657<1417), p_lower_below_threshold(0.36<0.75) |
| 65990224 | WETH→[uniswap_v3]→USDT→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.004475 WETH | 0.000001 WETH | 0.000000 WETH | 0.000001 WETH | 0.000000 WETH (0.0006 €) | — | 0.93 | 0.360 (n=664) | REJECTED | below_safety_margin(414701497200<895098879924), p_lower_below_threshold(0.36<0.75) |
| 66004330 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002956 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0005 €) | — | 0.03 | 0.160 (n=48) | REJECTED | below_safety_margin(1<59), p_lower_below_threshold(0.16<0.75) |
| 66004330 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002956 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0005 €) | — | 0.03 | 0.160 (n=48) | REJECTED | below_safety_margin(1<59), p_lower_below_threshold(0.16<0.75) |
| 66004331 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002956 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0005 €) | — | 0.03 | 0.160 (n=48) | REJECTED | below_safety_margin(1<59), p_lower_below_threshold(0.16<0.75) |

## Fiabilité et décision
- Observations ghost : 8823 ; taux observé 0.235 ; borne inférieure crédible (0.9) 0.229 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 22.9% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
