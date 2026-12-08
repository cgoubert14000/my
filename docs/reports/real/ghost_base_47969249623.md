# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-08T07:12:17+00:00 ; durée 281.76 min ; blocs 67533254 → 67617762 (23562 vus)

## Connexion
- Requêtes RPC : 209188 ; erreurs : 55 ; latence p50/p95 : 76.7/1,322.0 ms
- Rafraîchissements d'état : 23562 ; âge des données au dernier bloc : 3.8 s ; changements de frais LP observés (pools à frais dynamiques) : 9484
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 33310 ; cycles déclenchés par événement : 9073 ; avance médiane sur le rafraîchissement multicall : 156 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,447.49 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 229 jetons, 11528 routes
- Par DEX : uniswap_v3 112, aerodrome 154, aerodrome_slipstream 81, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3533 (énumérés 234, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1436.546465, 'cbBTC': 47274.549896, 'AERO': 0.315238}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,545,365 | 1,447.489237 | 67617779 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,335,426 | 0.030427 | 67617779 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,729,445 | 0.030503 | 67617779 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,253,145 | 61.651482 | 67617779 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,362,478 | 0.000021 | 67617779 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,117,247 | 1,443.905385 | 67617779 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,958,253 | 0.030415 | 67617779 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,501,145 | 1,444.005891 | 67617779 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,437,410 | 1.000077 | 67617779 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,351,810 | 3.156019 | 67617779 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,183,101 | 41,128.640688 | 67617779 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 309 | 1,843,765 | 1,443.669556 | 67617779 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,527,607 | 0.000021 | 67617779 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,863 | 0.853214 | 67617779 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,352,869 | 1,159,280.061802 | 67617779 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,340,886 | 0.030486 | 67617779 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,127,349 | 13.858427 | 67617779 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,097,978 | 61.283240 | 67617779 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,094,201 | 0.000000 | 67617779 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 1,067,508 | 0.042549 | 67617779 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,038,206 | 1,447.697838 | 67617779 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,033,855 | 90.911823 | 67617779 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,033,171 | 0.000021 | 67617779 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 907,296 | 0.005597 | 67617779 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 876,975 | 428.447068 | 67617779 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 822,955 | 14,091.087763 | 67617779 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 773,531 | 4,580.520891 | 67617779 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 750,141 | 32,406,809.084976 | 67617779 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 718,805 | 0.014291 | 67617779 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 706,657 | 0.000021 | 67617779 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 691,110 | 494,539.866917 | 67617779 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 680,892 | 0.000000 | 67617779 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 651,588 | 22,308,287.854287 | 67617779 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 650,120 | 82.467728 | 67617779 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 626,933 | 0.102721 | 67617779 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 622,407 | 0.001648 | 67617779 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 613,710 | 0.034584 | 67617779 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4525 | 571,364 | 34.083053 | 67617779 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 512,977 | 1,088.278424 | 67617779 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 489,074 | 0.801168 | 67617779 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 476,346 | 0.279298 | 67617779 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 471,340 | 4,536,470.217849 | 67617779 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 460,106 | 1,447.920603 | 67617779 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 438,487 | 0.024182 | 67617779 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 437,816 | 493,278.067669 | 67617779 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 428,514 | 1,443.936862 | 67617779 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 415,620 | 4,597.185832 | 67617779 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 362,339 | 369.371734 | 67617779 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 353,226 | 1.881213 | 67617779 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,714 | 1.349099 | 67617779 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 327,648 | 0.000007 | 67617779 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 310,086 | 0.039982 | 67617779 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 303,129 | 1.002001 | 67617779 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 300,076 | 5,691.577091 | 67617779 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 287,098 | 2,818,965.338384 | 67617779 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2721 | 281,278 | 61.614379 | 67617779 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,612 | 31.308432 | 67617779 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,383 | 0.002834 | 67617779 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67617779 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 235,233 | 0.030429 | 67617779 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 32633 ; routes examinées : 376193224 ; candidats optimisés : 620954 ; net attendu > 0 : 41 ; dernier cycle 2386.4 ms
- Rejets (moteur) : {'spread_below_threshold': 366662539, 'liquidity_below_min': 5516874, 'negative_expected_net': 620913, 'unquotable': 506771, 'cycle_budget_exhausted': 48637, 'borrow_bound_too_small': 41681}
- Enregistrements de la session : 236438 ; net attendu > 0 : 41 ; simulés (eth_call de la vraie tx) : 5 (ok 5, échec 0) ; étiquettes ghost N+1 : 3/5 positives
- Décisions : {'REJECTED': 236438} ; motifs de rejet : {'below_safety_margin': 35, 'negative_expected_net': 236397, 'p_lower_below_threshold': 41}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67589998 | USDC→[pancakeswap_v3]→ELSA→[uniswap_v3]→USDC | 36.305174 USDC | 0.019246 USDC | 0.000000 USDC | 0.003259 USDC | 0.015987 USDC (0.0147 €) | 0.021055 USDC | 4.40 | 0.081 (n=531) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 67569422 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC | 0.001367 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0056 €) | — | 0.95 | 0.366 (n=172) | REJECTED | below_safety_margin(13<27), p_lower_below_threshold(0.37<0.75) |
| 67569422 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC | 0.001367 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0056 €) | — | 0.95 | 0.366 (n=172) | REJECTED | below_safety_margin(13<27), p_lower_below_threshold(0.37<0.75) |
| 67610785 | USDC→[uniswap_v3]→ELSA→[pancakeswap_v3]→USDC | 25.110994 USDC | 0.009108 USDC | 0.000000 USDC | 0.003273 USDC | 0.005835 USDC (0.0054 €) | 0.005835 USDC | 2.32 | 0.121 (n=401) | REJECTED | p_lower_below_threshold(0.12<0.75) |
| 67569422 | USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 64.508019 USDC | 0.009878 USDC | 0.000000 USDC | 0.004138 USDC | 0.005740 USDC (0.0053 €) | — | 0.89 | 0.366 (n=172) | REJECTED | below_safety_margin(5740<12901), p_lower_below_threshold(0.37<0.75) |
| 67569422 | USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 64.508019 USDC | 0.009878 USDC | 0.000000 USDC | 0.004138 USDC | 0.005740 USDC (0.0053 €) | — | 0.89 | 0.366 (n=172) | REJECTED | below_safety_margin(5740<12901), p_lower_below_threshold(0.37<0.75) |
| 67543706 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.031183 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0048 €) | — | 1.16 | 0.253 (n=104) | REJECTED | below_safety_margin(3611871690260<6236602868880), p_lower_below_threshold(0.25<0.75) |
| 67543706 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC | 0.000787 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0047 €) | — | 1.40 | 0.366 (n=172) | REJECTED | below_safety_margin(11<15), p_lower_below_threshold(0.37<0.75) |
| 67543706 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC | 0.000790 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0047 €) | — | 1.39 | 0.253 (n=104) | REJECTED | below_safety_margin(11<15), p_lower_below_threshold(0.25<0.75) |
| 67543706 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 39.781971 USDC | 0.009521 USDC | 0.000000 USDC | 0.004400 USDC | 0.005121 USDC (0.0047 €) | — | 1.29 | 0.253 (n=104) | REJECTED | below_safety_margin(5121<7956), p_lower_below_threshold(0.25<0.75) |
| 67543706 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.026621 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0046 €) | — | 1.32 | 0.366 (n=172) | REJECTED | below_safety_margin(3519818686798<5324104892897), p_lower_below_threshold(0.37<0.75) |
| 67543706 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→USDC | 41.100232 USDC | 0.009103 USDC | 0.000000 USDC | 0.004400 USDC | 0.004703 USDC (0.0043 €) | — | 1.14 | 0.366 (n=172) | REJECTED | below_safety_margin(4703<8220), p_lower_below_threshold(0.37<0.75) |
| 67543706 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 37.067141 USDC | 0.006555 USDC | 0.000000 USDC | 0.004400 USDC | 0.002155 USDC (0.0020 €) | — | 0.58 | 0.253 (n=104) | REJECTED | below_safety_margin(2155<7413), p_lower_below_threshold(0.25<0.75) |
| 67543706 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.025771 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0019 €) | — | 0.57 | 0.253 (n=104) | REJECTED | below_safety_margin(1471936224308<5154130147664), p_lower_below_threshold(0.25<0.75) |
| 67610782 | USDC→[uniswap_v3]→ELSA→[pancakeswap_v3]→USDC | 19.434773 USDC | 0.005378 USDC | 0.000000 USDC | 0.003273 USDC | 0.002105 USDC (0.0019 €) | — | 1.08 | 0.121 (n=401) | REJECTED | below_safety_margin(2105<3886), p_lower_below_threshold(0.12<0.75) |
| 67610783 | USDC→[uniswap_v3]→ELSA→[pancakeswap_v3]→USDC | 19.434773 USDC | 0.005378 USDC | 0.000000 USDC | 0.003273 USDC | 0.002105 USDC (0.0019 €) | — | 1.08 | 0.121 (n=401) | REJECTED | below_safety_margin(2105<3886), p_lower_below_threshold(0.12<0.75) |
| 67543706 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC | 0.000631 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0017 €) | — | 0.63 | 0.253 (n=104) | REJECTED | below_safety_margin(4<12), p_lower_below_threshold(0.25<0.75) |
| 67543706 | WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.004930 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0017 €) | 0.000001 WETH | 2.58 | 0.291 (n=1760) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 67543706 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC | 7.085637 USDC | 0.006184 USDC | 0.000000 USDC | 0.004380 USDC | 0.001804 USDC (0.0017 €) | 0.001804 USDC | 2.55 | 0.291 (n=1760) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 67543706 | WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.004852 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0015 €) | 0.000001 WETH | 2.32 | 0.376 (n=685) | REJECTED | p_lower_below_threshold(0.38<0.75) |
| 67543706 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC | 6.908139 USDC | 0.005974 USDC | 0.000000 USDC | 0.004380 USDC | 0.001594 USDC (0.0015 €) | — | 2.31 | 0.376 (n=685) | REJECTED | p_lower_below_threshold(0.38<0.75) |
| 67543706 | cbBTC→[aerodrome_slipstream]→AERO→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000495 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0013 €) | — | 0.61 | 0.291 (n=1760) | REJECTED | below_safety_margin(3<9), p_lower_below_threshold(0.29<0.75) |
| 67543706 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→AERO→[uniswap_v3]→USDC | 28.963349 USDC | 0.005386 USDC | 0.000000 USDC | 0.004600 USDC | 0.000786 USDC (0.0007 €) | — | 0.27 | 0.291 (n=1760) | REJECTED | below_safety_margin(786<5792), p_lower_below_threshold(0.29<0.75) |
| 67589544 | WETH→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→AERO→[pancakeswap_v3]→WETH | 0.013973 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0005 €) | — | 0.24 | 0.292 (n=1762) | REJECTED | below_safety_margin(341539764744<2794535625244), p_lower_below_threshold(0.29<0.75) |
| 67589544 | WETH→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→AERO→[pancakeswap_v3]→WETH | 0.013973 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0005 €) | — | 0.24 | 0.292 (n=1762) | REJECTED | below_safety_margin(341539764744<2794535625244), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9175 ; taux observé 0.249 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
