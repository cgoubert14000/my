# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-12T00:31:56+00:00 ; durée 57.66 min ; blocs 69208379 → 69225685 (5231 vus)

## Connexion
- Requêtes RPC : 42626 ; erreurs : 0 ; latence p50/p95 : 280.0/1,122.2 ms
- Rafraîchissements d'état : 5231 ; âge des données au dernier bloc : 4.45 s ; changements de frais LP observés (pools à frais dynamiques) : 1801
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 6287 ; cycles déclenchés par événement : 2200 ; avance médiane sur le rafraîchissement multicall : 196 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,453.15 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 381 pools, 229 jetons, 10812 routes
- Par DEX : uniswap_v3 113, aerodrome 154, aerodrome_slipstream 78, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3504 (énumérés 231, par paires 0), mesurés 383, sous le plancher de 10000.0 $ : 2 → gardés 381 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1443.120407, 'cbBTC': 46923.86266, 'AERO': 0.334098}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,087,360 | 1,453.146052 | 69225685 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,228,773 | 0.030763 | 69225685 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,043,717 | 66.509697 | 69225685 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,972,312 | 0.030831 | 69225685 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,328,727 | 1,453.054400 | 69225685 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,316,182 | 0.000021 | 69225685 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,008,538 | 0.030764 | 69225685 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,508,508 | 1,452.980505 | 69225685 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,485,651 | 0.998174 | 69225685 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,349,882 | 2.994674 | 69225685 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,156,841 | 42,466.212747 | 69225685 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 107 | 1,744,126 | 1,452.881365 | 69225685 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,638,644 | 0.000021 | 69225685 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,340,004 | 1,190,900.184648 | 69225685 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,335,007 | 0.030816 | 69225685 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,114,913 | 66.052723 | 69225685 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,097,831 | 14.821640 | 69225685 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | USDC/VVV | 3000 | 1,069,090 | 0.045846 | 69225685 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,044,922 | 0.000000 | 69225685 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,041,332 | 89.610899 | 69225685 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,040,913 | 1,452.211440 | 69225685 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 994,091 | 0.861365 | 69225685 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | USDC/cbBTC | 472 | 956,725 | 0.000021 | 69225685 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 889,963 | 0.005394 | 69225685 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 868,732 | 458.309412 | 69225685 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 808,624 | 4,347.858742 | 69225685 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 799,471 | 14,879.405418 | 69225685 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 748,464 | 32,618,704.171097 | 69225685 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 718,264 | 0.000000 | 69225685 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 695,113 | 0.000021 | 69225685 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 692,953 | 72.587896 | 69225685 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 669,915 | 545,411.663420 | 69225685 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 650,398 | 0.110018 | 69225685 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 649,456 | 22,596,284.888591 | 69225685 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome_slipstream | USDC/SAPIEN | 4570 | 644,742 | 29.694592 | 69225685 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | QUID/USDC | 100 | 634,035 | 0.036438 | 69225685 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 615,425 | 0.010671 | 69225685 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 609,006 | 0.001600 | 69225685 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 513,704 | 1,130.539995 | 69225685 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 490,984 | 0.801173 | 69225685 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 490,962 | 4,221,587.166448 | 69225685 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 476,970 | 0.279327 | 69225685 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 473,639 | 0.000003 | 69225685 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/USDC | 3000 | 453,919 | 1,457.246052 | 69225685 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 452,089 | 0.025317 | 69225685 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 440,100 | 1.001438 | 69225685 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 432,986 | 1,452.584957 | 69225685 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 421,654 | 4,328.461635 | 69225685 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4043 | 418,268 | 548,380.889849 | 69225685 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 363,004 | 2.021672 | 69225685 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 342,145 | 385.228348 | 69225685 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 338,466 | 0.000007 | 69225685 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 312,016 | 0.040482 | 69225685 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 301,370 | 1.001422 | 69225685 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/MAI (stable) | 3000 | 301,167 | 1.360992 | 69225685 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 291,384 | 6,083.477673 | 69225685 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 282,243 | 2,940,232.442656 | 69225685 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2700 | 259,413 | 66.542958 | 69225685 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,709 | 31.284737 | 69225685 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,892 | 0.701169 | 69225685 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 7430 ; routes examinées : 80333160 ; candidats optimisés : 49437 ; net attendu > 0 : 46 ; dernier cycle 1352.9 ms
- Rejets (moteur) : {'spread_below_threshold': 77796688, 'liquidity_below_min': 1545184, 'negative_expected_net': 49391, 'borrow_bound_too_small': 7527, 'cycle_budget_exhausted': 2817}
- Enregistrements de la session : 13265 ; net attendu > 0 : 46 ; simulés (eth_call de la vraie tx) : 8 (ok 7, échec 1) ; étiquettes ghost N+1 : 3/7 positives
- Décisions : {'REJECTED': 13265} ; motifs de rejet : {'below_safety_margin': 22, 'negative_expected_net': 13219, 'p_lower_below_threshold': 44, 'reliability_not_demonstrated': 2, 'sim_below_estimate': 6, 'simulated_net_nonpositive': 6, 'simulation_failed': 1}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 69208741 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 45.768155 USDC | 0.012255 USDC | 0.000000 USDC | 0.003043 USDC | 0.009212 USDC (0.0085 €) | — | 2.01 | 0.248 (n=35) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.25<0.75) |
| 69208757 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 45.768155 USDC | 0.012255 USDC | 0.000000 USDC | 0.003043 USDC | 0.009212 USDC (0.0085 €) | 0.009212 USDC | 2.01 | 0.241 (n=36) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 69208741 | WETH→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.031875 WETH | 0.000008 WETH | 0.000000 WETH | 0.000002 WETH | 0.000006 WETH (0.0085 €) | — | 2.00 | 0.248 (n=35) | REJECTED | below_safety_margin(6368890743960<6374923822575), p_lower_below_threshold(0.25<0.75) |
| 69208757 | WETH→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.031875 WETH | 0.000008 WETH | 0.000000 WETH | 0.000002 WETH | 0.000006 WETH (0.0085 €) | — | 2.00 | 0.241 (n=36) | REJECTED | below_safety_margin(6368890743960<6374923822575), p_lower_below_threshold(0.24<0.75) |
| 69216629 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 3.295296 USDC | 0.009475 USDC | 0.000000 USDC | 0.004346 USDC | 0.005129 USDC (0.0047 €) | — | 15.56 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.002294 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0047 €) | -0.000002 WETH | 15.40 | 0.185 (n=264) | REJECTED | sim_below_estimate(742786119558<6538494789800), simulated_net_nonpositive, p_lower_below_threshold(0.19<0.75) |
| 69216629 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 3.263526 USDC | 0.009311 USDC | 0.000000 USDC | 0.004346 USDC | 0.004965 USDC (0.0046 €) | — | 15.21 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.002249 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0045 €) | -0.000002 WETH | 15.20 | 0.185 (n=264) | REJECTED | sim_below_estimate(759769429477<6424966420809), simulated_net_nonpositive, p_lower_below_threshold(0.19<0.75) |
| 69216629 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 3.239665 USDC | 0.009186 USDC | 0.000000 USDC | 0.004346 USDC | 0.004840 USDC (0.0045 €) | — | 14.94 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.002249 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0044 €) | -0.000002 WETH | 14.81 | 0.185 (n=264) | REJECTED | sim_below_estimate(655982795818<6338736993929), simulated_net_nonpositive, p_lower_below_threshold(0.19<0.75) |
| 69216629 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 2.916572 USDC | 0.008714 USDC | 0.000000 USDC | 0.004346 USDC | 0.004368 USDC (0.0040 €) | — | 14.98 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.002009 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0040 €) | — | 14.95 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 3.103423 USDC | 0.008322 USDC | 0.000000 USDC | 0.004346 USDC | 0.003976 USDC (0.0037 €) | — | 12.81 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.002140 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0036 €) | — | 12.78 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 3.103974 USDC | 0.008261 USDC | 0.000000 USDC | 0.004346 USDC | 0.003915 USDC (0.0036 €) | — | 12.61 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 3.053369 USDC | 0.008241 USDC | 0.000000 USDC | 0.004346 USDC | 0.003895 USDC (0.0036 €) | — | 12.76 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.002140 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0036 €) | — | 12.58 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[sushiswap_v3]→WETH | 0.002140 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0036 €) | — | 12.52 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 2.983603 USDC | 0.007816 USDC | 0.000000 USDC | 0.004346 USDC | 0.003470 USDC (0.0032 €) | — | 11.63 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.002078 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0032 €) | — | 11.48 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69208741 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 34.946966 USDC | 0.005899 USDC | 0.000000 USDC | 0.003043 USDC | 0.002856 USDC (0.0026 €) | — | 0.82 | 0.248 (n=35) | REJECTED | below_safety_margin(2856<6989), p_lower_below_threshold(0.25<0.75) |
| 69208757 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 34.946966 USDC | 0.005899 USDC | 0.000000 USDC | 0.003043 USDC | 0.002856 USDC (0.0026 €) | — | 0.82 | 0.241 (n=36) | REJECTED | below_safety_margin(2856<6989), p_lower_below_threshold(0.24<0.75) |
| 69208741 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.024185 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000002 WETH (0.0026 €) | — | 0.82 | 0.248 (n=35) | REJECTED | below_safety_margin(1971389089918<4837029041391), p_lower_below_threshold(0.25<0.75) |
| 69208757 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.024185 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000002 WETH (0.0026 €) | — | 0.82 | 0.241 (n=36) | REJECTED | below_safety_margin(1971389089918<4837029041391), p_lower_below_threshold(0.24<0.75) |
| 69216629 | USDC→[uniswap_v2]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 2.657707 USDC | 0.006177 USDC | 0.000000 USDC | 0.003897 USDC | 0.002280 USDC (0.0021 €) | — | 8.58 | 0.006 (n=1) | REJECTED | reliability_not_demonstrated |

## Fiabilité et décision
- Observations ghost : 9247 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
