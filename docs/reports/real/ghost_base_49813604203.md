# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-16T15:56:04+00:00 ; durée 103.68 min ; blocs 71199818 → 71230942 (6856 vus)

## Connexion
- Requêtes RPC : 75437 ; erreurs : 15 ; latence p50/p95 : 261.7/1,010.4 ms
- Rafraîchissements d'état : 6857 ; âge des données au dernier bloc : 3.08 s ; changements de frais LP observés (pools à frais dynamiques) : 6640
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 53951 ; cycles déclenchés par événement : 10637 ; avance médiane sur le rafraîchissement multicall : 182 ms
- Gaz : base fee 0.005001 gwei ; prix ETH (pool le plus profond) : 1,314.90 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 369 pools, 219 jetons, 10600 routes
- Par DEX : uniswap_v3 109, aerodrome 146, aerodrome_slipstream 79, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 123 (rejetés 2) → 528 jetons ; pools candidats 3483 (énumérés 224, par paires 0), mesurés 371, sous le plancher de 10000.0 $ : 2 → gardés 369 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1368.274188, 'cbBTC': 43644.360965, 'AERO': 0.31982}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 64,730,128 | 1,314.895883 | 71230936 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,189,419 | 0.030665 | 71230928 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 5,932,372 | 55.499696 | 71230928 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,586,724 | 0.030740 | 71230928 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,071,730 | 0.000023 | 71230942 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,761,302 | 1,311.469008 | 71230942 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,657,832 | 0.030672 | 71230938 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,253,421 | 3.159094 | 71230928 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,245,009 | 1,312.108742 | 71230933 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,237,316 | 1.000024 | 71230928 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,004,131 | 40,270.814862 | 71230928 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 479 | 1,613,762 | 1,311.592980 | 71230934 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,502,464 | 0.000023 | 71230928 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,360,445 | 0.870639 | 71230928 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,226,662 | 1,163,591.669945 | 71230928 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2530 | 1,167,261 | 0.030729 | 71230928 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,146,470 | 0.041932 | 71230928 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,133,515 | 55.577037 | 71230928 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,043,328 | 89.268411 | 71230928 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,039,229 | 17.126932 | 71230936 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 990,813 | 1,315.020169 | 71230928 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 923,237 | 0.000000 | 71230928 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 920,240 | 0.000023 | 71230928 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 903,658 | 0.006220 | 71230928 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 795,137 | 435.252025 | 71230928 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 741,410 | 14,174.137102 | 71230928 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 737,977 | 4,152.392061 | 71230928 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | USDC/SAPIEN | 4550 | 733,333 | 25.536828 | 71230928 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 680,058 | 32,432,943.920599 | 71230928 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 637,633 | 0.000023 | 71230936 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | DRB/WETH | 10000 | 637,133 | 0.000000 | 71230928 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | XDP/USDC | 100 | 612,597 | 0.010473 | 71230931 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | ELSA/USDC | 100 | 610,005 | 0.097124 | 71230940 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/BRETT | 10000 | 605,102 | 548,931.425760 | 71230928 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | QUID/USDC | 100 | 598,166 | 0.033213 | 71230928 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | USDC/NOCK | 3000 | 593,178 | 99.060711 | 71230928 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/TOSHI | 10000 | 587,899 | 21,760,211.936056 | 71230928 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 560,940 | 0.001647 | 71230928 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 525,717 | 1,003.363431 | 71230928 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | CRV/cbBTC | 3000 | 489,643 | 0.000003 | 71230928 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 487,438 | 0.291402 | 71230928 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 449,956 | 4,118,787.459458 | 71230928 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 448,382 | 0.024964 | 71230928 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/wstETH | 3000 | 444,745 | 0.799472 | 71230928 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| aerodrome | WETH/AERO | 10000 | 385,221 | 4,180.397435 | 71230928 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4049 | 377,472 | 547,468.023085 | 71230928 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 376,945 | 1,311.541776 | 71230928 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/USDC | 3000 | 346,248 | 1,314.800801 | 71230928 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 329,190 | 356.142363 | 71230928 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | AWE/USDC | 3000 | 317,125 | 0.041818 | 71230928 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 313,087 | 0.000007 | 71230928 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 306,214 | 2.161915 | 71230928 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/USDT | 100 | 300,777 | 1.002039 | 71230928 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71230928 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 262,967 | 5,705.153487 | 71230928 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/TALNT | 3000 | 258,419 | 30.872111 | 71230928 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| uniswap_v3 | WETH/DEGEN | 3000 | 258,098 | 2,884,565.196341 | 71230928 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8448 | 252,970 | 55.486541 | 71230928 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | DOLA/USDC (stable) | 3000 | 250,919 | 0.691869 | 71230928 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 245,892 | 0.002668 | 71230928 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 17493 ; routes examinées : 185425800 ; candidats optimisés : 84416 ; net attendu > 0 : 102 ; dernier cycle 200.2 ms
- Rejets (moteur) : {'spread_below_threshold': 173303152, 'liquidity_below_min': 8464568, 'pool_quarantined': 411904, 'negative_expected_net': 84314, 'unquotable': 51570, 'borrow_bound_too_small': 18951, 'cycle_budget_exhausted': 10559, 'no_price_reference': 132}
- Enregistrements de la session : 10538 ; net attendu > 0 : 102 ; simulés (eth_call de la vraie tx) : 18 (ok 0, échec 18) ; étiquettes ghost N+1 : 0/10 positives
- Décisions : {'REJECTED': 10538} ; motifs de rejet : {'below_safety_margin': 15, 'negative_expected_net': 10436, 'p_lower_below_threshold': 100, 'price_impact': 88, 'reliability_not_demonstrated': 2, 'simulation_failed': 18}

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
| 71226074 | USDC→[uniswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006328 USDC | 0.000000 USDC | 0.003736 USDC | 0.002592 USDC (0.0024 €) | — | 25.92 | 0.014 (n=148) | REJECTED | price_impact(202bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71226074 | WETH→[aerodrome]→fBOMB→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.000760 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0024 €) | — | 25.91 | 0.014 (n=148) | REJECTED | price_impact(202bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.01<0.75) |
| 71212810 | USDC→[sushiswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006317 USDC | 0.000000 USDC | 0.003728 USDC | 0.002589 USDC (0.0024 €) | — | 25.89 | 0.014 (n=146) | REJECTED | price_impact(206bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71212810 | WETH→[aerodrome]→fBOMB→[aerodrome]→USDC→[sushiswap_v3]→WETH | 0.000747 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0024 €) | — | 25.89 | 0.014 (n=146) | REJECTED | price_impact(206bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 71212810 | USDC→[sushiswap_v3]→WETH→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006317 USDC | 0.000000 USDC | 0.003729 USDC | 0.002588 USDC (0.0024 €) | — | 25.88 | 0.014 (n=146) | REJECTED | price_impact(206bps>150.0), p_lower_below_threshold(0.01<0.75) |

## Fiabilité et décision
- Observations ghost : 9321 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
