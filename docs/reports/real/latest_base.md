# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-04T14:50:03+00:00 ; durée 162.0 min ; blocs 65978517 → 66027108 (14994 vus)

## Connexion
- Requêtes RPC : 123056 ; erreurs : 105 ; latence p50/p95 : 207.2/1,054.6 ms
- Rafraîchissements d'état : 14994 ; âge des données au dernier bloc : 5.75 s ; changements de frais LP observés (pools à frais dynamiques) : 9849
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 41076 ; cycles déclenchés par événement : 9263 ; avance médiane sur le rafraîchissement multicall : 277 ms
- Gaz : base fee 0.011271 gwei ; prix ETH (pool le plus profond) : 1,558.12 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 392 pools, 237 jetons, 11064 routes
- Par DEX : uniswap_v3 114, aerodrome 161, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 9, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 138 (rejetés 2) → 543 jetons ; pools candidats 3557 (énumérés 240, par paires 0), mesurés 394, sous le plancher de 10000.0 $ : 2 → gardés 392 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1564.700023, 'cbBTC': 51064.075234, 'AERO': 0.354851}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 98,673,013 | 1,558.118507 | 66027126 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 24,058,926 | 0.030489 | 66027126 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,650,336 | 0.030554 | 66027126 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,318,463 | 70.165391 | 66027126 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 5,349,126 | 1,556.343429 | 66027126 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,430,726 | 0.000020 | 66027126 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,630,392 | 0.030498 | 66027126 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,866,711 | 1,556.905431 | 66027126 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,693,469 | 0.997202 | 66027126 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,634,150 | 2.794732 | 66027126 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,206,107 | 46,670.514069 | 66027126 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| uniswap_v3 | USDC/cbBTC | 3000 | 2,076,882 | 0.000020 | 66027126 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/USDC | 417 | 1,992,864 | 1,556.343770 | 66027126 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2520 | 1,644,601 | 0.030541 | 66027126 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,459,407 | 0.851742 | 66027126 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,395,641 | 1,262,183.984335 | 66027126 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,216,971 | 11.533798 | 66027126 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,156,792 | 0.000020 | 66027126 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,153,862 | 0.000000 | 66027126 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,118,197 | 69.704735 | 66027126 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,048,371 | 88.411584 | 66027126 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/VVV | 3000 | 1,036,605 | 0.045050 | 66027126 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | CLANKER/WETH | 10000 | 1,022,003 | 0.005821 | 66027126 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 950,026 | 0.000020 | 66027126 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 946,956 | 415.063473 | 66027126 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v2 | WETH/USDC | 3000 | 940,570 | 1,559.942852 | 66027126 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 891,759 | 13,621.908604 | 66027126 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 882,551 | 4,363.474133 | 66027126 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 818,086 | 31,005,149.660821 | 66027126 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 742,084 | 0.000000 | 66027126 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 724,450 | 532,724.143263 | 66027126 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 700,378 | 22,310,309.202646 | 66027126 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 691,954 | 89.495239 | 66027126 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/MORPHO | 3000 | 686,524 | 983.105522 | 66027126 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 671,280 | 0.001662 | 66027126 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 642,558 | 0.011711 | 66027126 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 638,635 | 0.036901 | 66027126 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 623,121 | 1,559.655291 | 66027126 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/SAPIEN | 4635 | 583,927 | 32.683849 | 66027126 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 558,646 | 1,556.231495 | 66027126 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| pancakeswap_v3 | ELSA/USDC | 100 | 546,006 | 0.080955 | 66027126 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 527,576 | 0.802738 | 66027126 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 500,425 | 4,633,932.505026 | 66027126 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 467,207 | 4,362.975422 | 66027126 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 455,990 | 0.025642 | 66027126 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 452,481 | 536,127.389327 | 66027126 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/USDC | 10000 | 446,316 | 1,569.943223 | 66027126 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| uniswap_v2 | WETH/NPC | 3000 | 429,255 | 169,289.190106 | 66027126 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| uniswap_v3 | TIG/USDC | 10000 | 428,967 | 0.234916 | 66027126 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome_slipstream | WETH/MORPHO | 3199 | 374,667 | 983.063257 | 66027126 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| uniswap_v3 | WETH/cbZEC | 10000 | 373,941 | 1.721731 | 66027126 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 358,818 | 0.000007 | 66027126 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/UNI | 10000 | 344,124 | 369.576875 | 66027126 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/USDC | 100 | 341,231 | 1,556.895556 | 66027126 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,540 | 1.500333 | 66027126 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 324,683 | 0.043835 | 66027126 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 317,264 | 5,899.628374 | 66027126 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 313,667 | 2,597,139.647935 | 66027126 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 306,217 | 131.561655 | 66027126 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome_slipstream | WETH/VVV | 2715 | 281,432 | 70.142890 | 66027126 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 24256 ; routes examinées : 268368384 ; candidats optimisés : 296399 ; net attendu > 0 : 385 ; dernier cycle 371.3 ms
- Rejets (moteur) : {'spread_below_threshold': 261750423, 'liquidity_below_min': 3755097, 'negative_expected_net': 296014, 'borrow_bound_too_small': 42761, 'cycle_budget_exhausted': 1992}
- Enregistrements de la session : 96741 ; net attendu > 0 : 385 ; simulés (eth_call de la vraie tx) : 23 (ok 15, échec 8) ; étiquettes ghost N+1 : 11/23 positives
- Décisions : {'REJECTED': 96741} ; motifs de rejet : {'below_safety_margin': 309, 'negative_expected_net': 96356, 'p_lower_below_threshold': 375, 'reliability_not_demonstrated': 10, 'simulation_failed': 8, 'stale_data': 8}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66026098 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.400364 WETH | 0.000177 WETH | 0.000000 WETH | 0.000004 WETH | 0.000172 WETH (0.2470 €) | 0.000172 WETH | 4.30 | 0.079 (n=517) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 66026098 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 621.834924 USDC | 0.275026 USDC | 0.000000 USDC | 0.006800 USDC | 0.268226 USDC (0.2468 €) | 0.268226 USDC | 4.31 | 0.079 (n=517) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 66023333 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.008464 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000003 cbBTC (0.1223 €) | — | 3.05 | 0.151 (n=10) | REJECTED | reliability_not_demonstrated |
| 66023333 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 447.078289 USDC | 0.140655 USDC | 0.000000 USDC | 0.007762 USDC | 0.132893 USDC (0.1223 €) | — | 2.97 | 0.153 (n=50) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.15<0.75) |
| 66023333 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.289270 WETH | 0.000089 WETH | 0.000000 WETH | 0.000005 WETH | 0.000084 WETH (0.1219 €) | — | 2.91 | 0.153 (n=50) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.15<0.75) |
| 66023002 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.006920 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0968 €) | — | 2.95 | 0.160 (n=48) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66023002 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.234518 WETH | 0.000071 WETH | 0.000000 WETH | 0.000005 WETH | 0.000067 WETH (0.0968 €) | 0.000067 WETH | 2.84 | 0.160 (n=48) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66023002 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 369.350567 USDC | 0.112077 USDC | 0.000000 USDC | 0.007119 USDC | 0.104958 USDC (0.0966 €) | — | 2.84 | 0.160 (n=48) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66023002 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.237741 WETH | 0.000063 WETH | 0.000000 WETH | 0.000005 WETH | 0.000059 WETH (0.0855 €) | 0.000059 WETH | 2.47 | 0.160 (n=48) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66023002 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.007031 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0854 €) | — | 2.56 | 0.160 (n=48) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66023002 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 375.313031 USDC | 0.099873 USDC | 0.000000 USDC | 0.007119 USDC | 0.092754 USDC (0.0853 €) | — | 2.47 | 0.160 (n=48) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66023002 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.192810 WETH | 0.000049 WETH | 0.000000 WETH | 0.000004 WETH | 0.000045 WETH (0.0653 €) | 0.000045 WETH | 2.33 | 0.282 (n=1697) | REJECTED | p_lower_below_threshold(0.28<0.75) |
| 66023002 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 298.922225 USDC | 0.077639 USDC | 0.000000 USDC | 0.006796 USDC | 0.070843 USDC (0.0652 €) | — | 2.37 | 0.282 (n=1697) | REJECTED | p_lower_below_threshold(0.28<0.75) |
| 66023002 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.005723 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0650 €) | — | 2.39 | 0.282 (n=1697) | REJECTED | p_lower_below_threshold(0.28<0.75) |
| 66023002 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.113664 WETH | 0.000045 WETH | 0.000000 WETH | 0.000005 WETH | 0.000041 WETH (0.0590 €) | — | 3.57 | 0.227 (n=1330) | REJECTED | p_lower_below_threshold(0.23<0.75) |
| 66023002 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 180.057637 USDC | 0.071203 USDC | 0.000000 USDC | 0.007119 USDC | 0.064084 USDC (0.0590 €) | — | 3.56 | 0.227 (n=1330) | REJECTED | p_lower_below_threshold(0.23<0.75) |
| 66023002 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.003190 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0588 €) | — | 3.89 | 0.227 (n=1330) | REJECTED | p_lower_below_threshold(0.23<0.75) |
| 66023002 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.147050 WETH | 0.000043 WETH | 0.000000 WETH | 0.000005 WETH | 0.000039 WETH (0.0561 €) | — | 2.62 | 0.160 (n=48) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66023002 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.004150 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0560 €) | — | 2.84 | 0.160 (n=48) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66023002 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 230.991624 USDC | 0.067862 USDC | 0.000000 USDC | 0.007119 USDC | 0.060743 USDC (0.0559 €) | — | 2.63 | 0.160 (n=48) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66023002 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.003182 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0546 €) | — | 3.61 | 0.264 (n=6) | REJECTED | reliability_not_demonstrated |
| 66023002 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 164.453276 USDC | 0.064433 USDC | 0.000000 USDC | 0.005165 USDC | 0.059268 USDC (0.0545 €) | — | 3.60 | 0.264 (n=6) | REJECTED | reliability_not_demonstrated |
| 66023002 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.143883 WETH | 0.000042 WETH | 0.000000 WETH | 0.000004 WETH | 0.000037 WETH (0.0545 €) | — | 2.61 | 0.282 (n=1697) | REJECTED | p_lower_below_threshold(0.28<0.75) |
| 66023002 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 221.908029 USDC | 0.065942 USDC | 0.000000 USDC | 0.006796 USDC | 0.059146 USDC (0.0544 €) | — | 2.67 | 0.282 (n=1697) | REJECTED | p_lower_below_threshold(0.28<0.75) |
| 66023002 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.004138 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0541 €) | — | 2.75 | 0.282 (n=1697) | REJECTED | p_lower_below_threshold(0.28<0.75) |

## Fiabilité et décision
- Observations ghost : 8843 ; taux observé 0.235 ; borne inférieure crédible (0.9) 0.229 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 22.9% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
