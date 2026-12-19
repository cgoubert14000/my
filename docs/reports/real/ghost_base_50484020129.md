# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-19T17:26:36+00:00 ; durée 317.47 min ; blocs 72458844 → 72554089 (14533 vus)

## Connexion
- Requêtes RPC : 217906 ; erreurs : 395 ; latence p50/p95 : 241.0/999.9 ms
- Rafraîchissements d'état : 14534 ; âge des données au dernier bloc : 2.97 s ; changements de frais LP observés (pools à frais dynamiques) : 7577
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 14134 ; cycles déclenchés par événement : 3766 ; avance médiane sur le rafraîchissement multicall : 140 ms
- Gaz : base fee 0.007555 gwei ; prix ETH (pool le plus profond) : 1,536.76 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 384 pools, 225 jetons, 11722 routes
- Par DEX : uniswap_v3 117, aerodrome 149, aerodrome_slipstream 81, pancakeswap_v3 27, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 128 (rejetés 2) → 533 jetons ; pools candidats 3497 (énumérés 228, par paires 0), mesurés 386, sous le plancher de 10000.0 $ : 2 → gardés 384 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1562.797973, 'cbBTC': 47142.994929, 'AERO': 0.397151}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 70,700,855 | 1,536.763725 | 72554089 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,306,339 | 0.032856 | 72554089 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,954,865 | 55.151516 | 72554089 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,663,268 | 0.032934 | 72554089 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,665,628 | 1,533.336668 | 72554089 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,316,884 | 0.000021 | 72554089 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,880,520 | 0.032842 | 72554089 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,678,247 | 1,533.449798 | 72554089 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,499,180 | 2.517492 | 72554089 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,366,358 | 1.000114 | 72554089 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,253,597 | 43,503.245121 | 72554089 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 1014 | 1,860,989 | 1,533.973971 | 72554089 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,690,625 | 0.000021 | 72554089 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,368,821 | 1,276,404.534245 | 72554089 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2725 | 1,303,595 | 0.032921 | 72554089 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,298,086 | 55.220378 | 72554089 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,269,829 | 0.035575 | 72554089 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,098,893 | 0.000000 | 72554089 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,070,594 | 1,537.212501 | 72554089 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,054,178 | 87.440221 | 72554089 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,034,866 | 17.326734 | 72554089 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 996,340 | 0.000021 | 72554089 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 976,302 | 0.005660 | 72554089 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 912,486 | 474.157602 | 72554089 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 898,034 | 0.868038 | 72554089 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/AERO | 3000 | 847,069 | 3,877.930170 | 72554089 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 804,169 | 14,387.964225 | 72554089 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 800,062 | 31,781,361.806731 | 72554089 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 797,473 | 0.000000 | 72554089 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | USDC/SAPIEN | 4595 | 791,023 | 23.087417 | 72554089 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/BRETT | 10000 | 696,412 | 574,224.591064 | 72554089 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 682,764 | 0.000021 | 72554089 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/TOSHI | 10000 | 651,152 | 23,822,022.293422 | 72554089 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 640,194 | 895.962721 | 72554089 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | ELSA/USDC | 100 | 635,586 | 0.104904 | 72554089 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 622,627 | 0.035363 | 72554089 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 616,487 | 0.001672 | 72554089 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 613,426 | 0.010535 | 72554089 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | CRV/cbBTC | 3000 | 603,028 | 0.000003 | 72554089 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | USDC/NOCK | 3000 | 598,312 | 97.368111 | 72554089 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | USDC/USDT | 100 | 540,036 | 1.000855 | 72554089 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 520,361 | 0.797715 | 72554089 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 513,759 | 4,318,010.686882 | 72554089 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 513,620 | 0.322752 | 72554089 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 479,537 | 0.027497 | 72554089 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 464,251 | 3,897.859184 | 72554089 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4121 | 431,426 | 573,347.987713 | 72554089 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 429,947 | 1,533.383986 | 72554089 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 381,576 | 348.229132 | 72554089 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | WETH/USDC | 3000 | 373,733 | 1,537.602667 | 72554089 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/USDT | 17 | 372,526 | 1.000958 | 72554089 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 361,512 | 0.000008 | 72554089 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 338,748 | 2.331710 | 72554089 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 319,253 | 0.042381 | 72554089 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/MORPHO | 10000 | 312,145 | 0.578360 | 72554089 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,493 | 1.357931 | 72554089 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 295,960 | 6,152.267043 | 72554089 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 293,050 | 3,073,343.813894 | 72554089 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8472 | 279,921 | 55.133588 | 72554089 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/AERO | 10000 | 275,685 | 3,897.673310 | 72554089 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 18299 ; routes examinées : 214500878 ; candidats optimisés : 185103 ; net attendu > 0 : 133 ; dernier cycle 756.0 ms
- Rejets (moteur) : {'spread_below_threshold': 209472594, 'liquidity_below_min': 3070303, 'negative_expected_net': 184970, 'borrow_bound_too_small': 18936, 'unquotable': 11802, 'cycle_budget_exhausted': 10953}
- Enregistrements de la session : 64978 ; net attendu > 0 : 133 ; simulés (eth_call de la vraie tx) : 11 (ok 8, échec 3) ; étiquettes ghost N+1 : 8/11 positives
- Décisions : {'REJECTED': 64978} ; motifs de rejet : {'below_safety_margin': 43, 'negative_expected_net': 64845, 'p_lower_below_threshold': 129, 'reliability_not_demonstrated': 4, 'simulation_failed': 3}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 72515580 | cbBTC→[uniswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.001891 cbBTC | 0.000006 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000006 cbBTC (0.2714 €) | — | 33.00 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[uniswap_v3]→USDC | 88.468488 USDC | 0.299049 USDC | 0.000000 USDC | 0.004706 USDC | 0.294343 USDC (0.2708 €) | — | 33.27 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.001884 cbBTC | 0.000006 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000006 cbBTC (0.2701 €) | — | 32.96 | 0.139 (n=73) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 91.742718 USDC | 0.297439 USDC | 0.000000 USDC | 0.004706 USDC | 0.292733 USDC (0.2693 €) | — | 31.91 | 0.139 (n=73) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 72515580 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.001498 cbBTC | 0.000005 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000005 cbBTC (0.2288 €) | — | 35.12 | 0.139 (n=73) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 72515580 | cbBTC→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.001724 cbBTC | 0.000005 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000005 cbBTC (0.2288 €) | — | 30.52 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 74.593737 USDC | 0.252984 USDC | 0.000000 USDC | 0.004943 USDC | 0.248041 USDC (0.2282 €) | — | 33.25 | 0.139 (n=73) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→USDC | 84.618091 USDC | 0.252593 USDC | 0.000000 USDC | 0.004706 USDC | 0.247887 USDC (0.2281 €) | — | 29.29 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | cbBTC→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.000597 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0857 €) | — | 32.98 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→USDC | 28.488660 USDC | 0.096955 USDC | 0.000000 USDC | 0.004706 USDC | 0.092249 USDC (0.0849 €) | — | 32.38 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | cbBTC→[uniswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.001001 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0757 €) | — | 17.38 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[uniswap_v3]→USDC | 47.123900 USDC | 0.086336 USDC | 0.000000 USDC | 0.004706 USDC | 0.081630 USDC (0.0751 €) | — | 17.32 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 72515580 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.017559 WETH | 0.000052 WETH | 0.000000 WETH | 0.000003 WETH | 0.000049 WETH (0.0704 €) | 0.000049 WETH | 27.87 | 0.139 (n=73) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 27.397454 USDC | 0.081102 USDC | 0.000000 USDC | 0.004706 USDC | 0.076396 USDC (0.0703 €) | — | 27.88 | 0.139 (n=73) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 72515580 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.017413 WETH | 0.000051 WETH | 0.000000 WETH | 0.000003 WETH | 0.000048 WETH (0.0688 €) | 0.000048 WETH | 27.48 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 27.126778 USDC | 0.079388 USDC | 0.000000 USDC | 0.004706 USDC | 0.074682 USDC (0.0687 €) | — | 27.53 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | WETH→[sushiswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.017017 WETH | 0.000051 WETH | 0.000000 WETH | 0.000003 WETH | 0.000048 WETH (0.0685 €) | 0.000048 WETH | 27.99 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[sushiswap_v3]→USDC | 26.477817 USDC | 0.079047 USDC | 0.000000 USDC | 0.004706 USDC | 0.074341 USDC (0.0684 €) | — | 28.08 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.017280 WETH | 0.000051 WETH | 0.000000 WETH | 0.000003 WETH | 0.000048 WETH (0.0683 €) | — | 27.50 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 26.903562 USDC | 0.078890 USDC | 0.000000 USDC | 0.004706 USDC | 0.074184 USDC (0.0682 €) | — | 27.57 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.017232 WETH | 0.000050 WETH | 0.000000 WETH | 0.000003 WETH | 0.000047 WETH (0.0676 €) | — | 27.28 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 26.834533 USDC | 0.078077 USDC | 0.000000 USDC | 0.004706 USDC | 0.073371 USDC (0.0675 €) | — | 27.34 | 0.089 (n=76) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 72515580 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.017176 WETH | 0.000050 WETH | 0.000000 WETH | 0.000003 WETH | 0.000047 WETH (0.0672 €) | — | 27.23 | 0.139 (n=73) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 72515580 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 26.647754 USDC | 0.077702 USDC | 0.000000 USDC | 0.004706 USDC | 0.072996 USDC (0.0672 €) | — | 27.39 | 0.139 (n=73) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 72515580 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.016739 WETH | 0.000049 WETH | 0.000000 WETH | 0.000003 WETH | 0.000046 WETH (0.0666 €) | — | 27.67 | 0.014 (n=150) | REJECTED | p_lower_below_threshold(0.01<0.75) |

## Fiabilité et décision
- Observations ghost : 9361 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
