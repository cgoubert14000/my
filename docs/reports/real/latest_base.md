# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-08T07:55:31+00:00 ; durée 325.01 min ; blocs 67533254 → 67630719 (27323 vus)

## Connexion
- Requêtes RPC : 241371 ; erreurs : 95 ; latence p50/p95 : 187.1/1,387.1 ms
- Rafraîchissements d'état : 27323 ; âge des données au dernier bloc : 10.34 s ; changements de frais LP observés (pools à frais dynamiques) : 11148
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 38798 ; cycles déclenchés par événement : 10780 ; avance médiane sur le rafraîchissement multicall : 133 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,438.51 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 229 jetons, 11528 routes
- Par DEX : uniswap_v3 112, aerodrome 154, aerodrome_slipstream 81, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3533 (énumérés 234, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1436.546465, 'cbBTC': 47274.549896, 'AERO': 0.315238}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,191,644 | 1,438.509731 | 67630754 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,271,511 | 0.030274 | 67630754 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,703,265 | 0.030316 | 67630754 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,230,271 | 61.336861 | 67630754 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,359,187 | 0.000021 | 67630754 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,101,716 | 1,441.901967 | 67630754 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,933,954 | 0.030288 | 67630754 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,487,084 | 1,442.178175 | 67630754 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,434,668 | 1.000077 | 67630754 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,342,995 | 3.179812 | 67630754 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,169,558 | 41,128.640688 | 67630754 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 169 | 1,821,389 | 1,442.389574 | 67630754 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,529,127 | 0.000021 | 67630754 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,360,793 | 0.853354 | 67630754 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,344,844 | 1,158,647.254118 | 67630754 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,335,734 | 0.030303 | 67630754 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,131,006 | 13.747583 | 67630754 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,093,079 | 61.283240 | 67630754 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,087,413 | 0.000000 | 67630754 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 1,064,952 | 0.042536 | 67630754 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,034,988 | 1,438.295661 | 67630754 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,033,855 | 90.911823 | 67630754 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 460 | 1,031,013 | 0.000021 | 67630754 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 902,945 | 0.005607 | 67630754 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 871,566 | 428.379717 | 67630754 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 820,436 | 14,139.281341 | 67630754 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 767,925 | 4,577.691364 | 67630754 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 746,963 | 32,226,151.621356 | 67630754 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 715,718 | 0.014320 | 67630754 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 705,950 | 0.000021 | 67630754 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 686,931 | 494,263.279057 | 67630754 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 680,355 | 0.000000 | 67630754 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 647,946 | 22,284,899.318781 | 67630754 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 641,522 | 84.693092 | 67630754 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 629,917 | 0.103689 | 67630754 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 621,212 | 0.001645 | 67630754 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 610,522 | 0.034301 | 67630754 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4515 | 570,479 | 34.151330 | 67630754 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 510,233 | 1,086.799734 | 67630754 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 486,040 | 0.801168 | 67630754 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 476,318 | 0.279265 | 67630754 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 468,432 | 4,536,163.623090 | 67630754 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 458,677 | 1,440.823288 | 67630754 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 436,049 | 0.023990 | 67630754 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 435,201 | 491,449.025846 | 67630754 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 426,314 | 1,441.901967 | 67630754 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 412,775 | 4,597.185832 | 67630754 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 360,086 | 369.371734 | 67630754 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 350,929 | 1.881213 | 67630754 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,714 | 1.349099 | 67630754 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 325,815 | 0.000007 | 67630754 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 320,448 | 1.002056 | 67630754 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 310,961 | 0.040208 | 67630754 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 298,215 | 5,691.577091 | 67630754 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 286,735 | 2,792,219.286618 | 67630754 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2703 | 280,077 | 61.315709 | 67630754 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,612 | 31.308432 | 67630754 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,583 | 0.002839 | 67630754 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67630754 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 234,418 | 0.030275 | 67630754 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 38102 ; routes examinées : 439239856 ; candidats optimisés : 682266 ; net attendu > 0 : 73 ; dernier cycle 2143.9 ms
- Rejets (moteur) : {'spread_below_threshold': 427898101, 'liquidity_below_min': 6544410, 'negative_expected_net': 682193, 'unquotable': 507893, 'cycle_budget_exhausted': 59579, 'borrow_bound_too_small': 47719}
- Enregistrements de la session : 243728 ; net attendu > 0 : 73 ; simulés (eth_call de la vraie tx) : 5 (ok 5, échec 0) ; étiquettes ghost N+1 : 3/5 positives
- Décisions : {'REJECTED': 243728} ; motifs de rejet : {'below_safety_margin': 67, 'negative_expected_net': 243655, 'p_lower_below_threshold': 73, 'stale_data': 8}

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
| 67617968 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 37.357021 USDC | 0.008410 USDC | 0.000000 USDC | 0.004369 USDC | 0.004041 USDC (0.0037 €) | — | 1.08 | 0.292 (n=1762) | REJECTED | below_safety_margin(4041<7471), p_lower_below_threshold(0.29<0.75) |
| 67617968 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 37.357021 USDC | 0.008410 USDC | 0.000000 USDC | 0.004369 USDC | 0.004041 USDC (0.0037 €) | — | 1.08 | 0.292 (n=1762) | REJECTED | below_safety_margin(4041<7471), p_lower_below_threshold(0.29<0.75) |
| 67617985 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 37.357021 USDC | 0.008410 USDC | 0.000000 USDC | 0.004383 USDC | 0.004027 USDC (0.0037 €) | — | 1.08 | 0.292 (n=1762) | REJECTED | below_safety_margin(4027<7471), stale_data(4159ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 67617968 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.024744 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0036 €) | — | 1.09 | 0.292 (n=1762) | REJECTED | below_safety_margin(2689931904015<4948884537632), p_lower_below_threshold(0.29<0.75) |
| 67617968 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.024744 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0036 €) | — | 1.09 | 0.292 (n=1762) | REJECTED | below_safety_margin(2689931904015<4948884537632), p_lower_below_threshold(0.29<0.75) |
| 67617985 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.024744 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0036 €) | — | 1.08 | 0.292 (n=1762) | REJECTED | below_safety_margin(2679969445180<4948884537632), stale_data(4166ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 67617985 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000871 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0035 €) | — | 0.92 | 0.292 (n=1762) | REJECTED | below_safety_margin(8<17), stale_data(4172ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 67617968 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000871 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0035 €) | — | 0.92 | 0.292 (n=1762) | REJECTED | below_safety_margin(8<17), p_lower_below_threshold(0.29<0.75) |
| 67617968 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000871 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0035 €) | — | 0.92 | 0.292 (n=1762) | REJECTED | below_safety_margin(8<17), p_lower_below_threshold(0.29<0.75) |
| 67617968 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.042601 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0033 €) | — | 0.58 | 0.292 (n=1762) | REJECTED | below_safety_margin(2451997530429<8520208175885), p_lower_below_threshold(0.29<0.75) |
| 67617968 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.042601 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0033 €) | — | 0.58 | 0.292 (n=1762) | REJECTED | below_safety_margin(2451997530429<8520208175885), p_lower_below_threshold(0.29<0.75) |
| 67617985 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.042601 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0033 €) | — | 0.57 | 0.292 (n=1762) | REJECTED | below_safety_margin(2442035071594<8520208175885), stale_data(4204ms>4000.0), p_lower_below_threshold(0.29<0.75) |
| 67617968 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 66.197364 USDC | 0.007843 USDC | 0.000000 USDC | 0.004369 USDC | 0.003474 USDC (0.0032 €) | — | 0.52 | 0.292 (n=1762) | REJECTED | below_safety_margin(3474<13239), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9175 ; taux observé 0.249 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
