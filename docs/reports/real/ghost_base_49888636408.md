# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-17T01:16:44+00:00 ; durée 310.91 min ; blocs 71305840 → 71399112 (20445 vus)

## Connexion
- Requêtes RPC : 189602 ; erreurs : 210 ; latence p50/p95 : 416.5/1,430.8 ms
- Rafraîchissements d'état : 20445 ; âge des données au dernier bloc : 7.38 s ; changements de frais LP observés (pools à frais dynamiques) : 10024
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 27164 ; cycles déclenchés par événement : 9931 ; avance médiane sur le rafraîchissement multicall : 288 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,377.67 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 369 pools, 216 jetons, 11044 routes
- Par DEX : uniswap_v3 111, aerodrome 144, aerodrome_slipstream 79, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 121 (rejetés 2) → 526 jetons ; pools candidats 3476 (énumérés 222, par paires 0), mesurés 371, sous le plancher de 10000.0 $ : 2 → gardés 369 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1351.039769, 'cbBTC': 43775.502838, 'AERO': 0.325238}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 67,070,464 | 1,377.673006 | 71399130 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,728,717 | 0.030937 | 71399130 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,257,115 | 54.765709 | 71399130 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,837,007 | 0.030859 | 71399130 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,085,469 | 1,376.760669 | 71399130 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,873,524 | 0.000022 | 71399130 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,772,350 | 0.030949 | 71399130 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,409,772 | 1,377.049795 | 71399130 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,342,327 | 0.999960 | 71399130 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,291,818 | 3.048906 | 71399130 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,080,104 | 41,037.615464 | 71399130 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 146 | 1,687,209 | 1,376.859497 | 71399130 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,550,761 | 0.000022 | 71399130 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,285,867 | 1,162,432.733678 | 71399130 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2530 | 1,217,541 | 0.030874 | 71399130 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,192,984 | 0.039872 | 71399130 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,182,936 | 54.707476 | 71399130 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,073,429 | 84.332009 | 71399130 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,048,295 | 16.730144 | 71399130 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,014,257 | 1,377.462319 | 71399130 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 973,840 | 0.000000 | 71399130 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 960,443 | 0.006329 | 71399130 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 956,292 | 0.000022 | 71399130 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 862,882 | 0.873456 | 71399130 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 829,844 | 443.907423 | 71399130 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 766,875 | 4,197.725897 | 71399130 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 766,841 | 14,348.618699 | 71399130 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 734,423 | 25.500965 | 71399130 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 714,646 | 32,227,485.872761 | 71399130 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 696,579 | 0.000000 | 71399130 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 660,133 | 0.000022 | 71399130 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | ELSA/USDC | 100 | 628,212 | 0.102728 | 71399130 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/BRETT | 10000 | 627,124 | 566,640.531192 | 71399130 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| aerodrome | USDC/NOCK | 3000 | 612,854 | 92.802052 | 71399130 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | XDP/USDC | 100 | 612,671 | 0.010504 | 71399130 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 609,684 | 22,149,356.233460 | 71399130 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 598,727 | 0.033260 | 71399130 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 576,301 | 0.001612 | 71399130 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 567,935 | 1,019.351750 | 71399130 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 479,338 | 0.281788 | 71399130 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 476,058 | 0.000003 | 71399130 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 470,025 | 4,143,898.929215 | 71399130 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 465,978 | 0.799472 | 71399130 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | FLOCK/USDC | 3000 | 463,762 | 0.026207 | 71399130 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 401,231 | 4,173.078304 | 71399130 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 393,020 | 1,376.484574 | 71399130 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4088 | 389,257 | 569,302.072516 | 71399130 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/USDC | 3000 | 354,364 | 1,378.894992 | 71399130 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 345,945 | 355.618534 | 71399130 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 328,540 | 2.107636 | 71399130 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 324,831 | 0.000007 | 71399130 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 317,950 | 0.042036 | 71399130 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 316,894 | 1.000922 | 71399130 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71399130 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 274,525 | 5,746.629189 | 71399130 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 8409 | 265,545 | 54.781164 | 71399130 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 258,427 | 30.870079 | 71399130 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 250,803 | 0.691325 | 71399130 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/USDC | 100 | 250,608 | 1,376.921558 | 71399130 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome_slipstream | SPS/USDC | 3000 | 245,992 | 0.002670 | 71399130 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 30375 ; routes examinées : 334633200 ; candidats optimisés : 164746 ; net attendu > 0 : 32 ; dernier cycle 424.1 ms
- Rejets (moteur) : {'spread_below_threshold': 324062778, 'liquidity_below_min': 6097142, 'unquotable': 289096, 'pool_quarantined': 213066, 'negative_expected_net': 164714, 'borrow_bound_too_small': 31394, 'cycle_budget_exhausted': 162}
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
