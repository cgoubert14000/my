# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T10:38:32+00:00 ; durée 310.76 min ; blocs 66290424 → 66383660 (16217 vus)

## Connexion
- Requêtes RPC : 145505 ; erreurs : 38 ; latence p50/p95 : 464.2/1,303.1 ms
- Rafraîchissements d'état : 16217 ; âge des données au dernier bloc : 5.58 s ; changements de frais LP observés (pools à frais dynamiques) : 14166
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 36678 ; cycles déclenchés par événement : 10888 ; avance médiane sur le rafraîchissement multicall : 360 ms
- Gaz : base fee 0.058782 gwei ; prix ETH (pool le plus profond) : 1,404.14 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 370 pools, 228 jetons, 11366 routes
- Par DEX : uniswap_v3 105, aerodrome 155, aerodrome_slipstream 76, pancakeswap_v3 24, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3538 (énumérés 230, par paires 0), mesurés 373, sous le plancher de 10000.0 $ : 3 → gardés 370 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1412.148764, 'cbBTC': 45035.840348, 'AERO': 0.31355}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,521,384 | 1,404.142073 | 66383660 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,110,382 | 0.031684 | 66383660 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,047,736 | 62.202498 | 66383660 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,878,706 | 0.031762 | 66383660 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,354,488 | 1,407.776480 | 66383660 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,606,118 | 0.000023 | 66383660 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,828,289 | 0.031690 | 66383660 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,493,376 | 1,407.453186 | 66383660 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,367,697 | 3.275356 | 66383660 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,305,958 | 1.000032 | 66383660 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,054,758 | 43,691.375576 | 66383660 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 1448 | 1,795,473 | 1,406.881214 | 66383660 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,463,772 | 0.853160 | 66383660 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 3000 | 1,417,641 | 0.031774 | 66383660 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,296,349 | 1,188,085.276771 | 66383660 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,094,278 | 14.934878 | 66383660 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,081,600 | 62.383581 | 66383660 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,071,781 | 0.000000 | 66383660 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,040,946 | 89.677448 | 66383660 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,001,766 | 1,405.403675 | 66383660 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | USDC/VVV | 3000 | 995,982 | 0.044226 | 66383660 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 980,829 | 0.000023 | 66383660 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 888,349 | 0.005639 | 66383660 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| uniswap_v3 | USDC/cbBTC | 3000 | 853,038 | 0.000023 | 66383660 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 845,078 | 440.390310 | 66383660 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 827,208 | 0.000023 | 66383660 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/AERO | 3000 | 772,437 | 4,597.728356 | 66383660 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 769,217 | 13,903.786896 | 66383660 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 737,477 | 31,115,321.839850 | 66383660 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 681,339 | 0.000000 | 66383660 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome | USDC/NOCK | 3000 | 673,263 | 94.533473 | 66383660 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 646,060 | 548,456.216188 | 66383660 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 622,270 | 22,908,370.105749 | 66383660 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 616,288 | 0.010834 | 66383660 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | WETH/USDC | 3000 | 590,662 | 1,405.846919 | 66383660 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 587,181 | 0.001690 | 66383660 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 581,453 | 0.031856 | 66383660 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 546,934 | 0.081101 | 66383660 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 5155 | 510,080 | 38.729491 | 66383660 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 476,158 | 1,407.760932 | 66383660 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/wstETH | 3000 | 475,364 | 0.803012 | 66383660 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 457,631 | 4,506,732.705321 | 66383660 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | WETH/USDC | 10000 | 411,979 | 1,395.587048 | 66383660 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| aerodrome | WETH/AERO | 10000 | 409,289 | 4,595.569934 | 66383660 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4040 | 402,086 | 551,712.768270 | 66383660 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/MORPHO | 3000 | 401,157 | 1,038.981350 | 66383660 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 399,611 | 0.201701 | 66383660 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 395,367 | 0.020929 | 66383660 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v2 | WETH/NPC | 3000 | 392,575 | 164,516.539564 | 66383660 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 359,774 | 0.031708 | 66383660 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/MAI (stable) | 3000 | 348,859 | 1.361247 | 66383660 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/UNI | 10000 | 317,366 | 369.195479 | 66383660 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 310,189 | 1.722947 | 66383660 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 309,571 | 0.000007 | 66383660 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 300,092 | 0.037447 | 66383660 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 284,202 | 1.006131 | 66383660 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 280,382 | 6,134.637118 | 66383660 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 277,099 | 2,704,247.708432 | 66383660 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2826 | 269,701 | 62.232350 | 66383660 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | USDC/REPPO | 3000 | 269,007 | 155.624936 | 66383660 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |

## Recherche d'opportunités
- Cycles : 27104 ; routes examinées : 303824546 ; candidats optimisés : 148053 ; net attendu > 0 : 218 ; dernier cycle 1201.3 ms
- Rejets (moteur) : {'spread_below_threshold': 292733803, 'liquidity_below_min': 7112215, 'negative_expected_net': 147835, 'borrow_bound_too_small': 39275, 'cycle_budget_exhausted': 703}
- Enregistrements de la session : 29160 ; net attendu > 0 : 146 ; simulés (eth_call de la vraie tx) : 11 (ok 9, échec 2) ; étiquettes ghost N+1 : 9/11 positives
- Décisions : {'REJECTED': 29160} ; motifs de rejet : {'below_safety_margin': 44, 'negative_expected_net': 29014, 'p_lower_below_threshold': 120, 'reliability_not_demonstrated': 26, 'simulation_failed': 2, 'stale_data': 8}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66382954 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC | 78.808304 USDC | 0.371192 USDC | 0.000000 USDC | 0.036385 USDC | 0.334807 USDC (0.3080 €) | — | 42.48 | 0.098 (n=69) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 66382954 | WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.056867 WETH | 0.000268 WETH | 0.000000 WETH | 0.000026 WETH | 0.000242 WETH (0.3079 €) | 0.000242 WETH | 42.48 | 0.098 (n=69) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 66382954 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC | 77.672134 USDC | 0.369964 USDC | 0.000000 USDC | 0.036385 USDC | 0.333579 USDC (0.3069 €) | — | 42.95 | 0.040 (n=71) | REJECTED | p_lower_below_threshold(0.04<0.75) |
| 66382954 | WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.056059 WETH | 0.000267 WETH | 0.000000 WETH | 0.000026 WETH | 0.000241 WETH (0.3067 €) | 0.000241 WETH | 42.92 | 0.040 (n=71) | REJECTED | p_lower_below_threshold(0.04<0.75) |
| 66382954 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC | 72.917890 USDC | 0.317890 USDC | 0.000000 USDC | 0.036385 USDC | 0.281505 USDC (0.2590 €) | — | 38.61 | 0.040 (n=71) | REJECTED | p_lower_below_threshold(0.04<0.75) |
| 66382954 | WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.052627 WETH | 0.000229 WETH | 0.000000 WETH | 0.000026 WETH | 0.000203 WETH (0.2586 €) | 0.000203 WETH | 38.56 | 0.040 (n=71) | REJECTED | p_lower_below_threshold(0.04<0.75) |
| 66382954 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC | 71.397379 USDC | 0.309549 USDC | 0.000000 USDC | 0.036385 USDC | 0.273164 USDC (0.2513 €) | — | 38.26 | 0.098 (n=69) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 66382954 | WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.051549 WETH | 0.000223 WETH | 0.000000 WETH | 0.000026 WETH | 0.000197 WETH (0.2509 €) | — | 38.19 | 0.098 (n=69) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 66382954 | USDC→[sushiswap_v3]→WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC | 63.750572 USDC | 0.296282 USDC | 0.000000 USDC | 0.038134 USDC | 0.258148 USDC (0.2375 €) | — | 40.49 | 0.040 (n=71) | REJECTED | p_lower_below_threshold(0.04<0.75) |
| 66382954 | WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC→[sushiswap_v3]→WETH | 0.045904 WETH | 0.000213 WETH | 0.000000 WETH | 0.000028 WETH | 0.000186 WETH (0.2369 €) | — | 40.49 | 0.040 (n=71) | REJECTED | p_lower_below_threshold(0.04<0.75) |
| 66382954 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC | 70.107810 USDC | 0.292056 USDC | 0.000000 USDC | 0.036385 USDC | 0.255671 USDC (0.2352 €) | — | 36.47 | 0.040 (n=71) | REJECTED | p_lower_below_threshold(0.04<0.75) |
| 66382954 | WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.050636 WETH | 0.000210 WETH | 0.000000 WETH | 0.000026 WETH | 0.000184 WETH (0.2348 €) | — | 36.38 | 0.040 (n=71) | REJECTED | p_lower_below_threshold(0.04<0.75) |
| 66382954 | USDC→[uniswap_v2]→WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC | 66.963653 USDC | 0.274806 USDC | 0.000000 USDC | 0.032809 USDC | 0.241997 USDC (0.2226 €) | — | 36.14 | — (n=0) | REJECTED | reliability_not_demonstrated |
| 66382954 | WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC→[uniswap_v2]→WETH | 0.048350 WETH | 0.000198 WETH | 0.000000 WETH | 0.000024 WETH | 0.000174 WETH (0.2222 €) | — | 36.05 | — (n=0) | REJECTED | reliability_not_demonstrated |
| 66382954 | USDC→[aerodrome]→WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC | 66.338536 USDC | 0.275517 USDC | 0.000000 USDC | 0.034796 USDC | 0.240721 USDC (0.2215 €) | — | 36.29 | 0.016 (n=130) | REJECTED | p_lower_below_threshold(0.02<0.75) |
| 66382954 | WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC→[aerodrome]→WETH | 0.047802 WETH | 0.000198 WETH | 0.000000 WETH | 0.000025 WETH | 0.000173 WETH (0.2210 €) | — | 36.27 | 0.016 (n=130) | REJECTED | p_lower_below_threshold(0.02<0.75) |
| 66382954 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC | 57.628507 USDC | 0.195986 USDC | 0.000000 USDC | 0.036385 USDC | 0.159601 USDC (0.1468 €) | — | 27.69 | 0.040 (n=71) | REJECTED | p_lower_below_threshold(0.04<0.75) |
| 66382954 | WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.041554 WETH | 0.000141 WETH | 0.000000 WETH | 0.000026 WETH | 0.000115 WETH (0.1463 €) | — | 27.62 | 0.040 (n=71) | REJECTED | p_lower_below_threshold(0.04<0.75) |
| 66382954 | WETH→[uniswap_v3]→VIRTUAL→[aerodrome]→cbBTC→[uniswap_v3]→WETH | 0.046130 WETH | 0.000136 WETH | 0.000000 WETH | 0.000024 WETH | 0.000112 WETH (0.1432 €) | — | 24.36 | 0.016 (n=130) | REJECTED | p_lower_below_threshold(0.02<0.75) |
| 66382954 | cbBTC→[uniswap_v3]→WETH→[uniswap_v3]→VIRTUAL→[aerodrome]→cbBTC | 0.001395 cbBTC | 0.000004 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000004 cbBTC (0.1427 €) | — | 25.66 | 0.016 (n=130) | REJECTED | p_lower_below_threshold(0.02<0.75) |
| 66382954 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC | 26.288158 USDC | 0.187878 USDC | 0.000000 USDC | 0.036385 USDC | 0.151493 USDC (0.1394 €) | — | 57.63 | 0.097 (n=53) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 66382954 | WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.018953 WETH | 0.000135 WETH | 0.000000 WETH | 0.000026 WETH | 0.000109 WETH (0.1392 €) | — | 57.61 | 0.097 (n=53) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 66382954 | WETH→[uniswap_v3]→VIRTUAL→[aerodrome]→cbBTC→[pancakeswap_v3]→WETH | 0.045399 WETH | 0.000130 WETH | 0.000000 WETH | 0.000024 WETH | 0.000106 WETH (0.1356 €) | — | 23.43 | 0.220 (n=28) | REJECTED | reliability_not_demonstrated |
| 66382954 | cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→VIRTUAL→[aerodrome]→cbBTC | 0.001384 cbBTC | 0.000004 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000003 cbBTC (0.1355 €) | — | 24.57 | 0.220 (n=28) | REJECTED | reliability_not_demonstrated |
| 66382954 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→VIRTUAL→[uniswap_v3]→USDC | 28.570794 USDC | 0.158443 USDC | 0.000000 USDC | 0.036385 USDC | 0.122058 USDC (0.1123 €) | — | 42.72 | 0.040 (n=71) | REJECTED | p_lower_below_threshold(0.04<0.75) |

## Fiabilité et décision
- Observations ghost : 9009 ; taux observé 0.244 ; borne inférieure crédible (0.9) 0.238 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.8% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
