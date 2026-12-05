# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T14:42:06+00:00 ; durée 210.07 min ; blocs 66393684 → 66456711 (11309 vus)

## Connexion
- Requêtes RPC : 102588 ; erreurs : 115 ; latence p50/p95 : 403.6/1,743.3 ms
- Rafraîchissements d'état : 11309 ; âge des données au dernier bloc : 9.17 s ; changements de frais LP observés (pools à frais dynamiques) : 17414
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 18548 ; cycles déclenchés par événement : 3124 ; avance médiane sur le rafraîchissement multicall : 312 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,317.30 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 371 pools, 226 jetons, 11120 routes
- Par DEX : uniswap_v3 107, aerodrome 154, aerodrome_slipstream 75, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3556 (énumérés 229, par paires 0), mesurés 374, sous le plancher de 10000.0 $ : 3 → gardés 371 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1396.051571, 'cbBTC': 43979.871466, 'AERO': 0.302309}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 66,726,066 | 1,318.204450 | 66456746 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,297,294 | 0.030671 | 66456746 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 5,941,211 | 56.733666 | 66456746 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,555,121 | 0.030649 | 66456746 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 3,917,844 | 1,321.310893 | 66456746 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,567,868 | 0.000023 | 66456746 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,682,018 | 0.030668 | 66456746 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,329,312 | 3.384108 | 66456746 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,231,246 | 1.000037 | 66456746 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,201,759 | 1,321.242602 | 66456746 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | WETH/KTA | 3000 | 1,950,780 | 42,662.806227 | 66456746 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 200 | 1,665,502 | 1,321.545483 | 66456746 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,464,394 | 0.853447 | 66456746 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,237,437 | 1,147,609.119675 | 66456746 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,226,001 | 0.030660 | 66456746 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,082,111 | 15.372043 | 66456746 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,040,819 | 89.699370 | 66456746 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | WETH/VVV | 10000 | 1,022,093 | 56.420453 | 66456746 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,020,048 | 0.000000 | 66456746 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 1,016,573 | 0.043025 | 66456746 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 994,486 | 1,318.130031 | 66456746 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 424 | 930,090 | 0.000023 | 66456746 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/cbBTC | 3000 | 838,991 | 0.000023 | 66456746 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | CLANKER/WETH | 10000 | 830,661 | 0.005637 | 66456746 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 800,164 | 0.000023 | 66456746 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 794,680 | 436.069673 | 66456746 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 739,289 | 14,215.221535 | 66456746 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 718,724 | 4,461.175460 | 66456746 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 704,239 | 29,707,538.147094 | 66456746 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 661,074 | 98.051467 | 66456746 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 633,267 | 0.000000 | 66456746 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | XDP/USDC | 100 | 618,814 | 0.010926 | 66456746 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 614,705 | 526,878.009996 | 66456746 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 599,840 | 21,871,835.282940 | 66456746 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 574,492 | 0.031298 | 66456746 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 571,424 | 1,317.834799 | 66456746 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 571,257 | 0.001702 | 66456746 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 542,837 | 0.080200 | 66456746 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 497,742 | 39.901833 | 66456746 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 446,470 | 0.801195 | 66456746 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 430,189 | 4,490,336.807007 | 66456746 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 392,282 | 0.194087 | 66456746 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | WETH/USDC | 500 | 391,708 | 1,320.980710 | 66456746 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 390,009 | 4,443.053571 | 66456746 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 385,596 | 0.020201 | 66456746 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4064 | 385,268 | 526,674.126275 | 66456746 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/MORPHO | 3000 | 384,636 | 995.846976 | 66456746 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/MAI (stable) | 3000 | 346,461 | 1.344121 | 66456746 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/UNI | 10000 | 306,860 | 356.365180 | 66456746 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 301,658 | 1.639559 | 66456746 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 300,168 | 0.000007 | 66456746 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 296,603 | 0.036581 | 66456746 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 284,388 | 1.002889 | 66456746 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/DEGEN | 3000 | 265,867 | 2,591,319.609391 | 66456746 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | WETH/SPX | 10000 | 265,850 | 6,005.698626 | 66456746 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/REPPO | 3000 | 262,544 | 160.673959 | 66456746 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome_slipstream | WETH/VVV | 2736 | 258,278 | 56.754162 | 66456746 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 257,221 | 31.160352 | 66456746 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,656 | 0.699655 | 66456746 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 246,598 | 0.002684 | 66456746 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 14432 ; routes examinées : 128458240 ; candidats optimisés : 80245 ; net attendu > 0 : 460 ; dernier cycle 513.0 ms
- Rejets (moteur) : {'spread_below_threshold': 120202374, 'liquidity_below_min': 5425747, 'borrow_bound_too_small': 125634, 'negative_expected_net': 79785, 'unquotable': 9878, 'cycle_budget_exhausted': 8405}
- Enregistrements de la session : 9225 ; net attendu > 0 : 206 ; simulés (eth_call de la vraie tx) : 15 (ok 15, échec 0) ; étiquettes ghost N+1 : 9/15 positives
- Décisions : {'REJECTED': 9225} ; motifs de rejet : {'below_safety_margin': 88, 'negative_expected_net': 9019, 'p_lower_below_threshold': 189, 'reliability_not_demonstrated': 17, 'sim_below_estimate': 2, 'stale_data': 61}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66429552 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.245787 WETH | 0.000288 WETH | 0.000000 WETH | 0.000027 WETH | 0.000261 WETH (0.3016 €) | 0.000261 WETH | 10.61 | 0.161 (n=251) | REJECTED | stale_data(6329ms>4000.0), p_lower_below_threshold(0.16<0.75) |
| 66429552 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 314.976660 USDC | 0.362331 USDC | 0.000000 USDC | 0.034533 USDC | 0.327798 USDC (0.3016 €) | — | 10.41 | 0.161 (n=251) | REJECTED | stale_data(6334ms>4000.0), p_lower_below_threshold(0.16<0.75) |
| 66429552 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.007335 cbBTC | 0.000009 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000008 cbBTC (0.3015 €) | — | 10.91 | 0.161 (n=251) | REJECTED | stale_data(6339ms>4000.0), p_lower_below_threshold(0.16<0.75) |
| 66429552 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.004100 cbBTC | 0.000007 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000007 cbBTC (0.2484 €) | — | 16.07 | 0.011 (n=124) | REJECTED | stale_data(6154ms>4000.0), p_lower_below_threshold(0.01<0.75) |
| 66429552 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 168.599156 USDC | 0.297413 USDC | 0.000000 USDC | 0.027718 USDC | 0.269695 USDC (0.2481 €) | — | 16.00 | 0.011 (n=124) | REJECTED | stale_data(6151ms>4000.0), p_lower_below_threshold(0.01<0.75) |
| 66429552 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.156792 WETH | 0.000176 WETH | 0.000000 WETH | 0.000027 WETH | 0.000149 WETH (0.1719 €) | 0.000149 WETH | 9.48 | 0.121 (n=169) | REJECTED | stale_data(6378ms>4000.0), p_lower_below_threshold(0.12<0.75) |
| 66429552 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.004624 cbBTC | 0.000005 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000005 cbBTC (0.1718 €) | — | 9.86 | 0.121 (n=169) | REJECTED | stale_data(6386ms>4000.0), p_lower_below_threshold(0.12<0.75) |
| 66429552 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 202.389968 USDC | 0.221316 USDC | 0.000000 USDC | 0.034533 USDC | 0.186783 USDC (0.1718 €) | — | 9.23 | 0.121 (n=169) | REJECTED | stale_data(6382ms>4000.0), p_lower_below_threshold(0.12<0.75) |
| 66429552 | USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 231.693872 USDC | 0.210791 USDC | 0.000000 USDC | 0.034533 USDC | 0.176258 USDC (0.1622 €) | — | 7.61 | 0.347 (n=660) | REJECTED | stale_data(6483ms>4000.0), p_lower_below_threshold(0.35<0.75) |
| 66429552 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→WETH | 0.186096 WETH | 0.000168 WETH | 0.000000 WETH | 0.000027 WETH | 0.000140 WETH (0.1621 €) | 0.000140 WETH | 7.54 | 0.347 (n=660) | REJECTED | stale_data(6478ms>4000.0), p_lower_below_threshold(0.35<0.75) |
| 66429552 | cbBTC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.005571 cbBTC | 0.000005 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000004 cbBTC (0.1621 €) | — | 7.72 | 0.347 (n=660) | REJECTED | stale_data(6488ms>4000.0), p_lower_below_threshold(0.35<0.75) |
| 66429552 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 222.820975 USDC | 0.203915 USDC | 0.000000 USDC | 0.034533 USDC | 0.169382 USDC (0.1558 €) | — | 7.60 | 0.237 (n=1355) | REJECTED | stale_data(6464ms>4000.0), p_lower_below_threshold(0.24<0.75) |
| 66429552 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.005347 cbBTC | 0.000005 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000004 cbBTC (0.1556 €) | — | 7.72 | 0.237 (n=1355) | REJECTED | stale_data(6468ms>4000.0), p_lower_below_threshold(0.24<0.75) |
| 66429552 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.176957 WETH | 0.000162 WETH | 0.000000 WETH | 0.000027 WETH | 0.000135 WETH (0.1556 €) | — | 7.61 | 0.237 (n=1355) | REJECTED | stale_data(6460ms>4000.0), p_lower_below_threshold(0.24<0.75) |
| 66429552 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.087955 WETH | 0.000103 WETH | 0.000000 WETH | 0.000027 WETH | 0.000075 WETH (0.0872 €) | — | 8.57 | 0.006 (n=1) | REJECTED | stale_data(6353ms>4000.0), reliability_not_demonstrated |
| 66429552 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 108.965859 USDC | 0.129216 USDC | 0.000000 USDC | 0.034533 USDC | 0.094683 USDC (0.0871 €) | — | 8.69 | 0.006 (n=1) | REJECTED | stale_data(6357ms>4000.0), reliability_not_demonstrated |
| 66429552 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002652 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000002 cbBTC (0.0871 €) | — | 8.71 | 0.006 (n=1) | REJECTED | stale_data(6361ms>4000.0), reliability_not_demonstrated |
| 66429552 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.077762 WETH | 0.000095 WETH | 0.000000 WETH | 0.000029 WETH | 0.000066 WETH (0.0765 €) | — | 8.51 | 0.161 (n=251) | REJECTED | stale_data(6281ms>4000.0), p_lower_below_threshold(0.16<0.75) |
| 66429552 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.002281 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000002 cbBTC (0.0765 €) | — | 8.90 | 0.161 (n=251) | REJECTED | stale_data(6289ms>4000.0), p_lower_below_threshold(0.16<0.75) |
| 66429552 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 99.929177 USDC | 0.118907 USDC | 0.000000 USDC | 0.035841 USDC | 0.083066 USDC (0.0764 €) | — | 8.31 | 0.161 (n=251) | REJECTED | stale_data(6285ms>4000.0), p_lower_below_threshold(0.16<0.75) |
| 66429552 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 102.484829 USDC | 0.105253 USDC | 0.000000 USDC | 0.034533 USDC | 0.070720 USDC (0.0651 €) | — | 6.90 | 0.237 (n=1355) | REJECTED | stale_data(6409ms>4000.0), p_lower_below_threshold(0.24<0.75) |
| 66429552 | WETH→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.080427 WETH | 0.000084 WETH | 0.000000 WETH | 0.000027 WETH | 0.000056 WETH (0.0649 €) | — | 6.98 | 0.237 (n=1355) | REJECTED | stale_data(6405ms>4000.0), p_lower_below_threshold(0.24<0.75) |
| 66429552 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→cbBTC | 0.002354 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000002 cbBTC (0.0648 €) | — | 7.31 | 0.237 (n=1355) | REJECTED | stale_data(6413ms>4000.0), p_lower_below_threshold(0.24<0.75) |
| 66408024 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 211.166118 USDC | 0.073591 USDC | 0.000000 USDC | 0.004281 USDC | 0.069310 USDC (0.0638 €) | — | 3.28 | 0.170 (n=13) | REJECTED | reliability_not_demonstrated |
| 66408024 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.004713 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0637 €) | — | 3.39 | 0.170 (n=13) | REJECTED | reliability_not_demonstrated |

## Fiabilité et décision
- Observations ghost : 9024 ; taux observé 0.244 ; borne inférieure crédible (0.9) 0.238 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.8% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
