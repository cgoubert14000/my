# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-12T00:01:39+00:00 ; durée 27.37 min ; blocs 69208379 → 69216581 (2704 vus)

## Connexion
- Requêtes RPC : 20445 ; erreurs : 0 ; latence p50/p95 : 244.2/1,022.5 ms
- Rafraîchissements d'état : 2704 ; âge des données au dernier bloc : 7.96 s ; changements de frais LP observés (pools à frais dynamiques) : 666
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 2656 ; cycles déclenchés par événement : 1024 ; avance médiane sur le rafraîchissement multicall : 200 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,445.56 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 381 pools, 229 jetons, 10812 routes
- Par DEX : uniswap_v3 113, aerodrome 154, aerodrome_slipstream 78, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3504 (énumérés 231, par paires 0), mesurés 383, sous le plancher de 10000.0 $ : 2 → gardés 381 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1443.120407, 'cbBTC': 46923.86266, 'AERO': 0.334098}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,597,575 | 1,445.557356 | 69216605 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,077,759 | 0.030870 | 69216605 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,029,315 | 66.130581 | 69216605 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,927,988 | 0.030842 | 69216605 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,293,283 | 0.000021 | 69216605 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,240,201 | 1,448.942109 | 69216605 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,986,467 | 0.030881 | 69216605 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,496,757 | 1,448.855186 | 69216605 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,464,115 | 0.998174 | 69216605 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,349,254 | 2.996276 | 69216605 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,143,592 | 42,544.790492 | 69216605 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 115 | 1,735,642 | 1,448.910041 | 69216605 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,628,324 | 0.000021 | 69216605 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,588 | 0.861365 | 69216605 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,333,005 | 1,190,900.184648 | 69216605 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,325,604 | 0.030864 | 69216605 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,113,780 | 65.666759 | 69216605 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,100,310 | 14.736597 | 69216605 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | USDC/VVV | 3000 | 1,070,020 | 0.045639 | 69216605 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,042,221 | 0.000000 | 69216605 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,041,332 | 89.610899 | 69216605 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,038,187 | 1,446.382243 | 69216605 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 448 | 949,207 | 0.000021 | 69216605 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 885,320 | 0.005394 | 69216605 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 864,833 | 456.827605 | 69216605 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 807,226 | 4,340.532525 | 69216605 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 794,818 | 14,822.257403 | 69216605 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 745,972 | 32,576,816.703081 | 69216605 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 713,783 | 0.000000 | 69216605 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 689,499 | 0.000021 | 69216605 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 676,508 | 76.159935 | 69216605 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 666,416 | 545,411.663420 | 69216605 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 652,205 | 0.110624 | 69216605 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 646,063 | 22,596,284.888591 | 69216605 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome_slipstream | USDC/SAPIEN | 4550 | 639,281 | 30.029180 | 69216605 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | QUID/USDC | 100 | 633,209 | 0.036360 | 69216605 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 615,757 | 0.010682 | 69216605 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 604,747 | 0.001606 | 69216605 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 513,831 | 1,121.456903 | 69216605 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 488,419 | 0.801173 | 69216605 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 488,397 | 4,221,591.621252 | 69216605 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 483,759 | 0.000003 | 69216605 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 477,310 | 0.279718 | 69216605 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 452,733 | 1,453.229707 | 69216605 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 452,676 | 0.025364 | 69216605 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 440,100 | 1.001494 | 69216605 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 430,949 | 1,448.965852 | 69216605 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 420,438 | 4,328.461635 | 69216605 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 416,081 | 547,190.737716 | 69216605 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 361,135 | 2.021672 | 69216605 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 340,358 | 385.228305 | 69216605 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 337,046 | 0.000007 | 69216605 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 311,614 | 0.040377 | 69216605 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 301,372 | 1.001422 | 69216605 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/MAI (stable) | 3000 | 301,167 | 1.360992 | 69216605 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 290,853 | 6,042.085942 | 69216605 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 280,782 | 2,939,868.255463 | 69216605 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2739 | 258,825 | 66.148794 | 69216605 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,709 | 31.284737 | 69216605 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,892 | 0.701169 | 69216605 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 3727 ; routes examinées : 40296324 ; candidats optimisés : 20078 ; net attendu > 0 : 24 ; dernier cycle 263.3 ms
- Rejets (moteur) : {'spread_below_threshold': 39159715, 'liquidity_below_min': 674944, 'negative_expected_net': 20054, 'borrow_bound_too_small': 3761, 'cycle_budget_exhausted': 763}
- Enregistrements de la session : 4130 ; net attendu > 0 : 24 ; simulés (eth_call de la vraie tx) : 5 (ok 4, échec 1) ; étiquettes ghost N+1 : 0/4 positives
- Décisions : {'REJECTED': 4130} ; motifs de rejet : {'below_safety_margin': 18, 'negative_expected_net': 4106, 'p_lower_below_threshold': 24, 'sim_below_estimate': 3, 'simulated_net_nonpositive': 3, 'simulation_failed': 1}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 69208741 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 45.768155 USDC | 0.012255 USDC | 0.000000 USDC | 0.003043 USDC | 0.009212 USDC (0.0085 €) | — | 2.01 | 0.248 (n=35) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.25<0.75) |
| 69208757 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 45.768155 USDC | 0.012255 USDC | 0.000000 USDC | 0.003043 USDC | 0.009212 USDC (0.0085 €) | 0.009212 USDC | 2.01 | 0.241 (n=36) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 69208741 | WETH→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.031875 WETH | 0.000008 WETH | 0.000000 WETH | 0.000002 WETH | 0.000006 WETH (0.0085 €) | — | 2.00 | 0.248 (n=35) | REJECTED | below_safety_margin(6368890743960<6374923822575), p_lower_below_threshold(0.25<0.75) |
| 69208757 | WETH→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.031875 WETH | 0.000008 WETH | 0.000000 WETH | 0.000002 WETH | 0.000006 WETH (0.0085 €) | — | 2.00 | 0.241 (n=36) | REJECTED | below_safety_margin(6368890743960<6374923822575), p_lower_below_threshold(0.24<0.75) |
| 69208741 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 34.946966 USDC | 0.005899 USDC | 0.000000 USDC | 0.003043 USDC | 0.002856 USDC (0.0026 €) | — | 0.82 | 0.248 (n=35) | REJECTED | below_safety_margin(2856<6989), p_lower_below_threshold(0.25<0.75) |
| 69208757 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 34.946966 USDC | 0.005899 USDC | 0.000000 USDC | 0.003043 USDC | 0.002856 USDC (0.0026 €) | — | 0.82 | 0.241 (n=36) | REJECTED | below_safety_margin(2856<6989), p_lower_below_threshold(0.24<0.75) |
| 69208741 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.024185 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000002 WETH (0.0026 €) | — | 0.82 | 0.248 (n=35) | REJECTED | below_safety_margin(1971389089918<4837029041391), p_lower_below_threshold(0.25<0.75) |
| 69208757 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.024185 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000002 WETH (0.0026 €) | — | 0.82 | 0.241 (n=36) | REJECTED | below_safety_margin(1971389089918<4837029041391), p_lower_below_threshold(0.24<0.75) |
| 69216461 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 2.260113 USDC | 0.005321 USDC | 0.000000 USDC | 0.004354 USDC | 0.000967 USDC (0.0009 €) | -0.001809 USDC | 4.28 | 0.244 (n=1393) | REJECTED | sim_below_estimate(2545<5321), simulated_net_nonpositive, p_lower_below_threshold(0.24<0.75) |
| 69216461 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.001564 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0009 €) | -0.000001 WETH | 4.21 | 0.244 (n=1393) | REJECTED | sim_below_estimate(1750439576794<3670146866108), simulated_net_nonpositive, p_lower_below_threshold(0.24<0.75) |
| 69216461 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 2.344832 USDC | 0.004880 USDC | 0.000000 USDC | 0.004354 USDC | 0.000526 USDC (0.0005 €) | — | 2.24 | 0.294 (n=1769) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 69216461 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.001624 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0005 €) | -0.000002 WETH | 2.19 | 0.294 (n=1769) | REJECTED | sim_below_estimate(1372444193662<3366985744619), simulated_net_nonpositive, p_lower_below_threshold(0.29<0.75) |
| 69216461 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 2.334266 USDC | 0.004814 USDC | 0.000000 USDC | 0.004354 USDC | 0.000460 USDC (0.0004 €) | — | 1.97 | 0.294 (n=1769) | REJECTED | below_safety_margin(460<466), p_lower_below_threshold(0.29<0.75) |
| 69216461 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.001624 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0004 €) | — | 1.90 | 0.294 (n=1769) | REJECTED | below_safety_margin(309302449499<324820856146), p_lower_below_threshold(0.29<0.75) |
| 69216461 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 2.310214 USDC | 0.004784 USDC | 0.000000 USDC | 0.004354 USDC | 0.000430 USDC (0.0004 €) | — | 1.86 | 0.294 (n=1769) | REJECTED | below_safety_margin(430<462), p_lower_below_threshold(0.29<0.75) |
| 69216461 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.001622 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0004 €) | — | 1.78 | 0.294 (n=1769) | REJECTED | below_safety_margin(288979289858<324352065278), p_lower_below_threshold(0.29<0.75) |
| 69216461 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 2.311116 USDC | 0.004727 USDC | 0.000000 USDC | 0.004354 USDC | 0.000373 USDC (0.0003 €) | — | 1.61 | 0.294 (n=1769) | REJECTED | below_safety_margin(373<462), p_lower_below_threshold(0.29<0.75) |
| 69216461 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 2.295449 USDC | 0.004725 USDC | 0.000000 USDC | 0.004354 USDC | 0.000371 USDC (0.0003 €) | — | 1.62 | 0.294 (n=1769) | REJECTED | below_safety_margin(371<459), p_lower_below_threshold(0.29<0.75) |
| 69216461 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 2.341949 USDC | 0.004719 USDC | 0.000000 USDC | 0.004354 USDC | 0.000365 USDC (0.0003 €) | — | 1.56 | 0.294 (n=1769) | REJECTED | below_safety_margin(365<468), p_lower_below_threshold(0.29<0.75) |
| 69216461 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.001605 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0003 €) | — | 1.55 | 0.294 (n=1769) | REJECTED | below_safety_margin(249239808089<321049393783), p_lower_below_threshold(0.29<0.75) |
| 69216461 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[sushiswap_v3]→WETH | 0.001605 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0003 €) | — | 1.54 | 0.294 (n=1769) | REJECTED | below_safety_margin(247902414258<321049393783), p_lower_below_threshold(0.29<0.75) |
| 69216461 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.001605 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0003 €) | — | 1.51 | 0.294 (n=1769) | REJECTED | below_safety_margin(243063512560<321049393783), p_lower_below_threshold(0.29<0.75) |
| 69216461 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 2.226530 USDC | 0.004393 USDC | 0.000000 USDC | 0.004354 USDC | 0.000039 USDC (0.0000 €) | — | 0.18 | 0.294 (n=1769) | REJECTED | below_safety_margin(39<445), p_lower_below_threshold(0.29<0.75) |
| 69216461 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.001563 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0000 €) | — | 0.12 | 0.294 (n=1769) | REJECTED | below_safety_margin(17989863478<312637282988), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9244 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
