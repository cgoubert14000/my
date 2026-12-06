# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-06T00:00:45+00:00 ; durée 76.17 min ; blocs 66601476 → 66624330 (8261 vus)

## Connexion
- Requêtes RPC : 68308 ; erreurs : 0 ; latence p50/p95 : 122.3/900.9 ms
- Rafraîchissements d'état : 8261 ; âge des données au dernier bloc : 4.4 s ; changements de frais LP observés (pools à frais dynamiques) : 3724
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 6374 ; cycles déclenchés par événement : 1180 ; avance médiane sur le rafraîchissement multicall : 139 ms
- Gaz : base fee 0.005050 gwei ; prix ETH (pool le plus profond) : 1,326.74 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 370 pools, 221 jetons, 11466 routes
- Par DEX : uniswap_v3 108, aerodrome 150, aerodrome_slipstream 77, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3515 (énumérés 227, par paires 0), mesurés 373, sous le plancher de 10000.0 $ : 3 → gardés 370 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1334.751448, 'cbBTC': 43476.048216, 'AERO': 0.312168}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 67,525,889 | 1,326.739379 | 66624331 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 16,885,706 | 0.030859 | 66624331 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,007,748 | 56.272969 | 66624331 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,621,132 | 0.030844 | 66624331 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,039,308 | 0.000023 | 66624331 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,907,321 | 1,326.564568 | 66624331 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,704,345 | 0.030856 | 66624331 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,356,511 | 3.199219 | 66624331 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,300,771 | 1,327.162295 | 66624331 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,262,542 | 0.998037 | 66624331 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 1,980,137 | 42,002.532011 | 66624331 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 123 | 1,676,866 | 1,327.104879 | 66624331 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,462,434 | 0.854833 | 66624331 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,373,432 | 0.000023 | 66624331 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,239,391 | 1,160,443.265075 | 66624331 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,237,094 | 0.030859 | 66624331 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,083,334 | 15.327725 | 66624331 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,040,640 | 89.730160 | 66624331 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/VVV | 3000 | 1,038,514 | 0.042383 | 66624331 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,024,199 | 0.000000 | 66624331 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,003,928 | 56.343071 | 66624331 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v2 | WETH/USDC | 3000 | 997,663 | 1,326.533686 | 66624331 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 424 | 927,148 | 0.000023 | 66624331 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 849,287 | 0.005663 | 66624331 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 807,815 | 415.789124 | 66624331 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 755,604 | 13,476.433118 | 66624331 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 750,271 | 4,248.571307 | 66624331 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 694,572 | 31,262,797.875466 | 66624331 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 671,436 | 0.000023 | 66624331 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 659,132 | 98.630015 | 66624331 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 631,099 | 0.000000 | 66624331 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 628,468 | 505,369.136093 | 66624331 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 618,271 | 0.010896 | 66624331 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 601,792 | 22,034,050.889932 | 66624331 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 584,877 | 0.032132 | 66624331 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 575,506 | 0.001725 | 66624331 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | WETH/USDC | 3000 | 546,380 | 1,326.792726 | 66624331 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| pancakeswap_v3 | ELSA/USDC | 100 | 537,595 | 0.078996 | 66624331 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4555 | 500,403 | 39.660138 | 66624331 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 448,215 | 0.805933 | 66624331 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 437,201 | 4,415,510.609474 | 66624331 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 407,675 | 1,042.548050 | 66624331 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/AERO | 10000 | 402,558 | 4,279.726408 | 66624331 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 398,235 | 1,326.509610 | 66624331 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4043 | 396,684 | 502,284.647631 | 66624331 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | TIG/USDC | 10000 | 392,487 | 0.194190 | 66624331 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 388,294 | 0.020395 | 66624331 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | USDC/MAI (stable) | 3000 | 344,970 | 1.352240 | 66624331 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/UNI | 10000 | 339,356 | 356.724592 | 66624331 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | USDC/USDT | 100 | 312,860 | 1.002418 | 66624331 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/cbZEC | 10000 | 309,616 | 1.593050 | 66624331 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 309,528 | 0.000007 | 66624331 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 298,828 | 0.037132 | 66624331 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/REPPO | 3000 | 271,895 | 153.446776 | 66624331 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome | WETH/SPX | 10000 | 270,007 | 5,905.892840 | 66624331 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 260,861 | 2,878,850.202197 | 66624331 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2754 | 260,184 | 56.263576 | 66624331 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 257,208 | 31.163341 | 66624331 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,749 | 0.700098 | 66624331 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 247,601 | 0.002706 | 66624331 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 9440 ; routes examinées : 108239040 ; candidats optimisés : 62837 ; net attendu > 0 : 39 ; dernier cycle 1459.3 ms
- Rejets (moteur) : {'spread_below_threshold': 102046718, 'liquidity_below_min': 4670301, 'negative_expected_net': 62798, 'borrow_bound_too_small': 15073, 'cycle_budget_exhausted': 6920}
- Enregistrements de la session : 10340 ; net attendu > 0 : 39 ; simulés (eth_call de la vraie tx) : 3 (ok 3, échec 0) ; étiquettes ghost N+1 : 3/3 positives
- Décisions : {'REJECTED': 10340} ; motifs de rejet : {'below_safety_margin': 35, 'negative_expected_net': 10301, 'p_lower_below_threshold': 39}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66608159 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.057583 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0020 €) | — | 0.28 | 0.158 (n=59) | REJECTED | below_safety_margin(1636428100071<11516575252405), p_lower_below_threshold(0.16<0.75) |
| 66608159 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.001549 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0020 €) | — | 0.32 | 0.158 (n=59) | REJECTED | below_safety_margin(5<30), p_lower_below_threshold(0.16<0.75) |
| 66608159 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 84.610349 USDC | 0.006079 USDC | 0.000000 USDC | 0.003981 USDC | 0.002098 USDC (0.0019 €) | — | 0.25 | 0.158 (n=59) | REJECTED | below_safety_margin(2098<16922), p_lower_below_threshold(0.16<0.75) |
| 66608488 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 3.914642 USDC | 0.001972 USDC | 0.000000 USDC | 0.000694 USDC | 0.001278 USDC (0.0012 €) | 0.001278 USDC | 3.26 | 0.238 (n=1361) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66608488 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.002991 WETH | 0.000001 WETH | 0.000000 WETH | 0.000001 WETH | 0.000001 WETH (0.0012 €) | 0.000001 WETH | 3.23 | 0.238 (n=1361) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66620318 | USDC→[aerodrome]→LCAP→[aerodrome]→WETH→[pancakeswap_v3]→USDC | 11.439973 USDC | 0.004895 USDC | 0.000000 USDC | 0.003625 USDC | 0.001270 USDC (0.0012 €) | — | 1.11 | 0.226 (n=100) | REJECTED | below_safety_margin(1270<2287), p_lower_below_threshold(0.23<0.75) |
| 66620319 | USDC→[aerodrome]→LCAP→[aerodrome]→WETH→[pancakeswap_v3]→USDC | 11.439973 USDC | 0.004895 USDC | 0.000000 USDC | 0.003625 USDC | 0.001270 USDC (0.0012 €) | — | 1.11 | 0.226 (n=100) | REJECTED | below_safety_margin(1270<2287), p_lower_below_threshold(0.23<0.75) |
| 66620320 | USDC→[aerodrome]→LCAP→[aerodrome]→WETH→[pancakeswap_v3]→USDC | 11.439973 USDC | 0.004895 USDC | 0.000000 USDC | 0.003625 USDC | 0.001270 USDC (0.0012 €) | — | 1.11 | 0.226 (n=100) | REJECTED | below_safety_margin(1270<2287), p_lower_below_threshold(0.23<0.75) |
| 66620321 | USDC→[aerodrome]→LCAP→[aerodrome]→WETH→[pancakeswap_v3]→USDC | 11.439973 USDC | 0.004895 USDC | 0.000000 USDC | 0.003625 USDC | 0.001270 USDC (0.0012 €) | — | 1.11 | 0.226 (n=100) | REJECTED | below_safety_margin(1270<2287), p_lower_below_threshold(0.23<0.75) |
| 66620318 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→LCAP→[aerodrome]→WETH | 0.008746 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0012 €) | — | 1.09 | 0.226 (n=100) | REJECTED | below_safety_margin(950403860019<1749295232564), p_lower_below_threshold(0.23<0.75) |
| 66620319 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→LCAP→[aerodrome]→WETH | 0.008746 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0012 €) | — | 1.09 | 0.226 (n=100) | REJECTED | below_safety_margin(950403860019<1749295232564), p_lower_below_threshold(0.23<0.75) |
| 66620320 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→LCAP→[aerodrome]→WETH | 0.008746 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0012 €) | — | 1.09 | 0.226 (n=100) | REJECTED | below_safety_margin(950403860019<1749295232564), p_lower_below_threshold(0.23<0.75) |
| 66620321 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→LCAP→[aerodrome]→WETH | 0.008746 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0012 €) | — | 1.09 | 0.226 (n=100) | REJECTED | below_safety_margin(950403860019<1749295232564), p_lower_below_threshold(0.23<0.75) |
| 66620318 | USDC→[aerodrome]→LCAP→[aerodrome]→WETH→[uniswap_v3]→USDC | 10.897282 USDC | 0.004798 USDC | 0.000000 USDC | 0.003826 USDC | 0.000972 USDC (0.0009 €) | — | 0.89 | 0.281 (n=255) | REJECTED | below_safety_margin(972<2179), p_lower_below_threshold(0.28<0.75) |
| 66620319 | USDC→[aerodrome]→LCAP→[aerodrome]→WETH→[uniswap_v3]→USDC | 10.897282 USDC | 0.004798 USDC | 0.000000 USDC | 0.003826 USDC | 0.000972 USDC (0.0009 €) | — | 0.89 | 0.281 (n=255) | REJECTED | below_safety_margin(972<2179), p_lower_below_threshold(0.28<0.75) |
| 66620320 | USDC→[aerodrome]→LCAP→[aerodrome]→WETH→[uniswap_v3]→USDC | 10.897282 USDC | 0.004798 USDC | 0.000000 USDC | 0.003826 USDC | 0.000972 USDC (0.0009 €) | — | 0.89 | 0.281 (n=255) | REJECTED | below_safety_margin(972<2179), p_lower_below_threshold(0.28<0.75) |
| 66620321 | USDC→[aerodrome]→LCAP→[aerodrome]→WETH→[uniswap_v3]→USDC | 10.897282 USDC | 0.004798 USDC | 0.000000 USDC | 0.003826 USDC | 0.000972 USDC (0.0009 €) | — | 0.89 | 0.281 (n=255) | REJECTED | below_safety_margin(972<2179), p_lower_below_threshold(0.28<0.75) |
| 66620318 | WETH→[uniswap_v3]→USDC→[aerodrome]→LCAP→[aerodrome]→WETH | 0.008334 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0009 €) | — | 0.87 | 0.281 (n=255) | REJECTED | below_safety_margin(725678083023<1666838567205), p_lower_below_threshold(0.28<0.75) |
| 66620319 | WETH→[uniswap_v3]→USDC→[aerodrome]→LCAP→[aerodrome]→WETH | 0.008334 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0009 €) | — | 0.87 | 0.281 (n=255) | REJECTED | below_safety_margin(725678083023<1666838567205), p_lower_below_threshold(0.28<0.75) |
| 66620320 | WETH→[uniswap_v3]→USDC→[aerodrome]→LCAP→[aerodrome]→WETH | 0.008334 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0009 €) | — | 0.87 | 0.281 (n=255) | REJECTED | below_safety_margin(725678083023<1666838567205), p_lower_below_threshold(0.28<0.75) |
| 66620321 | WETH→[uniswap_v3]→USDC→[aerodrome]→LCAP→[aerodrome]→WETH | 0.008334 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0009 €) | — | 0.87 | 0.281 (n=255) | REJECTED | below_safety_margin(725678083023<1666838567205), p_lower_below_threshold(0.28<0.75) |
| 66608488 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 3.564630 USDC | 0.001653 USDC | 0.000000 USDC | 0.000694 USDC | 0.000959 USDC (0.0009 €) | — | 2.69 | 0.371 (n=679) | REJECTED | p_lower_below_threshold(0.37<0.75) |
| 66608488 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.002723 WETH | 0.000001 WETH | 0.000000 WETH | 0.000001 WETH | 0.000001 WETH (0.0009 €) | 0.000001 WETH | 2.66 | 0.371 (n=679) | REJECTED | p_lower_below_threshold(0.37<0.75) |
| 66609584 | USDC→[aerodrome]→LCAP→[aerodrome]→WETH→[pancakeswap_v3]→USDC | 10.655307 USDC | 0.004256 USDC | 0.000000 USDC | 0.003639 USDC | 0.000617 USDC (0.0006 €) | — | 0.58 | 0.226 (n=100) | REJECTED | below_safety_margin(617<2131), p_lower_below_threshold(0.23<0.75) |
| 66609584 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→LCAP→[aerodrome]→WETH | 0.008083 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0006 €) | — | 0.57 | 0.226 (n=100) | REJECTED | below_safety_margin(457160974946<1616597954473), p_lower_below_threshold(0.23<0.75) |

## Fiabilité et décision
- Observations ghost : 9059 ; taux observé 0.245 ; borne inférieure crédible (0.9) 0.240 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.0% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
