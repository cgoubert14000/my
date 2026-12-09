# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-09T19:00:09+00:00 ; durée 6.1 min ; blocs 68260315 → 68262136 (480 vus)

## Connexion
- Requêtes RPC : 4295 ; erreurs : 0 ; latence p50/p95 : 335.8/974.6 ms
- Rafraîchissements d'état : 480 ; âge des données au dernier bloc : 7.85 s ; changements de frais LP observés (pools à frais dynamiques) : 358
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 634 ; cycles déclenchés par événement : 267 ; avance médiane sur le rafraîchissement multicall : 311 ms
- Gaz : base fee 0.005151 gwei ; prix ETH (pool le plus profond) : 1,509.49 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 229 jetons, 10920 routes
- Par DEX : uniswap_v3 113, aerodrome 155, aerodrome_slipstream 78, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3523 (énumérés 234, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 4 → gardés 383 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1508.297193, 'cbBTC': 50913.849502, 'AERO': 0.343392}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 75,386,131 | 1,504.184869 | 68262157 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,612,840 | 0.029670 | 68262157 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,470,772 | 62.612372 | 68262157 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,357,774 | 0.029671 | 68262157 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,542,910 | 0.000020 | 68262157 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,329,347 | 1,500.221271 | 68262157 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,079,383 | 0.029664 | 68262157 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,673,636 | 0.999794 | 68262157 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,656,940 | 1,500.519245 | 68262157 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,422,031 | 2.914266 | 68262157 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,285,221 | 40,819.425295 | 68262157 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 704 | 1,903,056 | 1,500.573951 | 68262157 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,618,630 | 0.000020 | 68262157 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/cbBTC | 2510 | 1,408,100 | 0.029682 | 68262157 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,406,974 | 1,165,626.529194 | 68262157 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,997 | 0.855362 | 68262157 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,150,749 | 62.988339 | 68262157 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,115,434 | 14.259052 | 68262157 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,114,204 | 0.000000 | 68262157 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,091,066 | 0.000020 | 68262157 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/VVV | 3000 | 1,084,255 | 0.041521 | 68262157 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,060,521 | 1,504.983866 | 68262157 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,042,244 | 89.454112 | 68262157 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 907,649 | 0.005308 | 68262157 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 902,260 | 458.340952 | 68262157 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 846,950 | 15,410.730875 | 68262157 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 830,270 | 4,390.475513 | 68262157 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 792,730 | 0.000000 | 68262157 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 782,900 | 32,227,110.814265 | 68262157 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 742,100 | 0.000020 | 68262157 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 691,241 | 556,089.986599 | 68262157 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 690,899 | 21,692,913.211779 | 68262157 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 675,654 | 0.012753 | 68262157 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 658,078 | 0.001611 | 68262157 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 649,137 | 82.717917 | 68262157 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 638,653 | 0.036888 | 68262157 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 634,936 | 0.105034 | 68262157 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4780 | 586,428 | 33.344633 | 68262157 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 510,022 | 0.801173 | 68262157 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | WETH/MORPHO | 3000 | 508,942 | 1,198.218328 | 68262157 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | CRV/cbBTC | 3000 | 508,328 | 0.000003 | 68262157 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 499,394 | 4,398,209.643800 | 68262157 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 468,662 | 0.270449 | 68262157 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 466,520 | 1,505.829586 | 68262157 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 451,183 | 0.025177 | 68262157 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 448,295 | 1,500.051489 | 68262157 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 438,681 | 4,359.930948 | 68262157 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | USDC/USDT | 11 | 435,077 | 1.001439 | 68262157 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | WETH/BRETT | 4097 | 429,587 | 559,403.596817 | 68262157 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 365,527 | 382.225359 | 68262157 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 356,316 | 1.988013 | 68262157 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 354,308 | 0.000007 | 68262157 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 312,899 | 0.040711 | 68262157 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 307,993 | 5,875.519656 | 68262157 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/MAI (stable) | 3000 | 305,303 | 1.372341 | 68262157 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 295,389 | 1.001359 | 68262157 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/DEGEN | 3000 | 293,979 | 2,923,391.370422 | 68262157 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2706 | 289,970 | 62.640302 | 68262157 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 287,794 | 0.029678 | 68262157 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/TALNT | 3000 | 256,079 | 31.438743 | 68262157 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 746 ; routes examinées : 8146320 ; candidats optimisés : 3307 ; net attendu > 0 : 84 ; dernier cycle 641.4 ms
- Rejets (moteur) : {'spread_below_threshold': 7898243, 'liquidity_below_min': 136856, 'negative_expected_net': 3223, 'borrow_bound_too_small': 748, 'cycle_budget_exhausted': 28}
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
