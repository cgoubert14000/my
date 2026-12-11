# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-11T20:19:48+00:00 ; durée 152.11 min ; blocs 69104414 → 69150030 (16763 vus)

## Connexion
- Requêtes RPC : 145615 ; erreurs : 0 ; latence p50/p95 : 79.4/755.9 ms
- Rafraîchissements d'état : 16763 ; âge des données au dernier bloc : 7.12 s ; changements de frais LP observés (pools à frais dynamiques) : 4814
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 16300 ; cycles déclenchés par événement : 4618 ; avance médiane sur le rafraîchissement multicall : 136 ms
- Gaz : base fee 0.005004 gwei ; prix ETH (pool le plus profond) : 1,439.40 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 382 pools, 229 jetons, 10816 routes
- Par DEX : uniswap_v3 112, aerodrome 154, aerodrome_slipstream 78, pancakeswap_v3 29, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 132 (rejetés 2) → 537 jetons ; pools candidats 3552 (énumérés 231, par paires 0), mesurés 384, sous le plancher de 10000.0 $ : 2 → gardés 382 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1441.417078, 'cbBTC': 46880.872097, 'AERO': 0.336016}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,103,930 | 1,439.404609 | 69150050 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,958,311 | 0.030913 | 69150050 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,055,178 | 65.010957 | 69150050 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,903,717 | 0.030842 | 69150050 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,252,393 | 0.000022 | 69150050 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,203,597 | 1,437.099222 | 69150050 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,971,275 | 0.030926 | 69150050 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,488,749 | 1,437.699972 | 69150050 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,450,656 | 0.998136 | 69150050 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,335,167 | 3.032535 | 69150050 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,134,602 | 42,539.573683 | 69150050 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,728,864 | 1,437.539037 | 69150050 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,627,174 | 0.000021 | 69150050 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,871 | 0.861246 | 69150050 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,327,757 | 1,190,139.735215 | 69150050 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,319,204 | 0.030863 | 69150050 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,117,205 | 65.095725 | 69150050 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,095,614 | 14.898318 | 69150050 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | USDC/VVV | 3000 | 1,079,939 | 0.045208 | 69150050 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,041,593 | 89.566000 | 69150050 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,035,969 | 1,439.534289 | 69150050 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,035,414 | 0.000000 | 69150050 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 472 | 944,472 | 0.000022 | 69150050 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 876,143 | 0.005403 | 69150050 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 860,783 | 457.640744 | 69150050 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 799,128 | 4,357.571248 | 69150050 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 790,252 | 14,811.869036 | 69150050 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 742,749 | 32,592,213.743867 | 69150050 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 698,248 | 0.000000 | 69150050 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 685,872 | 0.000022 | 69150050 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 680,868 | 75.187610 | 69150050 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 663,580 | 545,411.663420 | 69150050 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 650,357 | 0.110012 | 69150050 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 643,309 | 22,596,622.891907 | 69150050 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 632,422 | 0.036286 | 69150050 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 631,612 | 30.506658 | 69150050 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | XDP/USDC | 100 | 625,065 | 0.010931 | 69150050 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 597,580 | 0.001585 | 69150050 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 517,051 | 1,101.857767 | 69150050 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | CRV/cbBTC | 3000 | 488,145 | 0.000003 | 69150050 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 486,341 | 0.801173 | 69150050 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 485,264 | 4,239,662.122151 | 69150050 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 471,901 | 0.273493 | 69150050 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 451,767 | 1,440.583893 | 69150050 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 450,806 | 0.025213 | 69150050 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 440,102 | 1.001421 | 69150050 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 427,151 | 1,436.999035 | 69150050 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 417,031 | 4,326.292086 | 69150050 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 414,311 | 547,335.960435 | 69150050 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 357,234 | 2.054839 | 69150050 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 340,309 | 385.205774 | 69150050 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 333,966 | 0.000007 | 69150050 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 309,875 | 0.039928 | 69150050 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 301,167 | 1.360992 | 69150050 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 300,791 | 1.001412 | 69150050 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 287,723 | 6,121.857645 | 69150050 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 281,350 | 2,905,099.628716 | 69150050 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2700 | 259,902 | 65.026407 | 69150050 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,554 | 31.322422 | 69150050 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,892 | 0.701169 | 69150050 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 21380 ; routes examinées : 231246080 ; candidats optimisés : 195404 ; net attendu > 0 : 31 ; dernier cycle 1281.4 ms
- Rejets (moteur) : {'spread_below_threshold': 226003891, 'liquidity_below_min': 2911265, 'negative_expected_net': 195373, 'pool_quarantined': 76128, 'borrow_bound_too_small': 28051, 'cycle_budget_exhausted': 21867}
- Enregistrements de la session : 41417 ; net attendu > 0 : 31 ; simulés (eth_call de la vraie tx) : 31 (ok 0, échec 31) ; étiquettes ghost N+1 : 0/7 positives
- Décisions : {'REJECTED': 41417} ; motifs de rejet : {'negative_expected_net': 41386, 'p_lower_below_threshold': 26, 'price_impact': 31, 'reliability_not_demonstrated': 5, 'simulation_failed': 31}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 69145022 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.009395 USDC | 0.000000 USDC | 0.003942 USDC | 0.005453 USDC (0.0050 €) | — | 54.53 | 0.010 (n=29) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, reliability_not_demonstrated |
| 69145022 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.009395 USDC | 0.000000 USDC | 0.003942 USDC | 0.005453 USDC (0.0050 €) | — | 54.53 | 0.010 (n=29) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, reliability_not_demonstrated |
| 69145023 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.009395 USDC | 0.000000 USDC | 0.003942 USDC | 0.005453 USDC (0.0050 €) | — | 54.53 | 0.010 (n=30) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.01<0.75) |
| 69143266 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006276 USDC | 0.000000 USDC | 0.003942 USDC | 0.002334 USDC (0.0021 €) | — | 23.34 | 0.016 (n=131) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.02<0.75) |
| 69143265 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006276 USDC | 0.000000 USDC | 0.003942 USDC | 0.002334 USDC (0.0021 €) | — | 23.34 | 0.016 (n=131) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.02<0.75) |
| 69143266 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006276 USDC | 0.000000 USDC | 0.003942 USDC | 0.002334 USDC (0.0021 €) | — | 23.34 | 0.016 (n=131) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.02<0.75) |
| 69143267 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006276 USDC | 0.000000 USDC | 0.003942 USDC | 0.002334 USDC (0.0021 €) | — | 23.34 | 0.016 (n=132) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.02<0.75) |
| 69143272 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006276 USDC | 0.000000 USDC | 0.003942 USDC | 0.002334 USDC (0.0021 €) | — | 23.34 | 0.016 (n=132) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.02<0.75) |
| 69145503 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006196 USDC | 0.000000 USDC | 0.003942 USDC | 0.002254 USDC (0.0021 €) | — | 22.54 | 0.016 (n=133) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.02<0.75) |
| 69145504 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006196 USDC | 0.000000 USDC | 0.003942 USDC | 0.002254 USDC (0.0021 €) | — | 22.54 | 0.016 (n=133) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.02<0.75) |
| 69145501 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006196 USDC | 0.000000 USDC | 0.003943 USDC | 0.002253 USDC (0.0021 €) | — | 22.53 | 0.016 (n=132) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.02<0.75) |
| 69145501 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006196 USDC | 0.000000 USDC | 0.003943 USDC | 0.002253 USDC (0.0021 €) | — | 22.53 | 0.016 (n=132) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.02<0.75) |
| 69145502 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006196 USDC | 0.000000 USDC | 0.003943 USDC | 0.002253 USDC (0.0021 €) | — | 22.53 | 0.016 (n=133) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.02<0.75) |
| 69142936 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006181 USDC | 0.000000 USDC | 0.003943 USDC | 0.002238 USDC (0.0021 €) | — | 22.38 | 0.016 (n=130) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.02<0.75) |
| 69142954 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006181 USDC | 0.000000 USDC | 0.003943 USDC | 0.002238 USDC (0.0021 €) | — | 22.38 | 0.016 (n=131) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.02<0.75) |
| 69142936 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006181 USDC | 0.000000 USDC | 0.003944 USDC | 0.002237 USDC (0.0021 €) | — | 22.37 | 0.016 (n=130) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.02<0.75) |
| 69142937 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006181 USDC | 0.000000 USDC | 0.003944 USDC | 0.002237 USDC (0.0021 €) | — | 22.37 | 0.016 (n=131) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.02<0.75) |
| 69142938 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.006181 USDC | 0.000000 USDC | 0.003944 USDC | 0.002237 USDC (0.0021 €) | — | 22.37 | 0.016 (n=131) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.02<0.75) |
| 69145834 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.005006 USDC | 0.000000 USDC | 0.003941 USDC | 0.001065 USDC (0.0010 €) | — | 10.65 | 0.072 (n=223) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.07<0.75) |
| 69145839 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.005006 USDC | 0.000000 USDC | 0.003941 USDC | 0.001065 USDC (0.0010 €) | — | 10.65 | 0.071 (n=224) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.07<0.75) |
| 69145836 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.005006 USDC | 0.000000 USDC | 0.003942 USDC | 0.001064 USDC (0.0010 €) | — | 10.64 | 0.071 (n=224) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.07<0.75) |
| 69145837 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.005006 USDC | 0.000000 USDC | 0.003942 USDC | 0.001064 USDC (0.0010 €) | — | 10.64 | 0.071 (n=224) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.07<0.75) |
| 69145838 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.005006 USDC | 0.000000 USDC | 0.003942 USDC | 0.001064 USDC (0.0010 €) | — | 10.64 | 0.071 (n=224) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.07<0.75) |
| 69146140 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.004988 USDC | 0.000000 USDC | 0.003941 USDC | 0.001047 USDC (0.0010 €) | — | 10.47 | 0.071 (n=224) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.07<0.75) |
| 69146141 | USDC→[uniswap_v3]→AERO→[aerodrome]→fBOMB→[aerodrome]→USDC | 0.999999 USDC | 0.004988 USDC | 0.000000 USDC | 0.003941 USDC | 0.001047 USDC (0.0010 €) | — | 10.47 | 0.071 (n=225) | REJECTED | price_impact(206bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.07<0.75) |

## Fiabilité et décision
- Observations ghost : 9240 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
