# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T02:48:16+00:00 ; durée 189.79 min ; blocs 66185642 → 66242579 (18393 vus)

## Connexion
- Requêtes RPC : 140276 ; erreurs : 2 ; latence p50/p95 : 324.7/1,057.0 ms
- Rafraîchissements d'état : 18393 ; âge des données au dernier bloc : 5.26 s ; changements de frais LP observés (pools à frais dynamiques) : 19682
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 72441 ; cycles déclenchés par événement : 13223 ; avance médiane sur le rafraîchissement multicall : 234 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,369.95 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 369 pools, 227 jetons, 10514 routes
- Par DEX : uniswap_v3 107, aerodrome 156, aerodrome_slipstream 73, pancakeswap_v3 23, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3529 (énumérés 230, par paires 0), mesurés 374, sous le plancher de 10000.0 $ : 5 → gardés 369 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1403.510066, 'cbBTC': 44439.295172, 'AERO': 0.308198}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 70,626,380 | 1,369.950407 | 66242594 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,665,516 | 0.031424 | 66242594 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,801,620 | 0.031494 | 66242594 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 5,704,797 | 66.542696 | 66242594 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 4,725,337 | 1,373.417093 | 66242594 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,036,180 | 0.000023 | 66242594 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,807,325 | 0.031418 | 66242594 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,538,880 | 1,373.050224 | 66242594 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,415,487 | 3.316738 | 66242594 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,235,174 | 1.000075 | 66242594 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 1,971,709 | 45,166.760177 | 66242594 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 278 | 1,759,135 | 1,372.885895 | 66242594 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2565 | 1,409,460 | 0.031476 | 66242594 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,261,744 | 1,193,812.576541 | 66242594 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,107,494 | 14.484683 | 66242594 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,043,548 | 0.000000 | 66242594 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,040,948 | 89.677145 | 66242594 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | WETH/VVV | 10000 | 1,013,258 | 66.312276 | 66242594 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 961,374 | 0.000023 | 66242594 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/VVV | 3000 | 930,905 | 0.048405 | 66242594 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 887,413 | 1,369.949968 | 66242594 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | USDC/cbBTC | 3000 | 866,117 | 0.000023 | 66242594 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | CLANKER/WETH | 10000 | 859,872 | 0.005510 | 66242594 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 820,635 | 449.531734 | 66242594 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 810,135 | 0.000023 | 66242594 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/AERO | 3000 | 759,596 | 4,552.763752 | 66242594 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 747,635 | 14,294.992364 | 66242594 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 714,891 | 31,622,640.274328 | 66242594 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 680,114 | 92.638362 | 66242594 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 644,942 | 0.000000 | 66242594 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 626,165 | 559,052.879973 | 66242594 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 618,821 | 0.010925 | 66242594 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 613,338 | 22,497,215.213553 | 66242594 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | WETH/USDC | 3000 | 583,476 | 1,370.384472 | 66242594 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| pancakeswap_v3 | QUID/USDC | 100 | 580,950 | 0.031813 | 66242594 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 574,768 | 0.001675 | 66242594 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 537,857 | 0.079026 | 66242594 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4565 | 496,490 | 39.998194 | 66242594 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 463,044 | 0.805594 | 66242594 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| pancakeswap_v3 | WETH/USDC | 500 | 461,265 | 1,373.179840 | 66242594 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 444,873 | 4,539,339.166280 | 66242594 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | WETH/USDC | 10000 | 404,898 | 1,376.404480 | 66242594 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| aerodrome | WETH/AERO | 10000 | 401,790 | 4,518.882033 | 66242594 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/MORPHO | 3000 | 398,404 | 1,000.914256 | 66242594 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | FLOCK/USDC | 3000 | 390,237 | 0.020554 | 66242594 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | TIG/USDC | 10000 | 389,654 | 0.189340 | 66242594 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome_slipstream | WETH/BRETT | 4076 | 388,319 | 556,543.521438 | 66242594 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v2 | WETH/NPC | 3000 | 377,924 | 168,952.602636 | 66242594 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| aerodrome | USDC/MAI (stable) | 3000 | 348,857 | 1.361260 | 66242594 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/cbZEC | 10000 | 328,189 | 1.721110 | 66242594 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 305,657 | 0.000007 | 66242594 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/UNI | 10000 | 304,209 | 376.448732 | 66242594 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | AWE/USDC | 3000 | 294,099 | 0.035966 | 66242594 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/REPPO | 3000 | 275,369 | 150.933745 | 66242594 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome | WETH/SPX | 10000 | 273,199 | 6,150.613028 | 66242594 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 271,990 | 2,672,568.849862 | 66242594 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/USDT | 100 | 263,178 | 1.002433 | 66242594 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/USDC | 100 | 262,803 | 1,372.880541 | 66242594 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | DOLA/USDC (stable) | 3000 | 257,755 | 0.719107 | 66242594 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | WETH/VVV | 2727 | 257,303 | 66.509231 | 66242594 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 31615 ; routes examinées : 332273942 ; candidats optimisés : 122963 ; net attendu > 0 : 341 ; dernier cycle 353.5 ms
- Rejets (moteur) : {'spread_below_threshold': 308465493, 'liquidity_below_min': 13255173, 'negative_expected_net': 122622, 'borrow_bound_too_small': 84552, 'cycle_budget_exhausted': 2264}
- Enregistrements de la session : 6814 ; net attendu > 0 : 232 ; simulés (eth_call de la vraie tx) : 9 (ok 9, échec 0) ; étiquettes ghost N+1 : 9/9 positives
- Décisions : {'REJECTED': 6814} ; motifs de rejet : {'below_safety_margin': 83, 'negative_expected_net': 6582, 'p_lower_below_threshold': 214, 'reliability_not_demonstrated': 18, 'sim_below_estimate': 3}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66212565 | cbBTC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.014692 cbBTC | 0.000044 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000043 cbBTC (1.7563 €) | — | 29.57 | 0.000 (n=25) | REJECTED | reliability_not_demonstrated |
| 66212565 | WETH→[aerodrome_slipstream]→cbBTC→[uniswap_v3]→WETH | 0.468800 WETH | 0.001404 WETH | 0.000000 WETH | 0.000029 WETH | 0.001375 WETH (1.7554 €) | 0.001286 WETH | 29.33 | 0.000 (n=25) | REJECTED | sim_below_estimate(1315167177001663<1403822823463710), reliability_not_demonstrated |
| 66212565 | cbBTC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.014154 cbBTC | 0.000036 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000035 cbBTC (1.4196 €) | — | 24.81 | 0.000 (n=25) | REJECTED | reliability_not_demonstrated |
| 66212565 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→WETH | 0.458648 WETH | 0.001134 WETH | 0.000000 WETH | 0.000023 WETH | 0.001111 WETH (1.4188 €) | 0.001025 WETH | 24.23 | 0.000 (n=25) | REJECTED | sim_below_estimate(1047514461831054<1134205058199198), reliability_not_demonstrated |
| 66212565 | USDC→[pancakeswap_v3]→cbBTC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 226.563724 USDC | 0.891347 USDC | 0.000000 USDC | 0.039801 USDC | 0.851546 USDC (0.7834 €) | — | 37.59 | 0.087 (n=68) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 66212565 | cbBTC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.005018 cbBTC | 0.000019 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000018 cbBTC (0.7484 €) | — | 36.83 | 0.087 (n=68) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 66223981 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 1,206.497266 USDC | 0.699604 USDC | 0.000000 USDC | 0.008131 USDC | 0.691473 USDC (0.6362 €) | — | 5.73 | 0.094 (n=125) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 66223981 | cbBTC→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.027841 cbBTC | 0.000016 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000016 cbBTC (0.6361 €) | — | 5.74 | 0.094 (n=125) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 66212565 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC→[uniswap_v3]→WETH | 0.117974 WETH | 0.000330 WETH | 0.000000 WETH | 0.000029 WETH | 0.000302 WETH (0.3851 €) | 0.000317 WETH | 25.57 | 0.087 (n=68) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 66201562 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.141995 WETH | 0.000088 WETH | 0.000000 WETH | 0.000011 WETH | 0.000076 WETH (0.0992 €) | 0.000076 WETH | 5.38 | 0.235 (n=1351) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66201562 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.004408 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0990 €) | — | 5.42 | 0.235 (n=1351) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66201562 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 203.869278 USDC | 0.123760 USDC | 0.000000 USDC | 0.016220 USDC | 0.107540 USDC (0.0989 €) | — | 5.27 | 0.235 (n=1351) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66201562 | cbBTC→[aerodrome_slipstream]→AERO→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.002287 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0941 €) | — | 9.92 | 0.161 (n=251) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66201562 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→AERO→[uniswap_v3]→USDC | 111.310521 USDC | 0.118456 USDC | 0.000000 USDC | 0.016220 USDC | 0.102236 USDC (0.0941 €) | — | 9.18 | 0.161 (n=251) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66201562 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 138.905098 USDC | 0.101754 USDC | 0.000000 USDC | 0.012274 USDC | 0.089480 USDC (0.0823 €) | — | 6.44 | 0.080 (n=523) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 66201562 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.002848 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0820 €) | — | 6.95 | 0.080 (n=523) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 66201562 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.095453 WETH | 0.000059 WETH | 0.000000 WETH | 0.000011 WETH | 0.000048 WETH (0.0623 €) | 0.000048 WETH | 5.02 | 0.124 (n=12) | REJECTED | reliability_not_demonstrated |
| 66201562 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.002846 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0617 €) | — | 5.24 | 0.124 (n=12) | REJECTED | reliability_not_demonstrated |
| 66201562 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 137.068323 USDC | 0.083638 USDC | 0.000000 USDC | 0.016928 USDC | 0.066710 USDC (0.0614 €) | — | 4.87 | 0.124 (n=12) | REJECTED | reliability_not_demonstrated |
| 66201562 | cbBTC→[pancakeswap_v3]→WETH→[uniswap_v2]→USDC→[pancakeswap_v3]→cbBTC | 0.002915 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0477 €) | — | 3.94 | 0.156 (n=2) | REJECTED | reliability_not_demonstrated |
| 66201562 | WETH→[uniswap_v2]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.083908 WETH | 0.000047 WETH | 0.000000 WETH | 0.000010 WETH | 0.000036 WETH (0.0474 €) | 0.000036 WETH | 4.35 | 0.156 (n=2) | REJECTED | reliability_not_demonstrated |
| 66201562 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[uniswap_v2]→USDC | 116.806093 USDC | 0.066252 USDC | 0.000000 USDC | 0.014772 USDC | 0.051480 USDC (0.0474 €) | — | 4.41 | 0.156 (n=2) | REJECTED | reliability_not_demonstrated |
| 66201562 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC | 0.002435 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0456 €) | — | 4.52 | 0.200 (n=144) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 66201562 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.078912 WETH | 0.000046 WETH | 0.000000 WETH | 0.000011 WETH | 0.000035 WETH (0.0453 €) | — | 4.42 | 0.200 (n=144) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 66201562 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 114.962216 USDC | 0.064553 USDC | 0.000000 USDC | 0.015576 USDC | 0.048977 USDC (0.0451 €) | — | 4.26 | 0.200 (n=144) | REJECTED | p_lower_below_threshold(0.20<0.75) |

## Fiabilité et décision
- Observations ghost : 8998 ; taux observé 0.243 ; borne inférieure crédible (0.9) 0.237 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.7% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
