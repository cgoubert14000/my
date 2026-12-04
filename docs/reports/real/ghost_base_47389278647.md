# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-04T23:23:30+00:00 ; durée 330.12 min ; blocs 66082095 → 66181132 (18532 vus)

## Connexion
- Requêtes RPC : 190937 ; erreurs : 158 ; latence p50/p95 : 645.3/1,373.0 ms
- Rafraîchissements d'état : 18532 ; âge des données au dernier bloc : 7.08 s ; changements de frais LP observés (pools à frais dynamiques) : 24007
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 56048 ; cycles déclenchés par événement : 10322 ; avance médiane sur le rafraîchissement multicall : 444 ms
- Gaz : base fee 0.518309 gwei ; prix ETH (pool le plus profond) : 1,357.89 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 389 pools, 235 jetons, 11206 routes
- Par DEX : uniswap_v3 114, aerodrome 160, aerodrome_slipstream 79, pancakeswap_v3 25, uniswap_v2 9, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 137 (rejetés 2) → 542 jetons ; pools candidats 3549 (énumérés 238, par paires 0), mesurés 391, sous le plancher de 10000.0 $ : 2 → gardés 389 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1550.225142, 'cbBTC': 50327.750798, 'AERO': 0.350954}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,345,502 | 1,381.122464 | 66181155 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,210,947 | 0.031624 | 66181155 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 5,755,868 | 64.440157 | 66181155 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,527,035 | 0.031531 | 66181155 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,625,338 | 1,376.462936 | 66181155 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,027,890 | 0.000023 | 66181155 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,767,436 | 0.031620 | 66181155 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,479,840 | 1,372.414612 | 66181155 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,448,814 | 3.238272 | 66181155 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,217,929 | 1.000055 | 66181155 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 1,963,360 | 44,752.862724 | 66181155 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 1867 | 1,747,982 | 1,376.594280 | 66181155 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,465,265 | 0.851897 | 66181155 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2780 | 1,391,182 | 0.031571 | 66181155 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,238,017 | 1,218,266.713079 | 66181155 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,064,679 | 15.994637 | 66181155 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,040,991 | 89.669713 | 66181155 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,020,213 | 0.000000 | 66181155 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,020,175 | 64.662662 | 66181155 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 986,776 | 0.046908 | 66181155 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 936,521 | 0.000023 | 66181155 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v2 | WETH/USDC | 3000 | 882,787 | 1,381.184973 | 66181155 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | USDC/cbBTC | 3000 | 854,962 | 0.000023 | 66181155 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | CLANKER/WETH | 10000 | 821,849 | 0.005342 | 66181155 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 817,579 | 438.184842 | 66181155 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 798,646 | 0.000023 | 66181155 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/AERO | 3000 | 773,430 | 4,448.531503 | 66181155 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 745,625 | 13,927.843207 | 66181155 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 710,099 | 31,430,809.406636 | 66181155 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 654,851 | 99.200732 | 66181155 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | XDP/USDC | 100 | 636,334 | 0.011521 | 66181155 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | DRB/WETH | 10000 | 627,431 | 0.000000 | 66181155 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 623,504 | 551,840.746887 | 66181155 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 611,183 | 22,284,752.366090 | 66181155 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 610,252 | 0.034284 | 66181155 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/MORPHO | 3000 | 601,041 | 961.364882 | 66181155 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/USDC | 3000 | 581,953 | 1,369.519981 | 66181155 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 562,529 | 0.001652 | 66181155 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 538,170 | 0.079256 | 66181155 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4625 | 500,647 | 39.589518 | 66181155 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 480,354 | 1,376.282823 | 66181155 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/wstETH | 3000 | 453,963 | 0.823448 | 66181155 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 438,998 | 4,576,512.527076 | 66181155 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 421,515 | 0.221956 | 66181155 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/AERO | 10000 | 405,172 | 4,401.425282 | 66181155 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/USDC | 10000 | 400,663 | 1,371.511799 | 66181155 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| uniswap_v3 | FLOCK/USDC | 3000 | 391,460 | 0.020650 | 66181155 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4244 | 387,376 | 551,311.543487 | 66181155 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v2 | WETH/NPC | 3000 | 368,963 | 174,120.993871 | 66181155 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| aerodrome | USDC/MAI (stable) | 3000 | 348,846 | 1.361340 | 66181155 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | WETH/MORPHO | 3346 | 326,739 | 956.805154 | 66181155 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| uniswap_v3 | WETH/cbZEC | 10000 | 320,601 | 1.486407 | 66181155 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 309,784 | 361.313317 | 66181155 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 307,502 | 0.000007 | 66181155 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 293,400 | 0.035795 | 66181155 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/REPPO | 3000 | 277,646 | 149.450390 | 66181155 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| uniswap_v3 | WETH/DEGEN | 3000 | 273,563 | 2,596,969.926381 | 66181155 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/USDC | 100 | 267,838 | 1,376.506061 | 66181155 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | WETH/SPX | 10000 | 264,561 | 6,443.790165 | 66181155 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 2844 | 258,496 | 64.211568 | 66181155 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 28853 ; routes examinées : 319550296 ; candidats optimisés : 452667 ; net attendu > 0 : 4196 ; dernier cycle 224.1 ms
- Rejets (moteur) : {'spread_below_threshold': 305707754, 'liquidity_below_min': 6351206, 'negative_expected_net': 448471, 'borrow_bound_too_small': 188911, 'cycle_budget_exhausted': 68614, 'pool_quarantined': 56092, 'unquotable': 1026}
- Enregistrements de la session : 278757 ; net attendu > 0 : 2518 ; simulés (eth_call de la vraie tx) : 143 (ok 103, échec 40) ; étiquettes ghost N+1 : 80/123 positives
- Décisions : {'REJECTED': 278757} ; motifs de rejet : {'below_safety_margin': 1298, 'negative_expected_net': 276239, 'p_lower_below_threshold': 2146, 'price_impact': 138, 'reliability_not_demonstrated': 372, 'sim_below_estimate': 32, 'simulated_net_nonpositive': 9, 'simulation_failed': 40, 'stale_data': 138}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66171024 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 1,068.994940 USDC | 118.168358 USDC | 0.000000 USDC | 0.001423 USDC | 118.166935 USDC (108.7136 €) | — | 1,105.40 | 0.002 (n=4) | REJECTED | reliability_not_demonstrated |
| 66171024 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.984664 WETH | 0.108846 WETH | 0.000000 WETH | 0.000001 WETH | 0.108845 WETH (107.7365 €) | 0.188813 WETH | 1,105.40 | 0.002 (n=4) | REJECTED | reliability_not_demonstrated |
| 66171024 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→AERO→[uniswap_v3]→USDC | 590.408652 USDC | 109.659117 USDC | 0.000000 USDC | 0.001115 USDC | 109.658002 USDC (100.8854 €) | — | 1,857.32 | 0.059 (n=48) | REJECTED | p_lower_below_threshold(0.06<0.75) |
| 66171024 | WETH→[aerodrome_slipstream]→AERO→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.543537 WETH | 0.100953 WETH | 0.000000 WETH | 0.000001 WETH | 0.100952 WETH (99.9241 €) | 0.104062 WETH | 1,857.32 | 0.059 (n=48) | REJECTED | p_lower_below_threshold(0.06<0.75) |
| 66171024 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC | 499.786956 USDC | 92.781026 USDC | 0.000000 USDC | 0.001196 USDC | 92.779830 USDC (85.3574 €) | — | 1,856.39 | 0.019 (n=42) | REJECTED | p_lower_below_threshold(0.02<0.75) |
| 66171024 | WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.460375 WETH | 0.085464 WETH | 0.000000 WETH | 0.000001 WETH | 0.085463 WETH (84.5929 €) | 0.088097 WETH | 1,856.39 | 0.019 (n=42) | REJECTED | p_lower_below_threshold(0.02<0.75) |
| 66171024 | USDC→[uniswap_v2]→WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC | 444.665873 USDC | 84.160573 USDC | 0.000000 USDC | 0.001141 USDC | 84.159432 USDC (77.4267 €) | — | 1,892.64 | — (n=0) | REJECTED | reliability_not_demonstrated |
| 66171024 | WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC→[uniswap_v2]→WETH | 0.402168 WETH | 0.076117 WETH | 0.000000 WETH | 0.000001 WETH | 0.076116 WETH (75.3408 €) | — | 1,892.65 | — (n=0) | REJECTED | reliability_not_demonstrated |
| 66171024 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 709.467384 USDC | 68.088135 USDC | 0.000000 USDC | 0.000905 USDC | 68.087230 USDC (62.6403 €) | — | 959.69 | 0.000 (n=16) | REJECTED | reliability_not_demonstrated |
| 66171024 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.653699 WETH | 0.062736 WETH | 0.000000 WETH | 0.000001 WETH | 0.062735 WETH (62.0962 €) | — | 959.70 | 0.000 (n=16) | REJECTED | reliability_not_demonstrated |
| 66171024 | USDC→[uniswap_v2]→WETH→[aerodrome_slipstream]→USDC | 604.252119 USDC | 60.021475 USDC | 0.000000 USDC | 0.000850 USDC | 60.020625 USDC (55.2190 €) | — | 993.30 | 0.006 (n=1) | REJECTED | reliability_not_demonstrated |
| 66171024 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDT→[uniswap_v3]→USDC | 321.370935 USDC | 59.165684 USDC | 0.000000 USDC | 0.001169 USDC | 59.164515 USDC (54.4314 €) | — | 1,841.00 | 0.059 (n=48) | REJECTED | p_lower_below_threshold(0.06<0.75) |
| 66171024 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v2]→WETH | 0.549693 WETH | 0.054602 WETH | 0.000000 WETH | 0.000001 WETH | 0.054602 WETH (54.0455 €) | — | 993.31 | 0.006 (n=1) | REJECTED | reliability_not_demonstrated |
| 66171024 | WETH→[uniswap_v3]→USDT→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.296129 WETH | 0.054519 WETH | 0.000000 WETH | 0.000001 WETH | 0.054517 WETH (53.9621 €) | — | 1,841.00 | 0.059 (n=48) | REJECTED | p_lower_below_threshold(0.06<0.75) |
| 66171024 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 300.125590 USDC | 57.908889 USDC | 0.000000 USDC | 0.001063 USDC | 57.907826 USDC (53.2752 €) | — | 1,929.45 | 0.010 (n=29) | REJECTED | reliability_not_demonstrated |
| 66171024 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.276436 WETH | 0.053338 WETH | 0.000000 WETH | 0.000001 WETH | 0.053337 WETH (52.7937 €) | — | 1,929.45 | 0.010 (n=29) | REJECTED | reliability_not_demonstrated |
| 66171024 | USDC→[uniswap_v2]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 265.489677 USDC | 52.194571 USDC | 0.000000 USDC | 0.001007 USDC | 52.193564 USDC (48.0181 €) | — | 1,965.94 | 0.001 (n=6) | REJECTED | reliability_not_demonstrated |
| 66171024 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[uniswap_v2]→WETH | 0.239822 WETH | 0.047148 WETH | 0.000000 WETH | 0.000001 WETH | 0.047148 WETH (46.6673 €) | — | 1,965.94 | 0.001 (n=6) | REJECTED | reliability_not_demonstrated |
| 66171024 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→VIRTUAL→[aerodrome]→USDC | 216.389666 USDC | 42.722300 USDC | 0.000000 USDC | 0.001063 USDC | 42.721237 USDC (39.3035 €) | — | 1,974.27 | 0.010 (n=29) | REJECTED | reliability_not_demonstrated |
| 66171024 | WETH→[uniswap_v3]→VIRTUAL→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.199435 WETH | 0.039375 WETH | 0.000000 WETH | 0.000001 WETH | 0.039374 WETH (38.9729 €) | — | 1,974.27 | 0.010 (n=29) | REJECTED | reliability_not_demonstrated |
| 66171024 | USDC→[uniswap_v2]→WETH→[uniswap_v3]→VIRTUAL→[aerodrome]→USDC | 203.272168 USDC | 40.876819 USDC | 0.000000 USDC | 0.001007 USDC | 40.875812 USDC (37.6057 €) | — | 2,010.89 | 0.001 (n=6) | REJECTED | reliability_not_demonstrated |
| 66171024 | WETH→[uniswap_v3]→VIRTUAL→[aerodrome]→USDC→[uniswap_v2]→WETH | 0.185659 WETH | 0.037335 WETH | 0.000000 WETH | 0.000001 WETH | 0.037334 WETH (36.9538 €) | — | 2,010.89 | 0.001 (n=6) | REJECTED | reliability_not_demonstrated |
| 66171024 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC | 143.443021 USDC | 26.733151 USDC | 0.000000 USDC | 0.001115 USDC | 26.732036 USDC (24.5935 €) | — | 1,863.60 | 0.059 (n=48) | REJECTED | p_lower_below_threshold(0.06<0.75) |
| 66171024 | WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.132235 WETH | 0.024644 WETH | 0.000000 WETH | 0.000001 WETH | 0.024643 WETH (24.3923 €) | — | 1,863.60 | 0.059 (n=48) | REJECTED | p_lower_below_threshold(0.06<0.75) |
| 66171024 | USDC→[uniswap_v2]→WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC | 137.419966 USDC | 26.109150 USDC | 0.000000 USDC | 0.001059 USDC | 26.108091 USDC (24.0194 €) | — | 1,899.88 | — (n=0) | REJECTED | reliability_not_demonstrated |

## Fiabilité et décision
- Observations ghost : 8989 ; taux observé 0.242 ; borne inférieure crédible (0.9) 0.236 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ✅ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
