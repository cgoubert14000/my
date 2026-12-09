# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-09T18:57:06+00:00 ; durée 3.05 min ; blocs 68260315 → 68261234 (248 vus)

## Connexion
- Requêtes RPC : 2224 ; erreurs : 0 ; latence p50/p95 : 329.2/983.0 ms
- Rafraîchissements d'état : 249 ; âge des données au dernier bloc : 4.89 s ; changements de frais LP observés (pools à frais dynamiques) : 180
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 363 ; cycles déclenchés par événement : 140 ; avance médiane sur le rafraîchissement multicall : 314 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,512.88 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 229 jetons, 10920 routes
- Par DEX : uniswap_v3 113, aerodrome 155, aerodrome_slipstream 78, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3523 (énumérés 234, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 4 → gardés 383 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1508.297193, 'cbBTC': 50913.849502, 'AERO': 0.343392}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 75,497,056 | 1,512.880234 | 68261235 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,646,748 | 0.029741 | 68261235 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,485,048 | 62.617109 | 68261235 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,368,175 | 0.029667 | 68261235 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,544,654 | 0.000020 | 68261235 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,348,574 | 1,514.008303 | 68261235 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,084,558 | 0.029743 | 68261235 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,675,584 | 0.999794 | 68261235 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,662,184 | 1,513.903739 | 68261235 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,422,031 | 2.911148 | 68261235 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,290,818 | 40,802.733076 | 68261235 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 301 | 1,906,856 | 1,513.911750 | 68261235 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,618,032 | 0.000020 | 68261235 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/cbBTC | 2520 | 1,410,499 | 0.029682 | 68261235 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,410,131 | 1,165,626.529194 | 68261235 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,997 | 0.855362 | 68261235 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,153,295 | 62.988339 | 68261235 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,116,705 | 0.000000 | 68261235 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,115,465 | 14.232147 | 68261235 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 520 | 1,091,755 | 0.000020 | 68261235 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/VVV | 3000 | 1,085,646 | 0.041380 | 68261235 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,061,710 | 1,512.670488 | 68261235 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,042,244 | 89.454112 | 68261235 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 912,593 | 0.005345 | 68261235 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 904,836 | 456.556376 | 68261235 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 849,144 | 15,367.621358 | 68261235 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 830,722 | 4,390.280161 | 68261235 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 789,329 | 0.000000 | 68261235 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 784,657 | 32,227,110.814265 | 68261235 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 742,579 | 0.000020 | 68261235 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 692,793 | 556,089.986599 | 68261235 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 692,450 | 21,692,913.211779 | 68261235 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 676,178 | 0.012778 | 68261235 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 658,451 | 0.001613 | 68261235 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 649,137 | 82.717917 | 68261235 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 638,676 | 0.036891 | 68261235 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 636,569 | 0.105654 | 68261235 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 587,476 | 33.156674 | 68261235 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 511,167 | 0.801173 | 68261235 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | WETH/MORPHO | 3000 | 510,084 | 1,198.243081 | 68261235 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | CRV/cbBTC | 3000 | 508,699 | 0.000003 | 68261235 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 500,514 | 4,398,209.643800 | 68261235 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 468,662 | 0.270449 | 68261235 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 467,043 | 1,513.431186 | 68261235 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 452,343 | 0.025358 | 68261235 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 449,169 | 1,514.188489 | 68261235 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 439,175 | 4,359.930948 | 68261235 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | USDC/USDT | 8 | 435,077 | 1.001391 | 68261235 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | WETH/BRETT | 4160 | 430,551 | 559,403.596817 | 68261235 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 366,347 | 382.225359 | 68261235 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 357,116 | 1.988009 | 68261235 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 354,396 | 0.000007 | 68261235 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 312,899 | 0.040711 | 68261235 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 308,684 | 5,875.519656 | 68261235 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/MAI (stable) | 3000 | 305,303 | 1.372341 | 68261235 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 295,389 | 1.001359 | 68261235 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/DEGEN | 3000 | 294,639 | 2,923,391.370422 | 68261235 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2715 | 290,612 | 62.652880 | 68261235 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 288,314 | 0.029740 | 68261235 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/TALNT | 3000 | 256,079 | 31.438743 | 68261235 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 387 ; routes examinées : 4226040 ; candidats optimisés : 2451 ; net attendu > 0 : 84 ; dernier cycle 641.4 ms
- Rejets (moteur) : {'spread_below_threshold': 4101108, 'liquidity_below_min': 67979, 'negative_expected_net': 2367, 'borrow_bound_too_small': 389, 'cycle_budget_exhausted': 28}
- Enregistrements de la session : 596 ; net attendu > 0 : 84 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 596} ; motifs de rejet : {'below_safety_margin': 84, 'negative_expected_net': 512, 'p_lower_below_threshold': 84}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 68260660 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→USDC | 88.791151 USDC | 0.017961 USDC | 0.000000 USDC | 0.003414 USDC | 0.014547 USDC (0.0134 €) | — | 1.64 | 0.126 (n=406) | REJECTED | below_safety_margin(14547<17758), p_lower_below_threshold(0.13<0.75) |
| 68260660 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→USDC | 88.791151 USDC | 0.017961 USDC | 0.000000 USDC | 0.003414 USDC | 0.014547 USDC (0.0134 €) | — | 1.64 | 0.126 (n=406) | REJECTED | below_safety_margin(14547<17758), p_lower_below_threshold(0.13<0.75) |
| 68260660 | WETH→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH | 0.058636 WETH | 0.000012 WETH | 0.000000 WETH | 0.000002 WETH | 0.000010 WETH (0.0133 €) | — | 1.64 | 0.126 (n=406) | REJECTED | below_safety_margin(9605735795303<11727166856178), p_lower_below_threshold(0.13<0.75) |
| 68260660 | WETH→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH | 0.058636 WETH | 0.000012 WETH | 0.000000 WETH | 0.000002 WETH | 0.000010 WETH (0.0133 €) | — | 1.64 | 0.126 (n=406) | REJECTED | below_safety_margin(9605735795303<11727166856178), p_lower_below_threshold(0.13<0.75) |
| 68260660 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 61.714723 USDC | 0.015561 USDC | 0.000000 USDC | 0.004566 USDC | 0.010995 USDC (0.0101 €) | — | 1.78 | 0.293 (n=1767) | REJECTED | below_safety_margin(10995<12342), p_lower_below_threshold(0.29<0.75) |
| 68260660 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 61.714723 USDC | 0.015561 USDC | 0.000000 USDC | 0.004566 USDC | 0.010995 USDC (0.0101 €) | — | 1.78 | 0.293 (n=1767) | REJECTED | below_safety_margin(10995<12342), p_lower_below_threshold(0.29<0.75) |
| 68260660 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.040636 WETH | 0.000010 WETH | 0.000000 WETH | 0.000003 WETH | 0.000007 WETH (0.0101 €) | — | 1.79 | 0.293 (n=1767) | REJECTED | below_safety_margin(7256154707330<8127233831310), p_lower_below_threshold(0.29<0.75) |
| 68260660 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.040636 WETH | 0.000010 WETH | 0.000000 WETH | 0.000003 WETH | 0.000007 WETH (0.0101 €) | — | 1.79 | 0.293 (n=1767) | REJECTED | below_safety_margin(7256154707330<8127233831310), p_lower_below_threshold(0.29<0.75) |
| 68260660 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.039653 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0048 €) | — | 0.87 | 0.148 (n=63) | REJECTED | below_safety_margin(3431678338791<7930584297743), p_lower_below_threshold(0.15<0.75) |
| 68260660 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.039653 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0048 €) | — | 0.87 | 0.148 (n=63) | REJECTED | below_safety_margin(3431678338791<7930584297743), p_lower_below_threshold(0.15<0.75) |
| 68260660 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 59.945627 USDC | 0.009727 USDC | 0.000000 USDC | 0.004566 USDC | 0.005161 USDC (0.0047 €) | — | 0.86 | 0.148 (n=63) | REJECTED | below_safety_margin(5161<11989), p_lower_below_threshold(0.15<0.75) |
| 68260660 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 59.945627 USDC | 0.009727 USDC | 0.000000 USDC | 0.004566 USDC | 0.005161 USDC (0.0047 €) | — | 0.86 | 0.148 (n=63) | REJECTED | below_safety_margin(5161<11989), p_lower_below_threshold(0.15<0.75) |
| 68260660 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000950 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0047 €) | — | 1.05 | 0.148 (n=63) | REJECTED | below_safety_margin(10<19), p_lower_below_threshold(0.15<0.75) |
| 68260660 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.001068 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0047 €) | — | 0.94 | 0.148 (n=63) | REJECTED | below_safety_margin(10<21), p_lower_below_threshold(0.15<0.75) |
| 68260660 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000950 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0047 €) | — | 1.05 | 0.148 (n=63) | REJECTED | below_safety_margin(10<19), p_lower_below_threshold(0.15<0.75) |
| 68260660 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.001068 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0047 €) | — | 0.94 | 0.148 (n=63) | REJECTED | below_safety_margin(10<21), p_lower_below_threshold(0.15<0.75) |
| 68260660 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 65.832849 USDC | 0.009366 USDC | 0.000000 USDC | 0.004566 USDC | 0.004800 USDC (0.0044 €) | — | 0.73 | 0.148 (n=63) | REJECTED | below_safety_margin(4800<13166), p_lower_below_threshold(0.15<0.75) |
| 68260660 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 65.832849 USDC | 0.009366 USDC | 0.000000 USDC | 0.004566 USDC | 0.004800 USDC (0.0044 €) | — | 0.73 | 0.148 (n=63) | REJECTED | below_safety_margin(4800<13166), p_lower_below_threshold(0.15<0.75) |
| 68260660 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.043478 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0044 €) | — | 0.73 | 0.148 (n=63) | REJECTED | below_safety_margin(3153824505735<8695509108863), p_lower_below_threshold(0.15<0.75) |
| 68260660 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.043478 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0044 €) | — | 0.73 | 0.148 (n=63) | REJECTED | below_safety_margin(3153824505735<8695509108863), p_lower_below_threshold(0.15<0.75) |
| 68260660 | USDC→[sushiswap_v3]→WETH→[uniswap_v3]→USDC | 43.329885 USDC | 0.007359 USDC | 0.000000 USDC | 0.003414 USDC | 0.003945 USDC (0.0036 €) | — | 0.91 | 0.108 (n=133) | REJECTED | below_safety_margin(3945<8665), p_lower_below_threshold(0.11<0.75) |
| 68260660 | USDC→[sushiswap_v3]→WETH→[uniswap_v3]→USDC | 43.329885 USDC | 0.007359 USDC | 0.000000 USDC | 0.003414 USDC | 0.003945 USDC (0.0036 €) | — | 0.91 | 0.108 (n=133) | REJECTED | below_safety_margin(3945<8665), p_lower_below_threshold(0.11<0.75) |
| 68260660 | WETH→[uniswap_v3]→USDC→[sushiswap_v3]→WETH | 0.028970 WETH | 0.000005 WETH | 0.000000 WETH | 0.000002 WETH | 0.000003 WETH (0.0036 €) | — | 0.90 | 0.108 (n=133) | REJECTED | below_safety_margin(2600586445988<5793960034131), p_lower_below_threshold(0.11<0.75) |
| 68260660 | WETH→[uniswap_v3]→USDC→[sushiswap_v3]→WETH | 0.028970 WETH | 0.000005 WETH | 0.000000 WETH | 0.000002 WETH | 0.000003 WETH (0.0036 €) | — | 0.90 | 0.108 (n=133) | REJECTED | below_safety_margin(2600586445988<5793960034131), p_lower_below_threshold(0.11<0.75) |
| 68260660 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 38.208644 USDC | 0.008438 USDC | 0.000000 USDC | 0.004566 USDC | 0.003872 USDC (0.0036 €) | — | 1.01 | 0.377 (n=687) | REJECTED | below_safety_margin(3872<7641), p_lower_below_threshold(0.38<0.75) |

## Fiabilité et décision
- Observations ghost : 9219 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
