# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-23T03:17:27+00:00 ; durée 302.02 min ; blocs 73936732 → 74027343 (28483 vus)

## Connexion
- Requêtes RPC : 244819 ; erreurs : 48 ; latence p50/p95 : 108.0/1,285.4 ms
- Rafraîchissements d'état : 28483 ; âge des données au dernier bloc : 2.92 s ; changements de frais LP observés (pools à frais dynamiques) : 13612
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 57295 ; cycles déclenchés par événement : 13312 ; avance médiane sur le rafraîchissement multicall : 118 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,523.88 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 381 pools, 224 jetons, 11626 routes
- Par DEX : uniswap_v3 117, aerodrome 148, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 126 (rejetés 2) → 531 jetons ; pools candidats 3480 (énumérés 227, par paires 0), mesurés 384, sous le plancher de 10000.0 $ : 3 → gardés 381 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1563.897631, 'cbBTC': 48565.983976, 'AERO': 0.397489}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,050,186 | 1,523.881300 | 74027343 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 23,079,915 | 0.032234 | 74027343 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,057,195 | 52.668947 | 74027343 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,503,906 | 0.032206 | 74027343 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,717,874 | 1,521.907982 | 74027343 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,483,691 | 0.000021 | 74027343 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,649,302 | 1,522.226814 | 74027343 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,618,897 | 0.032246 | 74027343 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,484,016 | 1.000003 | 74027343 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,382,522 | 2.645133 | 74027343 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,199,375 | 44,910.397681 | 74027343 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 107 | 1,817,265 | 1,522.411024 | 74027343 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,704,519 | 0.000021 | 74027343 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,356,228 | 0.866697 | 74027343 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,302,662 | 52.597875 | 74027343 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,293,652 | 0.032228 | 74027343 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,265,724 | 1,467,884.517807 | 74027343 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,233,950 | 0.034807 | 74027343 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,066,740 | 1,523.330894 | 74027343 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,063,804 | 85.864957 | 74027343 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,016,025 | 18.229933 | 74027343 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,002,216 | 0.000000 | 74027343 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 966,814 | 0.005576 | 74027343 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 520 | 966,538 | 0.000021 | 74027343 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 902,880 | 470.076046 | 74027343 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | DRB/WETH | 10000 | 826,252 | 0.000000 | 74027343 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/AERO | 3000 | 819,691 | 4,024.314248 | 74027343 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 810,080 | 14,576.237556 | 74027343 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 798,835 | 31,270,286.259548 | 74027343 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 775,598 | 23.866245 | 74027343 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 687,185 | 0.000021 | 74027343 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 683,194 | 592,818.563623 | 74027343 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 674,831 | 0.012694 | 74027343 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 643,614 | 23,966,678.550484 | 74027343 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 641,991 | 0.037147 | 74027343 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/MORPHO | 3000 | 633,077 | 1,002.417660 | 74027343 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 616,823 | 91.611800 | 74027343 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 616,553 | 0.001637 | 74027343 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 591,916 | 0.091648 | 74027343 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | TIG/USDC | 10000 | 551,147 | 0.372256 | 74027343 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 531,524 | 0.000003 | 74027343 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 520,411 | 1.001155 | 74027343 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 515,912 | 0.797874 | 74027343 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 506,237 | 4,374,430.984766 | 74027343 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 452,683 | 0.025250 | 74027343 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 450,567 | 3,993.817537 | 74027343 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 420,890 | 596,418.374513 | 74027343 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 418,653 | 1,522.035639 | 74027343 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 393,021 | 356.321581 | 74027343 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 11 | 384,484 | 1.001103 | 74027343 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 367,609 | 1,525.412099 | 74027343 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/cbZEC | 10000 | 353,820 | 2.089097 | 74027343 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 351,487 | 0.000008 | 74027343 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 320,509 | 0.042715 | 74027343 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 293,672 | 1.387024 | 74027343 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 289,194 | 3,118,466.293622 | 74027343 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | WETH/SPX | 10000 | 281,638 | 6,050.567924 | 74027343 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 276,594 | 0.032233 | 74027343 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | EURC/USDC | 500 | 274,491 | 1.069641 | 74027343 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| uniswap_v3 | WETH/AERO | 10000 | 263,212 | 4,004.555312 | 74027343 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 41794 ; routes examinées : 485897044 ; candidats optimisés : 212461 ; net attendu > 0 : 29 ; dernier cycle 1679.8 ms
- Rejets (moteur) : {'spread_below_threshold': 471939928, 'liquidity_below_min': 7928360, 'negative_expected_net': 212432, 'borrow_bound_too_small': 45492, 'cycle_budget_exhausted': 23938, 'unquotable': 6424}
- Enregistrements de la session : 37153 ; net attendu > 0 : 29 ; simulés (eth_call de la vraie tx) : 3 (ok 3, échec 0) ; étiquettes ghost N+1 : 3/3 positives
- Décisions : {'REJECTED': 37153} ; motifs de rejet : {'below_safety_margin': 5, 'negative_expected_net': 37124, 'p_lower_below_threshold': 25, 'reliability_not_demonstrated': 4, 'sim_below_estimate': 1}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 73939116 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→WBTC→[uniswap_v3]→cbBTC | 0.000281 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0122 €) | — | 9.60 | 0.175 (n=78) | REJECTED | p_lower_below_threshold(0.17<0.75) |
| 73939116 | WETH→[aerodrome]→WBTC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.008836 WETH | 0.000012 WETH | 0.000000 WETH | 0.000004 WETH | 0.000008 WETH (0.0122 €) | 0.000009 WETH | 9.51 | 0.175 (n=78) | REJECTED | p_lower_below_threshold(0.17<0.75) |
| 73939116 | USDC→[aerodrome]→AUKI→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 16.789288 USDC | 0.017906 USDC | 0.000000 USDC | 0.005729 USDC | 0.012177 USDC (0.0112 €) | — | 7.25 | 0.194 (n=362) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 73939116 | WETH→[uniswap_v3]→USDC→[aerodrome]→AUKI→[uniswap_v3]→WETH | 0.010757 WETH | 0.000011 WETH | 0.000000 WETH | 0.000004 WETH | 0.000008 WETH (0.0112 €) | 0.000005 WETH | 7.16 | 0.194 (n=362) | REJECTED | sim_below_estimate(8613193188978<11332492548233), p_lower_below_threshold(0.19<0.75) |
| 73939116 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→WBTC→[uniswap_v3]→cbBTC | 0.000267 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0104 €) | — | 8.63 | 0.086 (n=238) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 73939116 | WETH→[aerodrome]→WBTC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.008484 WETH | 0.000011 WETH | 0.000000 WETH | 0.000004 WETH | 0.000007 WETH (0.0103 €) | 0.000007 WETH | 8.37 | 0.086 (n=238) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 73939116 | USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 15.390588 USDC | 0.016324 USDC | 0.000000 USDC | 0.005729 USDC | 0.010595 USDC (0.0097 €) | — | 6.88 | 0.331 (n=266) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 73939116 | WETH→[uniswap_v3]→USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH | 0.009774 WETH | 0.000010 WETH | 0.000000 WETH | 0.000004 WETH | 0.000007 WETH (0.0097 €) | — | 6.85 | 0.331 (n=266) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 73939116 | USDC→[aerodrome]→AUKI→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 15.403590 USDC | 0.014759 USDC | 0.000000 USDC | 0.005729 USDC | 0.009030 USDC (0.0083 €) | — | 5.86 | 0.331 (n=266) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 73939116 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AUKI→[uniswap_v3]→WETH | 0.009813 WETH | 0.000009 WETH | 0.000000 WETH | 0.000004 WETH | 0.000006 WETH (0.0083 €) | — | 5.82 | 0.331 (n=266) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 73939116 | USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 14.100959 USDC | 0.013426 USDC | 0.000000 USDC | 0.005729 USDC | 0.007697 USDC (0.0071 €) | — | 5.46 | 0.220 (n=152) | REJECTED | p_lower_below_threshold(0.22<0.75) |
| 73939116 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH | 0.009006 WETH | 0.000008 WETH | 0.000000 WETH | 0.000004 WETH | 0.000005 WETH (0.0071 €) | — | 5.40 | 0.220 (n=152) | REJECTED | p_lower_below_threshold(0.22<0.75) |
| 73939116 | USDC→[aerodrome]→AUKI→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 14.079923 USDC | 0.012282 USDC | 0.000000 USDC | 0.005729 USDC | 0.006553 USDC (0.0060 €) | — | 4.65 | 0.194 (n=362) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 73939116 | WETH→[uniswap_v3]→USDC→[aerodrome]→AUKI→[uniswap_v3]→WETH | 0.008961 WETH | 0.000008 WETH | 0.000000 WETH | 0.000004 WETH | 0.000004 WETH (0.0060 €) | — | 4.62 | 0.194 (n=362) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 73939116 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→WBTC→[uniswap_v3]→cbBTC | 0.000237 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0059 €) | — | 5.49 | 0.331 (n=266) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 73939116 | USDC→[aerodrome]→AUKI→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 13.675591 USDC | 0.011920 USDC | 0.000000 USDC | 0.005729 USDC | 0.006191 USDC (0.0057 €) | — | 4.53 | 0.331 (n=266) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 73939116 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AUKI→[uniswap_v3]→WETH | 0.008720 WETH | 0.000008 WETH | 0.000000 WETH | 0.000004 WETH | 0.000004 WETH (0.0057 €) | — | 4.49 | 0.331 (n=266) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 73939116 | WETH→[aerodrome]→WBTC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.007483 WETH | 0.000007 WETH | 0.000000 WETH | 0.000004 WETH | 0.000004 WETH (0.0056 €) | — | 5.17 | 0.331 (n=266) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 73939116 | cbBTC→[uniswap_v3]→WETH→[aerodrome]→WBTC→[uniswap_v3]→cbBTC | 0.000237 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0054 €) | — | 5.06 | 0.194 (n=362) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 73939116 | WETH→[aerodrome]→WBTC→[uniswap_v3]→cbBTC→[uniswap_v3]→WETH | 0.007483 WETH | 0.000007 WETH | 0.000000 WETH | 0.000004 WETH | 0.000004 WETH (0.0054 €) | — | 4.99 | 0.194 (n=362) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 73939116 | USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 12.806889 USDC | 0.011166 USDC | 0.000000 USDC | 0.005729 USDC | 0.005437 USDC (0.0050 €) | — | 4.25 | 0.331 (n=266) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 73939116 | WETH→[uniswap_v3]→USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH | 0.008160 WETH | 0.000007 WETH | 0.000000 WETH | 0.000004 WETH | 0.000003 WETH (0.0050 €) | — | 4.21 | 0.331 (n=266) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 73939116 | USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 12.607632 USDC | 0.010859 USDC | 0.000000 USDC | 0.005729 USDC | 0.005130 USDC (0.0047 €) | — | 4.07 | 0.220 (n=152) | REJECTED | p_lower_below_threshold(0.22<0.75) |
| 73939116 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH | 0.007920 WETH | 0.000007 WETH | 0.000000 WETH | 0.000004 WETH | 0.000003 WETH (0.0047 €) | — | 4.10 | 0.220 (n=152) | REJECTED | p_lower_below_threshold(0.22<0.75) |
| 73947293 | USDC→[uniswap_v2]→WETH→[uniswap_v3]→USDC | 36.586488 USDC | 0.004323 USDC | 0.000000 USDC | 0.003070 USDC | 0.001253 USDC (0.0012 €) | — | 0.34 | 0.001 (n=8) | REJECTED | below_safety_margin(1253<7317), reliability_not_demonstrated |

## Fiabilité et décision
- Observations ghost : 9424 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
