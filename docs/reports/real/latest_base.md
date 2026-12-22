# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-22T23:25:39+00:00 ; durée 70.22 min ; blocs 73936732 → 73957780 (6624 vus)

## Connexion
- Requêtes RPC : 56578 ; erreurs : 0 ; latence p50/p95 : 110.8/1,223.1 ms
- Rafraîchissements d'état : 6624 ; âge des données au dernier bloc : 8.3 s ; changements de frais LP observés (pools à frais dynamiques) : 4774
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 21178 ; cycles déclenchés par événement : 3752 ; avance médiane sur le rafraîchissement multicall : 140 ms
- Gaz : base fee 0.005001 gwei ; prix ETH (pool le plus profond) : 1,559.31 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 381 pools, 224 jetons, 11626 routes
- Par DEX : uniswap_v3 117, aerodrome 148, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 126 (rejetés 2) → 531 jetons ; pools candidats 3480 (énumérés 227, par paires 0), mesurés 384, sous le plancher de 10000.0 $ : 3 → gardés 381 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1563.897631, 'cbBTC': 48565.983976, 'AERO': 0.397489}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,642,483 | 1,559.306058 | 73957794 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 23,652,832 | 0.032198 | 73957794 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,282,571 | 51.785581 | 73957794 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,660,804 | 0.032134 | 73957794 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,804,404 | 1,555.572738 | 73957794 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,746,012 | 0.000021 | 73957794 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,698,709 | 1,555.507396 | 73957794 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,685,136 | 0.032186 | 73957794 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,542,782 | 1.000005 | 73957794 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,437,952 | 2.526221 | 73957794 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,261,771 | 44,464.004418 | 73957794 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 239 | 1,854,698 | 1,555.370120 | 73957794 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,733,496 | 0.000021 | 73957794 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,356,228 | 0.866697 | 73957794 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,335,857 | 51.720746 | 73957794 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2515 | 1,325,311 | 0.032149 | 73957794 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,283,206 | 1,495,330.907712 | 73957794 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,259,918 | 0.033490 | 73957794 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,079,014 | 1,559.373706 | 73957794 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,062,930 | 86.006261 | 73957794 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,024,867 | 0.000000 | 73957794 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,015,245 | 18.269097 | 73957794 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 520 | 986,819 | 0.000021 | 73957794 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 983,220 | 0.005572 | 73957794 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 927,496 | 462.200277 | 73957794 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 851,171 | 3,936.744569 | 73957794 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 844,239 | 0.000000 | 73957794 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 835,216 | 14,380.834469 | 73957794 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 816,374 | 31,379,285.475646 | 73957794 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 768,843 | 24.156847 | 73957794 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 700,909 | 0.000021 | 73957794 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 700,537 | 589,107.146583 | 73957794 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 676,008 | 0.012737 | 73957794 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 658,564 | 23,966,678.550484 | 73957794 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 655,973 | 0.038543 | 73957794 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/MORPHO | 3000 | 648,361 | 1,002.903410 | 73957794 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 636,282 | 0.001661 | 73957794 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 623,611 | 89.628375 | 73957794 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 590,081 | 0.091149 | 73957794 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 578,519 | 0.000003 | 73957794 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 557,000 | 0.380186 | 73957794 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 527,935 | 0.797874 | 73957794 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | USDC/USDT | 100 | 522,974 | 1.000779 | 73957794 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 518,454 | 4,366,835.076026 | 73957794 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 466,376 | 3,907.771349 | 73957794 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 464,858 | 0.026243 | 73957794 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4076 | 432,118 | 593,206.358159 | 73957794 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 426,964 | 1,555.798429 | 73957794 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 406,669 | 349.550320 | 73957794 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 8 | 384,508 | 1.000790 | 73957794 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 375,873 | 1,560.157996 | 73957794 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/cbZEC | 10000 | 373,648 | 1.943700 | 73957794 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 363,487 | 0.000008 | 73957794 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 320,995 | 0.042845 | 73957794 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 293,672 | 1.387024 | 73957794 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 292,734 | 3,183,052.747726 | 73957794 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | WETH/SPX | 10000 | 290,863 | 5,939.661936 | 73957794 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 283,258 | 0.032198 | 73957794 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | WETH/AERO | 10000 | 275,007 | 3,913.682684 | 73957794 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |
| uniswap_v3 | EURC/USDC | 500 | 274,002 | 1.069948 | 73957794 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |

## Recherche d'opportunités
- Cycles : 10375 ; routes examinées : 120619750 ; candidats optimisés : 59171 ; net attendu > 0 : 28 ; dernier cycle 315.3 ms
- Rejets (moteur) : {'spread_below_threshold': 117257938, 'liquidity_below_min': 1792715, 'negative_expected_net': 59143, 'borrow_bound_too_small': 12649, 'cycle_budget_exhausted': 7321, 'unquotable': 2684}
- Enregistrements de la session : 15937 ; net attendu > 0 : 28 ; simulés (eth_call de la vraie tx) : 3 (ok 3, échec 0) ; étiquettes ghost N+1 : 3/3 positives
- Décisions : {'REJECTED': 15937} ; motifs de rejet : {'below_safety_margin': 4, 'negative_expected_net': 15909, 'p_lower_below_threshold': 24, 'reliability_not_demonstrated': 4, 'sim_below_estimate': 1}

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
