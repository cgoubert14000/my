# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-09T02:38:44+00:00 ; durée 70.18 min ; blocs 67946667 → 67967715 (7173 vus)

## Connexion
- Requêtes RPC : 63568 ; erreurs : 0 ; latence p50/p95 : 121.3/989.6 ms
- Rafraîchissements d'état : 7173 ; âge des données au dernier bloc : 5.56 s ; changements de frais LP observés (pools à frais dynamiques) : 2405
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 10379 ; cycles déclenchés par événement : 2586 ; avance médiane sur le rafraîchissement multicall : 147 ms
- Gaz : base fee 0.005015 gwei ; prix ETH (pool le plus profond) : 1,419.77 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 382 pools, 229 jetons, 11526 routes
- Par DEX : uniswap_v3 113, aerodrome 152, aerodrome_slipstream 80, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 132 (rejetés 2) → 537 jetons ; pools candidats 3511 (énumérés 231, par paires 0), mesurés 384, sous le plancher de 10000.0 $ : 2 → gardés 382 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1429.049583, 'cbBTC': 47401.532482, 'AERO': 0.309605}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,775,616 | 1,419.772309 | 67967715 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,214,457 | 0.030103 | 67967715 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,599,958 | 0.030134 | 67967715 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,068,221 | 62.983178 | 67967715 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,407,986 | 0.000021 | 67967715 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,029,752 | 1,416.473044 | 67967715 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,915,620 | 0.030111 | 67967715 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,479,965 | 1.000001 | 67967715 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,463,197 | 1,415.915703 | 67967715 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,293,053 | 3.259253 | 67967715 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,136,572 | 41,310.814586 | 67967715 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 247 | 1,798,999 | 1,416.103256 | 67967715 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,575,508 | 0.000021 | 67967715 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,725 | 0.856118 | 67967715 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,323,546 | 1,165,275.185364 | 67967715 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,316,825 | 0.030123 | 67967715 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,144,701 | 13.347433 | 67967715 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,067,187 | 62.672554 | 67967715 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,060,965 | 0.000000 | 67967715 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 1,034,366 | 0.044322 | 67967715 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,033,491 | 90.975841 | 67967715 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,028,315 | 1,420.176388 | 67967715 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,025,623 | 0.000021 | 67967715 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 903,497 | 0.005699 | 67967715 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 858,918 | 432.411831 | 67967715 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 809,842 | 14,328.381648 | 67967715 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 749,135 | 4,628.992095 | 67967715 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 741,007 | 31,641,165.948364 | 67967715 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 702,319 | 0.000021 | 67967715 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 687,588 | 0.013149 | 67967715 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 671,630 | 507,243.434187 | 67967715 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| aerodrome | USDC/NOCK | 3000 | 658,275 | 80.437293 | 67967715 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 652,807 | 0.000000 | 67967715 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 650,304 | 21,657,331.743078 | 67967715 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 631,530 | 0.036213 | 67967715 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 618,535 | 0.001656 | 67967715 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome_slipstream | USDC/SAPIEN | 4565 | 614,596 | 31.237425 | 67967715 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | ELSA/USDC | 100 | 613,626 | 0.098566 | 67967715 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/MORPHO | 3000 | 483,779 | 1,171.018914 | 67967715 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 479,708 | 0.801173 | 67967715 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 470,491 | 4,381,528.575590 | 67967715 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 463,746 | 0.264992 | 67967715 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 453,495 | 1,420.233615 | 67967715 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 440,283 | 0.024398 | 67967715 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 435,549 | 1.001967 | 67967715 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 425,074 | 1,416.597755 | 67967715 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 423,830 | 507,254.167348 | 67967715 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/AERO | 10000 | 404,871 | 4,598.932181 | 67967715 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 353,690 | 369.760653 | 67967715 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 349,610 | 1.869789 | 67967715 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,686 | 1.349301 | 67967715 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 318,941 | 0.000006 | 67967715 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 312,143 | 0.040515 | 67967715 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 310,767 | 1.002007 | 67967715 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 297,489 | 5,571.348806 | 67967715 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 285,802 | 2,740,481.374706 | 67967715 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2712 | 278,829 | 62.952774 | 67967715 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | CRV/cbBTC | 3000 | 278,694 | 0.000003 | 67967715 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | USDC/TALNT | 3000 | 256,937 | 31.229280 | 67967715 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,757 | 0.700527 | 67967715 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 9758 ; routes examinées : 112470708 ; candidats optimisés : 171803 ; net attendu > 0 : 86 ; dernier cycle 313.8 ms
- Rejets (moteur) : {'spread_below_threshold': 109013303, 'liquidity_below_min': 2269651, 'negative_expected_net': 171717, 'borrow_bound_too_small': 35412, 'cycle_budget_exhausted': 12893}
- Enregistrements de la session : 85212 ; net attendu > 0 : 86 ; simulés (eth_call de la vraie tx) : 9 (ok 7, échec 2) ; étiquettes ghost N+1 : 5/7 positives
- Décisions : {'REJECTED': 85212} ; motifs de rejet : {'below_safety_margin': 67, 'negative_expected_net': 85126, 'p_lower_below_threshold': 86, 'sim_below_estimate': 1, 'simulation_failed': 2, 'stale_data': 18}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67965496 | USDC→[pancakeswap_v3]→ICNT→[uniswap_v3]→USDC | 95.093850 USDC | 0.109130 USDC | 0.000000 USDC | 0.003211 USDC | 0.105919 USDC (0.0974 €) | 0.105919 USDC | 11.14 | 0.011 (n=124) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 67965756 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.092367 WETH | 0.000021 WETH | 0.000000 WETH | 0.000002 WETH | 0.000019 WETH (0.0246 €) | 0.000019 WETH | 2.03 | 0.124 (n=405) | REJECTED | p_lower_below_threshold(0.12<0.75) |
| 67965756 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 130.275890 USDC | 0.029868 USDC | 0.000000 USDC | 0.003256 USDC | 0.026612 USDC (0.0245 €) | — | 2.04 | 0.124 (n=405) | REJECTED | p_lower_below_threshold(0.12<0.75) |
| 67965756 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.051460 WETH | 0.000011 WETH | 0.000000 WETH | 0.000002 WETH | 0.000008 WETH (0.0110 €) | — | 1.63 | 0.124 (n=405) | REJECTED | below_safety_margin(8365967106866<10292067817834), p_lower_below_threshold(0.12<0.75) |
| 67965756 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 72.953609 USDC | 0.015125 USDC | 0.000000 USDC | 0.003256 USDC | 0.011869 USDC (0.0109 €) | — | 1.63 | 0.124 (n=405) | REJECTED | below_safety_margin(11869<14590), p_lower_below_threshold(0.12<0.75) |
| 67965756 | WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.011842 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0078 €) | 0.000006 WETH | 5.02 | 0.244 (n=1387) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67965756 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC | 16.784634 USDC | 0.012783 USDC | 0.000000 USDC | 0.004357 USDC | 0.008426 USDC (0.0078 €) | — | 5.02 | 0.244 (n=1387) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67965757 | WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.011207 WETH | 0.000008 WETH | 0.000000 WETH | 0.000003 WETH | 0.000005 WETH (0.0070 €) | 0.000002 WETH | 4.74 | 0.357 (n=677) | REJECTED | sim_below_estimate(5023420008430<8397520802212), p_lower_below_threshold(0.36<0.75) |
| 67965757 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC | 15.862602 USDC | 0.011918 USDC | 0.000000 USDC | 0.004391 USDC | 0.007527 USDC (0.0069 €) | — | 4.75 | 0.357 (n=677) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 67965756 | WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.011259 WETH | 0.000008 WETH | 0.000000 WETH | 0.000003 WETH | 0.000005 WETH (0.0069 €) | 0.000005 WETH | 4.66 | 0.244 (n=1387) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67965756 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC | 15.849605 USDC | 0.011799 USDC | 0.000000 USDC | 0.004357 USDC | 0.007442 USDC (0.0068 €) | — | 4.70 | 0.244 (n=1387) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67965756 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 69.946153 USDC | 0.010905 USDC | 0.000000 USDC | 0.004357 USDC | 0.006548 USDC (0.0060 €) | — | 0.94 | 0.293 (n=1767) | REJECTED | below_safety_margin(6548<13989), p_lower_below_threshold(0.29<0.75) |
| 67965756 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.045774 WETH | 0.000008 WETH | 0.000000 WETH | 0.000003 WETH | 0.000005 WETH (0.0059 €) | — | 0.99 | 0.293 (n=1767) | REJECTED | below_safety_margin(4540566420245<9154738797660), p_lower_below_threshold(0.29<0.75) |
| 67964878 | USDC→[pancakeswap_v3]→ELSA→[uniswap_v3]→USDC | 25.924960 USDC | 0.009674 USDC | 0.000000 USDC | 0.003217 USDC | 0.006457 USDC (0.0059 €) | — | 2.49 | 0.125 (n=404) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.12<0.75) |
| 67964881 | USDC→[pancakeswap_v3]→ELSA→[uniswap_v3]→USDC | 25.924960 USDC | 0.009674 USDC | 0.000000 USDC | 0.003217 USDC | 0.006457 USDC (0.0059 €) | — | 2.49 | 0.125 (n=404) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.12<0.75) |
| 67965756 | cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.001444 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0057 €) | — | 0.90 | 0.293 (n=1767) | REJECTED | below_safety_margin(13<28), p_lower_below_threshold(0.29<0.75) |
| 67965757 | WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.010404 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0051 €) | 0.000008 WETH | 3.73 | 0.245 (n=1389) | REJECTED | p_lower_below_threshold(0.25<0.75) |
| 67965757 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC | 14.664200 USDC | 0.009883 USDC | 0.000000 USDC | 0.004391 USDC | 0.005492 USDC (0.0051 €) | — | 3.75 | 0.245 (n=1389) | REJECTED | p_lower_below_threshold(0.25<0.75) |
| 67965757 | WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.009633 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0038 €) | 0.000003 WETH | 3.04 | 0.357 (n=677) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 67965757 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC | 13.540433 USDC | 0.008534 USDC | 0.000000 USDC | 0.004391 USDC | 0.004143 USDC (0.0038 €) | — | 3.06 | 0.357 (n=677) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 67965756 | WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.009541 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0038 €) | — | 3.01 | 0.357 (n=677) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 67965756 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC | 13.439640 USDC | 0.008425 USDC | 0.000000 USDC | 0.004357 USDC | 0.004068 USDC (0.0037 €) | — | 3.03 | 0.357 (n=677) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 67965757 | WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.009269 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0034 €) | — | 2.83 | 0.293 (n=1767) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 67965757 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC | 13.029758 USDC | 0.008101 USDC | 0.000000 USDC | 0.004391 USDC | 0.003710 USDC (0.0034 €) | — | 2.85 | 0.293 (n=1767) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 67965756 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.014440 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0020 €) | — | 1.06 | 0.369 (n=173) | REJECTED | below_safety_margin(1525535699384<2887969417976), p_lower_below_threshold(0.37<0.75) |

## Fiabilité et décision
- Observations ghost : 9213 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
