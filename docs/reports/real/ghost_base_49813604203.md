# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-16T15:28:42+00:00 ; durée 76.33 min ; blocs 71199818 → 71222735 (6438 vus)

## Connexion
- Requêtes RPC : 60025 ; erreurs : 15 ; latence p50/p95 : 300.6/946.1 ms
- Rafraîchissements d'état : 6439 ; âge des données au dernier bloc : 3.86 s ; changements de frais LP observés (pools à frais dynamiques) : 5258
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 32685 ; cycles déclenchés par événement : 6372 ; avance médiane sur le rafraîchissement multicall : 160 ms
- Gaz : base fee 0.005750 gwei ; prix ETH (pool le plus profond) : 1,320.66 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 369 pools, 219 jetons, 10600 routes
- Par DEX : uniswap_v3 109, aerodrome 146, aerodrome_slipstream 79, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 123 (rejetés 2) → 528 jetons ; pools candidats 3483 (énumérés 224, par paires 0), mesurés 371, sous le plancher de 10000.0 $ : 2 → gardés 369 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1368.274188, 'cbBTC': 43644.360965, 'AERO': 0.31982}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 65,059,907 | 1,320.664968 | 71222731 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,260,017 | 0.030695 | 71222729 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 5,945,949 | 55.732373 | 71222719 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,604,021 | 0.030756 | 71222719 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,096,321 | 0.000023 | 71222734 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,774,494 | 1,322.694060 | 71222725 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,667,938 | 0.030698 | 71222732 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,255,189 | 3.154141 | 71222719 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,251,265 | 1,322.298697 | 71222726 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,244,833 | 1.000024 | 71222719 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,012,418 | 40,291.072346 | 71222719 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,624,773 | 1,322.136709 | 71222724 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,506,820 | 0.000023 | 71222719 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,360,445 | 0.870639 | 71222719 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,231,835 | 1,163,986.216255 | 71222719 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2560 | 1,171,760 | 0.030748 | 71222719 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,146,528 | 0.041887 | 71222719 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,136,558 | 55.811962 | 71222719 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,043,339 | 89.266491 | 71222719 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,040,707 | 17.060985 | 71222725 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 992,970 | 1,320.565982 | 71222719 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 926,763 | 0.000000 | 71222719 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 568 | 919,553 | 0.000023 | 71222731 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 908,952 | 0.006232 | 71222719 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 797,788 | 437.493742 | 71222719 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 742,688 | 14,235.576026 | 71222719 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 739,688 | 4,171.639321 | 71222719 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | USDC/SAPIEN | 4505 | 729,507 | 25.720849 | 71222719 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 682,747 | 32,472,495.486415 | 71222719 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 639,717 | 0.000023 | 71222726 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | DRB/WETH | 10000 | 639,606 | 0.000000 | 71222719 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | XDP/USDC | 100 | 612,617 | 0.010480 | 71222735 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 607,757 | 548,931.425760 | 71222719 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 605,828 | 0.095891 | 71222725 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 598,166 | 0.033213 | 71222719 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | USDC/NOCK | 3000 | 593,703 | 98.885512 | 71222719 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/TOSHI | 10000 | 589,022 | 21,852,646.254593 | 71222719 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 564,000 | 0.001654 | 71222719 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 527,363 | 1,008.431163 | 71222719 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 487,650 | 0.291654 | 71222719 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 484,512 | 0.000003 | 71222719 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 451,785 | 4,121,428.025392 | 71222719 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 446,696 | 0.799472 | 71222719 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | FLOCK/USDC | 3000 | 446,459 | 0.024810 | 71222719 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 386,370 | 4,201.419683 | 71222719 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 379,124 | 549,131.980665 | 71222719 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 378,511 | 1,322.314218 | 71222722 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/USDC | 3000 | 347,007 | 1,320.437164 | 71222719 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 330,114 | 357.213919 | 71222719 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | AWE/USDC | 3000 | 317,746 | 0.041982 | 71222719 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 313,834 | 0.000007 | 71222719 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 304,785 | 2.186040 | 71222719 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/USDT | 100 | 300,788 | 1.001976 | 71222719 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71222719 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 263,544 | 5,730.135020 | 71222719 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/TALNT | 3000 | 258,419 | 30.872111 | 71222719 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| uniswap_v3 | WETH/DEGEN | 3000 | 258,355 | 2,903,660.544392 | 71222719 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8487 | 253,863 | 55.726756 | 71222719 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | DOLA/USDC (stable) | 3000 | 250,919 | 0.691869 | 71222719 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 245,892 | 0.002668 | 71222719 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 12810 ; routes examinées : 135786000 ; candidats optimisés : 57309 ; net attendu > 0 : 60 ; dernier cycle 2192.3 ms
- Rejets (moteur) : {'spread_below_threshold': 127546387, 'liquidity_below_min': 5752145, 'pool_quarantined': 65408, 'negative_expected_net': 57249, 'unquotable': 50908, 'borrow_bound_too_small': 14238, 'cycle_budget_exhausted': 10519, 'no_price_reference': 132}
- Enregistrements de la session : 7992 ; net attendu > 0 : 60 ; simulés (eth_call de la vraie tx) : 12 (ok 0, échec 12) ; étiquettes ghost N+1 : 0/7 positives
- Décisions : {'REJECTED': 7992} ; motifs de rejet : {'below_safety_margin': 1, 'negative_expected_net': 7932, 'p_lower_below_threshold': 60, 'price_impact': 60, 'simulation_failed': 12}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 71212810 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.007319 USDC | 0.000000 USDC | 0.003729 USDC | 0.003590 USDC (0.0033 €) | — | 35.90 | 0.013 (n=64) | REJECTED | price_impact(202bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71212810 | WETH→[aerodrome]→fBOMB→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.000747 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0033 €) | — | 35.89 | 0.013 (n=64) | REJECTED | price_impact(202bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.01<0.75) |
| 71212810 | USDC→[uniswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.007196 USDC | 0.000000 USDC | 0.003728 USDC | 0.003468 USDC (0.0032 €) | — | 34.68 | 0.014 (n=146) | REJECTED | price_impact(202bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71212810 | WETH→[aerodrome]→fBOMB→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.000747 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0032 €) | — | 34.68 | 0.014 (n=146) | REJECTED | price_impact(202bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.01<0.75) |
| 71212810 | WETH→[aerodrome]→fBOMB→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.000747 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0032 €) | — | 34.25 | 0.013 (n=64) | REJECTED | price_impact(202bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.01<0.75) |
| 71212810 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.007153 USDC | 0.000000 USDC | 0.003728 USDC | 0.003425 USDC (0.0032 €) | — | 34.25 | 0.013 (n=64) | REJECTED | price_impact(202bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71212810 | USDC→[uniswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.007139 USDC | 0.000000 USDC | 0.003729 USDC | 0.003410 USDC (0.0031 €) | — | 34.10 | 0.014 (n=146) | REJECTED | price_impact(202bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71212810 | WETH→[aerodrome]→fBOMB→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.000747 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0031 €) | — | 34.10 | 0.014 (n=146) | REJECTED | price_impact(202bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.01<0.75) |
| 71212810 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006936 USDC | 0.000000 USDC | 0.003728 USDC | 0.003208 USDC (0.0030 €) | — | 32.08 | 0.014 (n=146) | REJECTED | price_impact(204bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71212810 | WETH→[aerodrome]→fBOMB→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000747 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0030 €) | — | 32.08 | 0.014 (n=146) | REJECTED | price_impact(204bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.01<0.75) |
| 71212810 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006928 USDC | 0.000000 USDC | 0.003729 USDC | 0.003199 USDC (0.0029 €) | — | 31.99 | 0.014 (n=146) | REJECTED | price_impact(204bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71212810 | WETH→[aerodrome]→fBOMB→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.000747 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0029 €) | — | 31.99 | 0.014 (n=146) | REJECTED | price_impact(204bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.01<0.75) |
| 71212810 | USDC→[uniswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006587 USDC | 0.000000 USDC | 0.003728 USDC | 0.002859 USDC (0.0026 €) | — | 28.59 | 0.014 (n=146) | REJECTED | price_impact(206bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71212810 | WETH→[aerodrome]→fBOMB→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.000747 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0026 €) | — | 28.59 | 0.014 (n=146) | REJECTED | price_impact(206bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71212810 | USDC→[uniswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006587 USDC | 0.000000 USDC | 0.003729 USDC | 0.002858 USDC (0.0026 €) | — | 28.58 | 0.014 (n=146) | REJECTED | price_impact(206bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71212810 | WETH→[aerodrome]→fBOMB→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.000747 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0026 €) | — | 28.58 | 0.014 (n=146) | REJECTED | price_impact(206bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71212810 | WETH→[aerodrome]→fBOMB→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.000747 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0026 €) | — | 27.97 | 0.013 (n=64) | REJECTED | price_impact(206bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71212810 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006525 USDC | 0.000000 USDC | 0.003728 USDC | 0.002797 USDC (0.0026 €) | — | 27.97 | 0.013 (n=64) | REJECTED | price_impact(206bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71212810 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006525 USDC | 0.000000 USDC | 0.003729 USDC | 0.002796 USDC (0.0026 €) | — | 27.96 | 0.013 (n=64) | REJECTED | price_impact(206bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71212810 | WETH→[aerodrome]→fBOMB→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.000747 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0026 €) | — | 27.96 | 0.013 (n=64) | REJECTED | price_impact(206bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71212810 | USDC→[sushiswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006317 USDC | 0.000000 USDC | 0.003728 USDC | 0.002589 USDC (0.0024 €) | — | 25.89 | 0.014 (n=146) | REJECTED | price_impact(206bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71212810 | WETH→[aerodrome]→fBOMB→[aerodrome]→USDC→[sushiswap_v3]→WETH | 0.000747 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0024 €) | — | 25.89 | 0.014 (n=146) | REJECTED | price_impact(206bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71212810 | USDC→[sushiswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006317 USDC | 0.000000 USDC | 0.003729 USDC | 0.002588 USDC (0.0024 €) | — | 25.88 | 0.014 (n=146) | REJECTED | price_impact(206bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71212810 | WETH→[aerodrome]→fBOMB→[aerodrome]→USDC→[sushiswap_v3]→WETH | 0.000747 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0024 €) | — | 25.88 | 0.014 (n=146) | REJECTED | price_impact(206bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71212810 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006040 USDC | 0.000000 USDC | 0.003728 USDC | 0.002312 USDC (0.0021 €) | — | 23.12 | 0.014 (n=146) | REJECTED | price_impact(203bps>150.0), p_lower_below_threshold(0.01<0.75) |

## Fiabilité et décision
- Observations ghost : 9318 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
