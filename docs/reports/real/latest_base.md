# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-17T01:32:02+00:00 ; durée 326.22 min ; blocs 71305840 → 71403700 (21409 vus)

## Connexion
- Requêtes RPC : 198410 ; erreurs : 210 ; latence p50/p95 : 357.5/1,365.1 ms
- Rafraîchissements d'état : 21409 ; âge des données au dernier bloc : 7.74 s ; changements de frais LP observés (pools à frais dynamiques) : 10431
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 28573 ; cycles déclenchés par événement : 10445 ; avance médiane sur le rafraîchissement multicall : 317 ms
- Gaz : base fee 0.005002 gwei ; prix ETH (pool le plus profond) : 1,380.31 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 369 pools, 216 jetons, 11044 routes
- Par DEX : uniswap_v3 111, aerodrome 144, aerodrome_slipstream 79, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 121 (rejetés 2) → 526 jetons ; pools candidats 3476 (énumérés 222, par paires 0), mesurés 371, sous le plancher de 10000.0 $ : 2 → gardés 369 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1351.039769, 'cbBTC': 43775.502838, 'AERO': 0.325238}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 67,164,598 | 1,380.311014 | 71403720 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,786,937 | 0.030899 | 71403720 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,269,720 | 54.754814 | 71403720 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,852,059 | 0.030878 | 71403720 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,087,384 | 1,382.746428 | 71403720 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,882,251 | 0.000022 | 71403720 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,779,534 | 0.030886 | 71403720 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,413,974 | 1,382.989002 | 71403720 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,349,312 | 0.999960 | 71403720 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,293,553 | 3.044296 | 71403720 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,081,468 | 41,140.930007 | 71403720 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 224 | 1,690,292 | 1,382.821782 | 71403720 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,554,455 | 0.000022 | 71403720 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,291,302 | 1,157,085.488234 | 71403720 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,220,586 | 0.030896 | 71403720 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,194,438 | 0.039902 | 71403720 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,186,829 | 54.707476 | 71403720 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,073,429 | 84.332009 | 71403720 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,048,526 | 16.720244 | 71403720 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,015,229 | 1,379.550079 | 71403720 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 975,705 | 0.000000 | 71403720 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 962,139 | 0.006328 | 71403720 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 958,800 | 0.000022 | 71403720 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 862,882 | 0.873456 | 71403720 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 831,024 | 444.844124 | 71403720 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 768,136 | 4,200.797906 | 71403720 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 768,069 | 14,374.911529 | 71403720 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4550 | 735,122 | 25.467610 | 71403720 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 716,015 | 32,227,485.872761 | 71403720 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 696,816 | 0.000000 | 71403720 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 661,949 | 0.000022 | 71403720 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | ELSA/USDC | 100 | 628,376 | 0.102700 | 71403720 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/BRETT | 10000 | 628,325 | 566,640.531192 | 71403720 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| aerodrome | USDC/NOCK | 3000 | 613,209 | 92.694570 | 71403720 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | XDP/USDC | 100 | 611,477 | 0.010470 | 71403720 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 610,884 | 22,149,356.233460 | 71403720 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 600,396 | 0.033402 | 71403720 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 577,323 | 0.001608 | 71403720 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 568,679 | 1,021.547737 | 71403720 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 479,338 | 0.281788 | 71403720 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 471,066 | 0.000003 | 71403720 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 470,133 | 4,157,894.848860 | 71403720 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 466,871 | 0.799472 | 71403720 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | FLOCK/USDC | 3000 | 462,240 | 0.026082 | 71403720 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 401,919 | 4,176.773011 | 71403720 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 393,710 | 1,382.766714 | 71403720 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4043 | 390,004 | 569,290.717320 | 71403720 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/USDC | 3000 | 354,703 | 1,383.023622 | 71403720 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 346,608 | 355.618534 | 71403720 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 329,071 | 2.108564 | 71403720 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 325,569 | 0.000007 | 71403720 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 318,472 | 0.042174 | 71403720 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 316,896 | 1.000895 | 71403720 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71403720 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 274,765 | 5,758.600517 | 71403720 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 8409 | 266,063 | 54.781164 | 71403720 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 258,460 | 30.862306 | 71403720 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| uniswap_v3 | WETH/USDC | 100 | 250,994 | 1,382.951645 | 71403720 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | DOLA/USDC (stable) | 3000 | 250,803 | 0.691325 | 71403720 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/DEGEN | 3000 | 246,045 | 3,059,768.906817 | 71403720 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |

## Recherche d'opportunités
- Cycles : 31853 ; routes examinées : 350956232 ; candidats optimisés : 168000 ; net attendu > 0 : 32 ; dernier cycle 424.1 ms
- Rejets (moteur) : {'spread_below_threshold': 340006808, 'liquidity_below_min': 6259798, 'unquotable': 318628, 'pool_quarantined': 213066, 'negative_expected_net': 167968, 'borrow_bound_too_small': 32872, 'cycle_budget_exhausted': 162}
- Enregistrements de la session : 7531 ; net attendu > 0 : 32 ; simulés (eth_call de la vraie tx) : 12 (ok 0, échec 12) ; étiquettes ghost N+1 : 0/6 positives
- Décisions : {'REJECTED': 7531} ; motifs de rejet : {'below_safety_margin': 2, 'negative_expected_net': 7499, 'p_lower_below_threshold': 32, 'price_impact': 32, 'simulation_failed': 12}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 71350608 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000023 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0012 €) | — | 13.25 | 0.041 (n=51) | REJECTED | price_impact(206bps>150.0), p_lower_below_threshold(0.04<0.75) |
| 71350608 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000023 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0012 €) | — | 13.25 | 0.041 (n=51) | REJECTED | price_impact(206bps>150.0), p_lower_below_threshold(0.04<0.75) |
| 71350307 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000023 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0012 €) | — | 13.25 | 0.042 (n=50) | REJECTED | price_impact(206bps>150.0), p_lower_below_threshold(0.04<0.75) |
| 71350307 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000023 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0012 €) | — | 13.25 | 0.042 (n=50) | REJECTED | price_impact(206bps>150.0), p_lower_below_threshold(0.04<0.75) |
| 71350307 | WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC→[pancakeswap_v3]→WETH | 0.000737 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0011 €) | — | 11.64 | 0.042 (n=50) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.04<0.75) |
| 71350307 | WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC→[pancakeswap_v3]→WETH | 0.000737 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0011 €) | — | 11.64 | 0.042 (n=50) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.04<0.75) |
| 71350608 | WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC→[pancakeswap_v3]→WETH | 0.000737 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0011 €) | — | 11.43 | 0.041 (n=51) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.04<0.75) |
| 71350608 | WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC→[pancakeswap_v3]→WETH | 0.000737 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0011 €) | — | 11.43 | 0.041 (n=51) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.04<0.75) |
| 71350608 | WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC→[aerodrome_slipstream]→WETH | 0.000737 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0009 €) | — | 10.20 | 0.080 (n=234) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.08<0.75) |
| 71350608 | WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC→[aerodrome_slipstream]→WETH | 0.000737 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0009 €) | — | 10.19 | 0.080 (n=234) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.08<0.75) |
| 71350307 | WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC→[aerodrome_slipstream]→WETH | 0.000737 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0009 €) | — | 9.28 | 0.080 (n=233) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.08<0.75) |
| 71350307 | WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC→[aerodrome_slipstream]→WETH | 0.000737 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0009 €) | — | 9.28 | 0.080 (n=233) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.08<0.75) |
| 71350608 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000023 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0008 €) | — | 8.83 | 0.080 (n=234) | REJECTED | price_impact(209bps>150.0), p_lower_below_threshold(0.08<0.75) |
| 71350608 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000023 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0008 €) | — | 8.83 | 0.080 (n=234) | REJECTED | price_impact(209bps>150.0), p_lower_below_threshold(0.08<0.75) |
| 71350307 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000023 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0008 €) | — | 8.83 | 0.080 (n=233) | REJECTED | price_impact(209bps>150.0), p_lower_below_threshold(0.08<0.75) |
| 71350307 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000023 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0008 €) | — | 8.83 | 0.080 (n=233) | REJECTED | price_impact(209bps>150.0), p_lower_below_threshold(0.08<0.75) |
| 71350608 | cbBTC→[uniswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000023 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 4.42 | 0.192 (n=356) | REJECTED | price_impact(211bps>150.0), p_lower_below_threshold(0.19<0.75) |
| 71350608 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000023 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 4.42 | 0.221 (n=151) | REJECTED | price_impact(211bps>150.0), p_lower_below_threshold(0.22<0.75) |
| 71350608 | cbBTC→[uniswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000023 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 4.42 | 0.192 (n=356) | REJECTED | price_impact(211bps>150.0), p_lower_below_threshold(0.19<0.75) |
| 71350608 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000023 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 4.42 | 0.221 (n=151) | REJECTED | price_impact(211bps>150.0), p_lower_below_threshold(0.22<0.75) |
| 71350307 | cbBTC→[uniswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000023 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 4.42 | 0.192 (n=356) | REJECTED | price_impact(211bps>150.0), p_lower_below_threshold(0.19<0.75) |
| 71350307 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000023 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 4.42 | 0.221 (n=151) | REJECTED | price_impact(210bps>150.0), p_lower_below_threshold(0.22<0.75) |
| 71350307 | cbBTC→[uniswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000023 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 4.42 | 0.192 (n=356) | REJECTED | price_impact(211bps>150.0), p_lower_below_threshold(0.19<0.75) |
| 71350307 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000023 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 4.42 | 0.221 (n=151) | REJECTED | price_impact(210bps>150.0), p_lower_below_threshold(0.22<0.75) |
| 71350608 | WETH→[aerodrome]→fBOMB→[aerodrome]→cbBTC→[uniswap_v3]→WETH | 0.000737 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0003 €) | — | 3.20 | 0.192 (n=356) | REJECTED | price_impact(211bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.19<0.75) |

## Fiabilité et décision
- Observations ghost : 9328 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
