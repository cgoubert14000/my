# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-08T21:31:11+00:00 ; durée 107.12 min ; blocs 67843308 → 67875443 (5855 vus)

## Connexion
- Requêtes RPC : 55942 ; erreurs : 0 ; latence p50/p95 : 553.0/1,684.2 ms
- Rafraîchissements d'état : 5855 ; âge des données au dernier bloc : 7.48 s ; changements de frais LP observés (pools à frais dynamiques) : 2961
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 8664 ; cycles déclenchés par événement : 3488 ; avance médiane sur le rafraîchissement multicall : 294 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,434.03 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 230 jetons, 11728 routes
- Par DEX : uniswap_v3 114, aerodrome 154, aerodrome_slipstream 80, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3528 (énumérés 233, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1438.120289, 'cbBTC': 47648.037347, 'AERO': 0.304358}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,440,491 | 1,434.026006 | 67875465 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,292,868 | 0.030176 | 67875465 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,667,056 | 0.030163 | 67875465 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,132,727 | 62.909581 | 67875465 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,383,518 | 0.000021 | 67875465 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,062,087 | 1,431.597599 | 67875465 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,941,821 | 0.030164 | 67875465 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,498,880 | 1.000001 | 67875465 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,464,786 | 1,431.366539 | 67875465 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,318,862 | 3.191923 | 67875465 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,167,591 | 40,946.864901 | 67875465 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 169 | 1,816,103 | 1,431.252681 | 67875465 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,572,843 | 0.000021 | 67875465 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,586 | 0.856118 | 67875465 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,339,702 | 1,160,290.401749 | 67875465 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,328,532 | 0.030150 | 67875465 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,151,118 | 13.166857 | 67875465 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,082,836 | 62.548753 | 67875465 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,072,525 | 0.000000 | 67875465 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 1,042,850 | 0.043916 | 67875465 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,033,491 | 90.975841 | 67875465 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,033,445 | 1,434.030234 | 67875465 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 484 | 1,032,507 | 0.000021 | 67875465 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 919,427 | 0.005699 | 67875465 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 872,284 | 420.219091 | 67875465 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 826,062 | 13,915.309978 | 67875465 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 762,364 | 4,567.939828 | 67875465 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 748,631 | 31,597,197.542782 | 67875465 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 706,148 | 0.000021 | 67875465 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 687,951 | 0.013224 | 67875465 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 678,379 | 507,231.575757 | 67875465 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 651,791 | 21,944,045.216399 | 67875465 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | DRB/WETH | 10000 | 650,666 | 0.000000 | 67875465 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome | USDC/NOCK | 3000 | 639,697 | 85.177269 | 67875465 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| aerodrome_slipstream | USDC/SAPIEN | 4550 | 632,235 | 30.092847 | 67875465 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 624,026 | 0.001660 | 67875465 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 619,964 | 0.035145 | 67875465 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 615,850 | 0.099253 | 67875465 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/MORPHO | 3000 | 496,642 | 1,131.928529 | 67875465 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 484,524 | 0.801173 | 67875465 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 470,331 | 0.272559 | 67875465 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 462,856 | 4,617,879.513417 | 67875465 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 455,765 | 1,435.336457 | 67875465 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 442,522 | 0.024577 | 67875465 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 434,324 | 1.002038 | 67875465 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 428,914 | 1,431.681236 | 67875465 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4040 | 428,085 | 508,050.751061 | 67875465 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/AERO | 10000 | 411,167 | 4,601.767421 | 67875465 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 357,962 | 368.755658 | 67875465 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 351,311 | 1.881225 | 67875465 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,686 | 1.349301 | 67875465 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 324,391 | 0.000007 | 67875465 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 313,562 | 0.040884 | 67875465 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 310,718 | 1.002093 | 67875465 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 301,369 | 5,538.382762 | 67875465 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 290,849 | 2,699,986.536085 | 67875465 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2736 | 277,604 | 62.884430 | 67875465 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,703 | 31.286221 | 67875465 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,757 | 0.700527 | 67875465 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,747 | 0.002820 | 67875465 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 9342 ; routes examinées : 109562976 ; candidats optimisés : 43682 ; net attendu > 0 : 78 ; dernier cycle 464.9 ms
- Rejets (moteur) : {'spread_below_threshold': 106630701, 'liquidity_below_min': 1838512, 'negative_expected_net': 43604, 'borrow_bound_too_small': 10035}
- Enregistrements de la session : 3298 ; net attendu > 0 : 78 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 3298} ; motifs de rejet : {'below_safety_margin': 78, 'negative_expected_net': 3220, 'p_lower_below_threshold': 78}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67870290 | WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.012371 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0015 €) | — | 0.94 | 0.293 (n=1767) | REJECTED | below_safety_margin(1165064704854<2474203925034), p_lower_below_threshold(0.29<0.75) |
| 67870294 | WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.012371 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0015 €) | — | 0.94 | 0.293 (n=1767) | REJECTED | below_safety_margin(1165064704854<2474203925034), p_lower_below_threshold(0.29<0.75) |
| 67870291 | WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.012371 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0015 €) | — | 0.94 | 0.293 (n=1767) | REJECTED | below_safety_margin(1165064704854<2474203925034), p_lower_below_threshold(0.29<0.75) |
| 67870290 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC | 17.665644 USDC | 0.006204 USDC | 0.000000 USDC | 0.004543 USDC | 0.001661 USDC (0.0015 €) | — | 0.94 | 0.293 (n=1767) | REJECTED | below_safety_margin(1661<3533), p_lower_below_threshold(0.29<0.75) |
| 67870294 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC | 17.665644 USDC | 0.006204 USDC | 0.000000 USDC | 0.004543 USDC | 0.001661 USDC (0.0015 €) | — | 0.94 | 0.293 (n=1767) | REJECTED | below_safety_margin(1661<3533), p_lower_below_threshold(0.29<0.75) |
| 67870291 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC | 17.665644 USDC | 0.006204 USDC | 0.000000 USDC | 0.004543 USDC | 0.001661 USDC (0.0015 €) | — | 0.94 | 0.293 (n=1767) | REJECTED | below_safety_margin(1661<3533), p_lower_below_threshold(0.29<0.75) |
| 67870290 | WETH→[uniswap_v3]→AERO→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.017795 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0015 €) | — | 0.63 | 0.377 (n=686) | REJECTED | below_safety_margin(1128080247772<3558935372260), p_lower_below_threshold(0.38<0.75) |
| 67870294 | WETH→[uniswap_v3]→AERO→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.017795 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0015 €) | — | 0.63 | 0.377 (n=686) | REJECTED | below_safety_margin(1128080247772<3558935372260), p_lower_below_threshold(0.38<0.75) |
| 67870291 | WETH→[uniswap_v3]→AERO→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.017795 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0015 €) | — | 0.63 | 0.377 (n=686) | REJECTED | below_safety_margin(1128080247772<3558935372260), p_lower_below_threshold(0.38<0.75) |
| 67870290 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→AERO→[uniswap_v3]→USDC | 25.613119 USDC | 0.005934 USDC | 0.000000 USDC | 0.004325 USDC | 0.001609 USDC (0.0015 €) | — | 0.63 | 0.377 (n=686) | REJECTED | below_safety_margin(1609<5122), p_lower_below_threshold(0.38<0.75) |
| 67870294 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→AERO→[uniswap_v3]→USDC | 25.613119 USDC | 0.005934 USDC | 0.000000 USDC | 0.004325 USDC | 0.001609 USDC (0.0015 €) | — | 0.63 | 0.377 (n=686) | REJECTED | below_safety_margin(1609<5122), p_lower_below_threshold(0.38<0.75) |
| 67870291 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→AERO→[uniswap_v3]→USDC | 25.613119 USDC | 0.005934 USDC | 0.000000 USDC | 0.004325 USDC | 0.001609 USDC (0.0015 €) | — | 0.63 | 0.377 (n=686) | REJECTED | below_safety_margin(1609<5122), p_lower_below_threshold(0.38<0.75) |
| 67870290 | WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.011757 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0012 €) | — | 0.75 | 0.293 (n=1767) | REJECTED | below_safety_margin(883775279942<2351308893038), p_lower_below_threshold(0.29<0.75) |
| 67870294 | WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.011757 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0012 €) | — | 0.75 | 0.293 (n=1767) | REJECTED | below_safety_margin(883775279942<2351308893038), p_lower_below_threshold(0.29<0.75) |
| 67870291 | WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.011757 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0012 €) | — | 0.75 | 0.293 (n=1767) | REJECTED | below_safety_margin(883775279942<2351308893038), p_lower_below_threshold(0.29<0.75) |
| 67870290 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC | 16.496426 USDC | 0.005801 USDC | 0.000000 USDC | 0.004543 USDC | 0.001258 USDC (0.0012 €) | — | 0.76 | 0.293 (n=1767) | REJECTED | below_safety_margin(1258<3299), p_lower_below_threshold(0.29<0.75) |
| 67870294 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC | 16.496426 USDC | 0.005801 USDC | 0.000000 USDC | 0.004543 USDC | 0.001258 USDC (0.0012 €) | — | 0.76 | 0.293 (n=1767) | REJECTED | below_safety_margin(1258<3299), p_lower_below_threshold(0.29<0.75) |
| 67870291 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC | 16.496426 USDC | 0.005801 USDC | 0.000000 USDC | 0.004543 USDC | 0.001258 USDC (0.0012 €) | — | 0.76 | 0.293 (n=1767) | REJECTED | below_safety_margin(1258<3299), p_lower_below_threshold(0.29<0.75) |
| 67870290 | WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.011755 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0010 €) | — | 0.68 | 0.293 (n=1767) | REJECTED | below_safety_margin(794165478456<2350967789817), p_lower_below_threshold(0.29<0.75) |
| 67870294 | WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.011755 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0010 €) | — | 0.68 | 0.293 (n=1767) | REJECTED | below_safety_margin(794165478456<2350967789817), p_lower_below_threshold(0.29<0.75) |
| 67870291 | WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.011755 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0010 €) | — | 0.68 | 0.293 (n=1767) | REJECTED | below_safety_margin(794165478456<2350967789817), p_lower_below_threshold(0.29<0.75) |
| 67870290 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC | 16.657787 USDC | 0.005673 USDC | 0.000000 USDC | 0.004543 USDC | 0.001130 USDC (0.0010 €) | — | 0.68 | 0.293 (n=1767) | REJECTED | below_safety_margin(1130<3331), p_lower_below_threshold(0.29<0.75) |
| 67870294 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC | 16.657787 USDC | 0.005673 USDC | 0.000000 USDC | 0.004543 USDC | 0.001130 USDC (0.0010 €) | — | 0.68 | 0.293 (n=1767) | REJECTED | below_safety_margin(1130<3331), p_lower_below_threshold(0.29<0.75) |
| 67870291 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC | 16.657787 USDC | 0.005673 USDC | 0.000000 USDC | 0.004543 USDC | 0.001130 USDC (0.0010 €) | — | 0.68 | 0.293 (n=1767) | REJECTED | below_safety_margin(1130<3331), p_lower_below_threshold(0.29<0.75) |
| 67870290 | WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.011757 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0010 €) | — | 0.64 | 0.293 (n=1767) | REJECTED | below_safety_margin(748728256961<2351308893038), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9206 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
