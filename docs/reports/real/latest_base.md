# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-08T11:14:21+00:00 ; durée 179.91 min ; blocs 67636437 → 67690425 (5874 vus)

## Connexion
- Requêtes RPC : 120059 ; erreurs : 132 ; latence p50/p95 : 195.2/913.7 ms
- Rafraîchissements d'état : 5875 ; âge des données au dernier bloc : 2.99 s ; changements de frais LP observés (pools à frais dynamiques) : 6202
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 12066 ; cycles déclenchés par événement : 3001 ; avance médiane sur le rafraîchissement multicall : 140 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,454.13 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 228 jetons, 11724 routes
- Par DEX : uniswap_v3 112, aerodrome 153, aerodrome_slipstream 81, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 132 (rejetés 2) → 537 jetons ; pools candidats 3517 (énumérés 233, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1439.170083, 'cbBTC': 47566.694799, 'AERO': 0.314484}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,992,018 | 1,454.127905 | 67690414 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,432,099 | 0.030482 | 67690414 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,762,878 | 0.030419 | 67690414 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,234,024 | 62.600540 | 67690414 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,379,963 | 0.000021 | 67690414 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,137,212 | 1,456.468098 | 67690419 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,968,863 | 0.030476 | 67690423 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,509,119 | 0.999931 | 67690414 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,497,573 | 1,456.382790 | 67690422 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,333,488 | 3.201543 | 67690414 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,187,850 | 41,326.775892 | 67690414 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 154 | 1,841,516 | 1,456.386659 | 67690414 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,534,987 | 0.000021 | 67690414 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,363,638 | 1,151,533.333107 | 67690414 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,853 | 0.854543 | 67690414 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,344,783 | 0.030435 | 67690414 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,133,796 | 13.664300 | 67690414 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,097,007 | 62.767317 | 67690414 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,095,757 | 0.000000 | 67690414 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 1,058,700 | 0.042976 | 67690414 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,040,585 | 1,453.764105 | 67690414 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 496 | 1,034,556 | 0.000021 | 67690414 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome | USDC/SEND | 3000 | 1,033,733 | 90.933215 | 67690414 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 922,036 | 0.005638 | 67690414 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 882,362 | 425.099062 | 67690421 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 828,426 | 13,972.448789 | 67690414 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 765,353 | 4,643.457494 | 67690414 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 757,562 | 31,944,761.395486 | 67690414 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 708,510 | 0.000021 | 67690427 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 706,245 | 0.013829 | 67690425 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 694,652 | 493,820.935567 | 67690414 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 687,635 | 0.000000 | 67690414 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 656,141 | 22,218,054.178038 | 67690414 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 641,321 | 84.746346 | 67690414 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 634,145 | 0.104992 | 67690414 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 625,127 | 0.001653 | 67690414 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 619,458 | 0.035099 | 67690414 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 549,559 | 35.798852 | 67690414 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 523,491 | 1,077.925243 | 67690414 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 491,317 | 0.801168 | 67690414 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 477,250 | 0.280629 | 67690414 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 470,892 | 4,587,122.686948 | 67690414 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 461,159 | 1,453.635674 | 67690414 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 444,411 | 0.024650 | 67690414 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4133 | 440,137 | 497,253.051544 | 67690414 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 430,736 | 1,456.446822 | 67690414 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 413,418 | 4,620.354572 | 67690414 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 363,396 | 367.358310 | 67690414 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 353,707 | 1.894739 | 67690414 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,686 | 1.349301 | 67690414 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 324,579 | 0.000007 | 67690414 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 321,435 | 1.002050 | 67690414 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 319,427 | 0.042427 | 67690414 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 303,241 | 5,624.659553 | 67690414 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 290,791 | 2,775,051.101268 | 67690414 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2715 | 281,247 | 62.634196 | 67690414 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,605 | 31.310120 | 67690414 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,583 | 0.002839 | 67690414 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67690414 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/ADS | 3000 | 236,333 | 5,211.746981 | 67690414 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |

## Recherche d'opportunités
- Cycles : 8875 ; routes examinées : 104050500 ; candidats optimisés : 128105 ; net attendu > 0 : 90 ; dernier cycle 1315.6 ms
- Rejets (moteur) : {'spread_below_threshold': 101405368, 'liquidity_below_min': 1538575, 'negative_expected_net': 128015, 'unquotable': 14892, 'borrow_bound_too_small': 9726, 'cycle_budget_exhausted': 9427}
- Enregistrements de la session : 64136 ; net attendu > 0 : 90 ; simulés (eth_call de la vraie tx) : 3 (ok 3, échec 0) ; étiquettes ghost N+1 : 3/3 positives
- Décisions : {'REJECTED': 64136} ; motifs de rejet : {'below_safety_margin': 86, 'negative_expected_net': 64046, 'p_lower_below_threshold': 88, 'reliability_not_demonstrated': 2, 'sim_below_estimate': 2}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.210146 WETH | 0.000029 WETH | 0.000000 WETH | 0.000003 WETH | 0.000026 WETH (0.0343 €) | — | 1.23 | 0.292 (n=1762) | REJECTED | below_safety_margin(25868212394196<42029266671782), p_lower_below_threshold(0.29<0.75) |
| 67681286 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 298.346936 USDC | 0.041664 USDC | 0.000000 USDC | 0.004383 USDC | 0.037281 USDC (0.0343 €) | — | 1.25 | 0.292 (n=1762) | REJECTED | below_safety_margin(37281<59669), p_lower_below_threshold(0.29<0.75) |
| 67681286 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.005857 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0340 €) | — | 1.33 | 0.292 (n=1762) | REJECTED | below_safety_margin(78<117), p_lower_below_threshold(0.29<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.181475 WETH | 0.000025 WETH | 0.000000 WETH | 0.000003 WETH | 0.000022 WETH (0.0295 €) | — | 1.22 | 0.377 (n=686) | REJECTED | below_safety_margin(22208972638027<36294915198048), p_lower_below_threshold(0.38<0.75) |
| 67681286 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 258.518241 USDC | 0.036398 USDC | 0.000000 USDC | 0.004383 USDC | 0.032015 USDC (0.0295 €) | — | 1.24 | 0.377 (n=686) | REJECTED | below_safety_margin(32015<51703), p_lower_below_threshold(0.38<0.75) |
| 67681286 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.005632 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0292 €) | — | 1.19 | 0.377 (n=686) | REJECTED | below_safety_margin(67<112), p_lower_below_threshold(0.38<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→WETH | 0.201701 WETH | 0.000024 WETH | 0.000000 WETH | 0.000003 WETH | 0.000021 WETH (0.0282 €) | — | 1.05 | 0.377 (n=686) | REJECTED | below_safety_margin(21234105817761<40340269310043), p_lower_below_threshold(0.38<0.75) |
| 67681286 | USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 290.657193 USDC | 0.034889 USDC | 0.000000 USDC | 0.004383 USDC | 0.030506 USDC (0.0281 €) | — | 1.05 | 0.377 (n=686) | REJECTED | below_safety_margin(30506<58131), p_lower_below_threshold(0.38<0.75) |
| 67681286 | cbBTC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.005395 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0279 €) | — | 1.19 | 0.377 (n=686) | REJECTED | below_safety_margin(64<107), p_lower_below_threshold(0.38<0.75) |
| 67681286 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 89.858672 USDC | 0.013481 USDC | 0.000000 USDC | 0.004383 USDC | 0.009098 USDC (0.0084 €) | — | 1.01 | 0.292 (n=1762) | REJECTED | below_safety_margin(9098<17971), p_lower_below_threshold(0.29<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.062159 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0083 €) | — | 1.01 | 0.292 (n=1762) | REJECTED | below_safety_margin(6288132767730<12431879575612), p_lower_below_threshold(0.29<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.065419 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0083 €) | — | 0.96 | 0.292 (n=1762) | REJECTED | below_safety_margin(6278146684835<13083731704094), p_lower_below_threshold(0.29<0.75) |
| 67681286 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.001789 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0083 €) | — | 1.06 | 0.292 (n=1762) | REJECTED | below_safety_margin(19<35), p_lower_below_threshold(0.29<0.75) |
| 67681286 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→cbBTC | 0.001857 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0083 €) | — | 1.02 | 0.292 (n=1762) | REJECTED | below_safety_margin(19<37), p_lower_below_threshold(0.29<0.75) |
| 67681286 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 80.367942 USDC | 0.013118 USDC | 0.000000 USDC | 0.004383 USDC | 0.008735 USDC (0.0080 €) | — | 1.09 | 0.292 (n=1762) | REJECTED | below_safety_margin(8735<16073), p_lower_below_threshold(0.29<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→WETH | 0.064647 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0078 €) | — | 0.91 | 0.377 (n=686) | REJECTED | below_safety_margin(5885532951279<12929360705157), p_lower_below_threshold(0.38<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.065419 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0077 €) | — | 0.88 | 0.292 (n=1762) | REJECTED | below_safety_margin(5770784768895<13083731704094), p_lower_below_threshold(0.29<0.75) |
| 67681286 | USDC→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 104.453235 USDC | 0.012658 USDC | 0.000000 USDC | 0.004383 USDC | 0.008275 USDC (0.0076 €) | — | 0.79 | 0.377 (n=686) | REJECTED | below_safety_margin(8275<20890), p_lower_below_threshold(0.38<0.75) |
| 67681286 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 82.155978 USDC | 0.012617 USDC | 0.000000 USDC | 0.004383 USDC | 0.008234 USDC (0.0076 €) | — | 1.00 | 0.292 (n=1762) | REJECTED | below_safety_margin(8234<16431), p_lower_below_threshold(0.29<0.75) |
| 67681286 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.001661 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0074 €) | — | 1.02 | 0.292 (n=1762) | REJECTED | below_safety_margin(17<33), p_lower_below_threshold(0.29<0.75) |
| 67681286 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→cbBTC | 0.001627 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0074 €) | — | 1.04 | 0.377 (n=686) | REJECTED | below_safety_margin(17<32), p_lower_below_threshold(0.38<0.75) |
| 67686262 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 46.008266 USDC | 0.011642 USDC | 0.000000 USDC | 0.004362 USDC | 0.007280 USDC (0.0067 €) | — | 1.58 | 0.377 (n=686) | REJECTED | below_safety_margin(7280<9201), p_lower_below_threshold(0.38<0.75) |
| 67686262 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.032063 WETH | 0.000008 WETH | 0.000000 WETH | 0.000003 WETH | 0.000005 WETH (0.0067 €) | — | 1.56 | 0.377 (n=686) | REJECTED | below_safety_margin(5005584231488<6412664180182), p_lower_below_threshold(0.38<0.75) |
| 67669860 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.152182 WETH | 0.000007 WETH | 0.000000 WETH | 0.000002 WETH | 0.000005 WETH (0.0066 €) | — | 0.33 | 0.121 (n=402) | REJECTED | below_safety_margin(5002210556033<30436331492190), p_lower_below_threshold(0.12<0.75) |
| 67669860 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 216.325572 USDC | 0.010436 USDC | 0.000000 USDC | 0.003252 USDC | 0.007184 USDC (0.0066 €) | — | 0.33 | 0.121 (n=402) | REJECTED | below_safety_margin(7184<43265), p_lower_below_threshold(0.12<0.75) |

## Fiabilité et décision
- Observations ghost : 9178 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
