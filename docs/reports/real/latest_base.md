# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-16T03:08:27+00:00 ; durée 30.53 min ; blocs 70991483 → 71000625 (3344 vus)

## Connexion
- Requêtes RPC : 28986 ; erreurs : 0 ; latence p50/p95 : 98.4/695.3 ms
- Rafraîchissements d'état : 3344 ; âge des données au dernier bloc : 7.35 s ; changements de frais LP observés (pools à frais dynamiques) : 1303
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 4765 ; cycles déclenchés par événement : 1240 ; avance médiane sur le rafraîchissement multicall : 113 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,396.93 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 373 pools, 222 jetons, 10774 routes
- Par DEX : uniswap_v3 111, aerodrome 147, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 125 (rejetés 2) → 530 jetons ; pools candidats 3486 (énumérés 227, par paires 0), mesurés 375, sous le plancher de 10000.0 $ : 2 → gardés 373 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1387.171157, 'cbBTC': 44653.250526, 'AERO': 0.319421}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,117,472 | 1,396.928170 | 71000626 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,987,684 | 0.031216 | 71000626 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,114,539 | 58.963754 | 71000626 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,873,145 | 0.031155 | 71000626 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 3,960,475 | 1,394.823249 | 71000626 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,826,676 | 0.000022 | 71000626 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,791,602 | 0.031230 | 71000626 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,353,783 | 1,394.635619 | 71000626 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,342,334 | 1.000014 | 71000626 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,294,677 | 3.101344 | 71000626 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,123,916 | 40,470.009176 | 71000626 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 193 | 1,710,001 | 1,394.765230 | 71000626 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,554,918 | 0.000022 | 71000626 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,361,970 | 0.867029 | 71000626 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,299,538 | 1,170,139.839581 | 71000626 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2515 | 1,227,051 | 0.031154 | 71000626 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,119,832 | 59.049036 | 71000626 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,116,115 | 0.041992 | 71000626 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,062,328 | 16.146442 | 71000626 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,043,659 | 89.211850 | 71000626 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,021,090 | 1,398.246327 | 71000626 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 985,220 | 0.000000 | 71000626 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 592 | 952,476 | 0.000022 | 71000626 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 951,217 | 0.006152 | 71000626 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 841,302 | 443.614647 | 71000626 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 780,143 | 4,332.176765 | 71000626 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 773,242 | 14,221.836317 | 71000626 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 718,749 | 32,896,804.909337 | 71000626 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4505 | 708,697 | 26.733088 | 71000626 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | DRB/WETH | 10000 | 691,664 | 0.000000 | 71000626 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 663,394 | 0.000022 | 71000626 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 642,897 | 548,813.081855 | 71000626 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 631,865 | 0.103862 | 71000626 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | XDP/USDC | 100 | 616,238 | 0.010660 | 71000626 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 611,394 | 22,569,921.487308 | 71000626 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 605,803 | 94.974807 | 71000626 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 598,206 | 0.033217 | 71000626 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 583,109 | 0.001634 | 71000626 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 553,846 | 1,043.935898 | 71000626 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | CRV/cbBTC | 3000 | 496,911 | 0.000003 | 71000626 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 489,445 | 0.293807 | 71000626 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 479,224 | 4,097,637.857729 | 71000626 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 472,495 | 0.799459 | 71000626 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | FLOCK/USDC | 3000 | 458,182 | 0.025766 | 71000626 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 403,049 | 1,394.859757 | 71000626 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4043 | 401,027 | 548,549.709093 | 71000626 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/AERO | 10000 | 400,734 | 4,315.325998 | 71000626 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome | WETH/USDC | 3000 | 357,071 | 1,398.378059 | 71000626 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 347,257 | 361.186454 | 71000626 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 322,526 | 0.000007 | 71000626 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 320,316 | 2.233844 | 71000626 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 315,531 | 0.041399 | 71000626 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,543 | 1.365429 | 71000626 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 284,132 | 1.002032 | 71000626 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 275,928 | 5,848.453888 | 71000626 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 264,718 | 3,083,312.035601 | 71000626 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8442 | 264,517 | 58.955653 | 71000626 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 258,164 | 30.933117 | 71000626 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| uniswap_v3 | WETH/USDC | 100 | 251,202 | 1,394.653515 | 71000626 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | DOLA/USDC (stable) | 3000 | 250,919 | 0.691869 | 71000626 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 4583 ; routes examinées : 49377242 ; candidats optimisés : 29302 ; net attendu > 0 : 35 ; dernier cycle 1258.8 ms
- Rejets (moteur) : {'spread_below_threshold': 48268173, 'liquidity_below_min': 530017, 'unquotable': 100826, 'negative_expected_net': 29267, 'borrow_bound_too_small': 4699, 'cycle_budget_exhausted': 995}
- Enregistrements de la session : 11544 ; net attendu > 0 : 35 ; simulés (eth_call de la vraie tx) : 2 (ok 0, échec 2) ; étiquettes ghost N+1 : 2/2 positives
- Décisions : {'REJECTED': 11544} ; motifs de rejet : {'below_safety_margin': 33, 'negative_expected_net': 11509, 'p_lower_below_threshold': 35, 'simulation_failed': 2}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 70993861 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 243.867285 USDC | 0.055714 USDC | 0.000000 USDC | 0.003216 USDC | 0.052498 USDC (0.0483 €) | — | 2.15 | 0.125 (n=410) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.13<0.75) |
| 70993861 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.174844 WETH | 0.000040 WETH | 0.000000 WETH | 0.000002 WETH | 0.000038 WETH (0.0482 €) | — | 2.15 | 0.125 (n=410) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.13<0.75) |
| 70993861 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.066898 WETH | 0.000014 WETH | 0.000000 WETH | 0.000003 WETH | 0.000011 WETH (0.0138 €) | — | 1.61 | 0.294 (n=1776) | REJECTED | below_safety_margin(10784151377235<13379618120257), p_lower_below_threshold(0.29<0.75) |
| 70993861 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001725 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0136 €) | — | 1.91 | 0.294 (n=1776) | REJECTED | below_safety_margin(33<34), p_lower_below_threshold(0.29<0.75) |
| 70993861 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 78.504257 USDC | 0.019011 USDC | 0.000000 USDC | 0.004304 USDC | 0.014707 USDC (0.0135 €) | — | 1.87 | 0.294 (n=1776) | REJECTED | below_safety_margin(14707<15700), p_lower_below_threshold(0.29<0.75) |
| 70993861 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002336 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0103 €) | — | 1.07 | 0.294 (n=1776) | REJECTED | below_safety_margin(25<46), p_lower_below_threshold(0.29<0.75) |
| 70993861 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.076592 WETH | 0.000011 WETH | 0.000000 WETH | 0.000003 WETH | 0.000008 WETH (0.0102 €) | — | 1.04 | 0.294 (n=1776) | REJECTED | below_safety_margin(7974444050813<15318353355075), p_lower_below_threshold(0.29<0.75) |
| 70993861 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 120.823937 USDC | 0.015113 USDC | 0.000000 USDC | 0.004304 USDC | 0.010809 USDC (0.0099 €) | — | 0.89 | 0.294 (n=1776) | REJECTED | below_safety_margin(10809<24164), p_lower_below_threshold(0.29<0.75) |
| 70993861 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.022381 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0019 €) | — | 0.67 | 0.294 (n=1776) | REJECTED | below_safety_margin(1504917098275<4476237948527), p_lower_below_threshold(0.29<0.75) |
| 70993861 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 29.086820 USDC | 0.006130 USDC | 0.000000 USDC | 0.004304 USDC | 0.001826 USDC (0.0017 €) | — | 0.63 | 0.294 (n=1776) | REJECTED | below_safety_margin(1826<5817), p_lower_below_threshold(0.29<0.75) |
| 70993861 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000662 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0016 €) | — | 0.60 | 0.294 (n=1776) | REJECTED | below_safety_margin(4<13), p_lower_below_threshold(0.29<0.75) |
| 70994169 | USDC→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 10.810687 USDC | 0.005143 USDC | 0.000000 USDC | 0.004226 USDC | 0.000917 USDC (0.0008 €) | — | 0.85 | 0.374 (n=691) | REJECTED | below_safety_margin(917<2162), p_lower_below_threshold(0.37<0.75) |
| 70994169 | USDC→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 10.810687 USDC | 0.005143 USDC | 0.000000 USDC | 0.004226 USDC | 0.000917 USDC (0.0008 €) | — | 0.85 | 0.374 (n=691) | REJECTED | below_safety_margin(917<2162), p_lower_below_threshold(0.37<0.75) |
| 70994169 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→WETH | 0.007763 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0008 €) | — | 0.83 | 0.374 (n=691) | REJECTED | below_safety_margin(647118715121<1552511338906), p_lower_below_threshold(0.37<0.75) |
| 70994169 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→WETH | 0.007763 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0008 €) | — | 0.83 | 0.374 (n=691) | REJECTED | below_safety_margin(647118715121<1552511338906), p_lower_below_threshold(0.37<0.75) |
| 70993860 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 6.409623 USDC | 0.004909 USDC | 0.000000 USDC | 0.004301 USDC | 0.000608 USDC (0.0006 €) | — | 0.95 | 0.294 (n=1776) | REJECTED | below_safety_margin(608<1281), p_lower_below_threshold(0.29<0.75) |
| 70993860 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 6.409623 USDC | 0.004909 USDC | 0.000000 USDC | 0.004301 USDC | 0.000608 USDC (0.0006 €) | — | 0.95 | 0.294 (n=1776) | REJECTED | below_safety_margin(608<1281), p_lower_below_threshold(0.29<0.75) |
| 70993860 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.004582 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0005 €) | — | 0.93 | 0.294 (n=1776) | REJECTED | below_safety_margin(425594617542<916317112865), p_lower_below_threshold(0.29<0.75) |
| 70993860 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.004582 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0005 €) | — | 0.93 | 0.294 (n=1776) | REJECTED | below_safety_margin(425594617542<916317112865), p_lower_below_threshold(0.29<0.75) |
| 70993860 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 6.177957 USDC | 0.004606 USDC | 0.000000 USDC | 0.004301 USDC | 0.000305 USDC (0.0003 €) | — | 0.49 | 0.374 (n=691) | REJECTED | below_safety_margin(305<1235), p_lower_below_threshold(0.37<0.75) |
| 70993860 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 6.177957 USDC | 0.004606 USDC | 0.000000 USDC | 0.004301 USDC | 0.000305 USDC (0.0003 €) | — | 0.49 | 0.374 (n=691) | REJECTED | below_safety_margin(305<1235), p_lower_below_threshold(0.37<0.75) |
| 70993860 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.004397 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0003 €) | — | 0.48 | 0.374 (n=691) | REJECTED | below_safety_margin(209152169507<879300635021), p_lower_below_threshold(0.37<0.75) |
| 70993860 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.004397 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0003 €) | — | 0.48 | 0.374 (n=691) | REJECTED | below_safety_margin(209152169507<879300635021), p_lower_below_threshold(0.37<0.75) |
| 70994168 | USDC→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 10.087953 USDC | 0.004515 USDC | 0.000000 USDC | 0.004228 USDC | 0.000287 USDC (0.0003 €) | — | 0.28 | 0.294 (n=1776) | REJECTED | below_safety_margin(287<2017), p_lower_below_threshold(0.29<0.75) |
| 70994168 | USDC→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 10.087953 USDC | 0.004515 USDC | 0.000000 USDC | 0.004228 USDC | 0.000287 USDC (0.0003 €) | — | 0.28 | 0.294 (n=1776) | REJECTED | below_safety_margin(287<2017), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9308 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
