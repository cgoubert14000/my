# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-04T22:54:06+00:00 ; durée 300.71 min ; blocs 66082095 → 66172310 (17104 vus)

## Connexion
- Requêtes RPC : 176311 ; erreurs : 158 ; latence p50/p95 : 557.0/1,321.5 ms
- Rafraîchissements d'état : 17104 ; âge des données au dernier bloc : 7.74 s ; changements de frais LP observés (pools à frais dynamiques) : 20496
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 48116 ; cycles déclenchés par événement : 9431 ; avance médiane sur le rafraîchissement multicall : 405 ms
- Gaz : base fee 0.445291 gwei ; prix ETH (pool le plus profond) : 1,396.15 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 389 pools, 235 jetons, 11206 routes
- Par DEX : uniswap_v3 114, aerodrome 160, aerodrome_slipstream 79, pancakeswap_v3 25, uniswap_v2 9, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 137 (rejetés 2) → 542 jetons ; pools candidats 3549 (énumérés 238, par paires 0), mesurés 391, sous le plancher de 10000.0 $ : 2 → gardés 389 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1550.225142, 'cbBTC': 50327.750798, 'AERO': 0.350954}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,438,970 | 1,396.108755 | 66172333 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,990,197 | 0.030825 | 66172333 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 5,827,498 | 66.232788 | 66172333 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,762,414 | 0.030795 | 66172333 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,837,879 | 1,396.734989 | 66172333 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,244,362 | 0.000022 | 66172333 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,186,596 | 0.030845 | 66172333 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,525,622 | 1,397.365022 | 66172333 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,468,743 | 3.183573 | 66172333 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,381,798 | 1.000001 | 66172333 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,009,849 | 45,147.610321 | 66172333 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 2000 | 1,794,240 | 1,395.876659 | 66172333 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,463,266 | 0.851577 | 66172333 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2570 | 1,449,925 | 0.030780 | 66172333 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,277,697 | 1,209,150.296816 | 66172333 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,050,030 | 0.000000 | 66172333 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,041,054 | 89.658815 | 66172333 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | WETH/VVV | 10000 | 1,038,432 | 65.867735 | 66172333 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,027,029 | 17.843863 | 66172333 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 988,358 | 0.000022 | 66172333 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/VVV | 3000 | 972,017 | 0.047235 | 66172333 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | USDC/cbBTC | 3000 | 913,615 | 0.000022 | 66172333 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v2 | WETH/USDC | 3000 | 894,370 | 1,398.363287 | 66172333 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | CLANKER/WETH | 10000 | 853,261 | 0.005405 | 66172333 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 845,075 | 428.085050 | 66172333 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 841,187 | 0.000022 | 66172333 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/AERO | 3000 | 787,568 | 4,425.671690 | 66172333 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 786,546 | 13,876.362907 | 66172333 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 728,847 | 31,563,454.774286 | 66172333 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 659,296 | 98.581055 | 66172333 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 648,425 | 0.000000 | 66172333 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 641,420 | 550,951.115189 | 66172333 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 636,293 | 0.011520 | 66172333 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 631,647 | 22,076,143.111493 | 66172333 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 619,957 | 0.035152 | 66172333 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/MORPHO | 3000 | 618,755 | 967.320750 | 66172333 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/USDC | 3000 | 590,093 | 1,394.481949 | 66172333 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 560,137 | 0.001472 | 66172333 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 531,482 | 0.077719 | 66172333 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 5325 | 514,636 | 38.282209 | 66172333 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 494,021 | 1,398.145697 | 66172333 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/wstETH | 3000 | 469,559 | 0.813651 | 66172333 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 448,394 | 4,636,676.303043 | 66172333 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 424,227 | 0.224844 | 66172333 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/AERO | 10000 | 414,150 | 4,399.534138 | 66172333 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/USDC | 10000 | 409,857 | 1,391.753544 | 66172333 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| uniswap_v3 | FLOCK/USDC | 3000 | 399,519 | 0.021252 | 66172333 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4040 | 398,521 | 547,195.797413 | 66172333 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v2 | WETH/NPC | 3000 | 377,703 | 175,611.108399 | 66172333 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| aerodrome | USDC/MAI (stable) | 3000 | 344,705 | 1.389802 | 66172333 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | WETH/MORPHO | 3277 | 335,082 | 967.797544 | 66172333 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| uniswap_v3 | WETH/cbZEC | 10000 | 328,027 | 1.527811 | 66172333 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 316,994 | 0.000007 | 66172333 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/UNI | 10000 | 313,563 | 368.463838 | 66172333 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | AWE/USDC | 3000 | 300,435 | 0.037532 | 66172333 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/REPPO | 3000 | 295,394 | 138.080755 | 66172333 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| uniswap_v3 | WETH/DEGEN | 3000 | 284,172 | 2,543,036.790089 | 66172333 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/USDC | 100 | 276,723 | 1,395.534509 | 66172333 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | WETH/SPX | 10000 | 276,367 | 6,242.535244 | 66172333 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 2790 | 262,043 | 66.228337 | 66172333 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 26534 ; routes examinées : 297340004 ; candidats optimisés : 444827 ; net attendu > 0 : 4195 ; dernier cycle 979.8 ms
- Rejets (moteur) : {'spread_below_threshold': 287445718, 'liquidity_below_min': 4580406, 'negative_expected_net': 440632, 'borrow_bound_too_small': 178782, 'cycle_budget_exhausted': 60488, 'pool_quarantined': 56092, 'unquotable': 500}
- Enregistrements de la session : 278661 ; net attendu > 0 : 2518 ; simulés (eth_call de la vraie tx) : 143 (ok 103, échec 40) ; étiquettes ghost N+1 : 80/123 positives
- Décisions : {'REJECTED': 278661} ; motifs de rejet : {'below_safety_margin': 1298, 'negative_expected_net': 276143, 'p_lower_below_threshold': 2146, 'price_impact': 138, 'reliability_not_demonstrated': 372, 'sim_below_estimate': 32, 'simulated_net_nonpositive': 9, 'simulation_failed': 40, 'stale_data': 138}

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
