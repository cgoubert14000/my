# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-09T09:51:12+00:00 ; durée 152.8 min ; blocs 68051614 → 68097435 (7765 vus)

## Connexion
- Requêtes RPC : 83856 ; erreurs : 102 ; latence p50/p95 : 379.0/1,445.5 ms
- Rafraîchissements d'état : 7763 ; âge des données au dernier bloc : 9.05 s ; changements de frais LP observés (pools à frais dynamiques) : 4667
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 32035 ; cycles déclenchés par événement : 5666 ; avance médiane sur le rafraîchissement multicall : 446 ms
- Gaz : base fee 0.005004 gwei ; prix ETH (pool le plus profond) : 1,438.52 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 229 jetons, 10658 routes
- Par DEX : uniswap_v3 111, aerodrome 152, aerodrome_slipstream 80, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 132 (rejetés 2) → 537 jetons ; pools candidats 3511 (énumérés 231, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1431.707464, 'cbBTC': 47982.773042, 'AERO': 0.312074}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,754,672 | 1,438.521800 | 68097461 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,561,984 | 0.029813 | 68097461 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,344,468 | 0.029803 | 68097461 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,151,426 | 62.920385 | 68097461 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,140,465 | 0.000021 | 68097461 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,072,499 | 1,435.723063 | 68097461 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,949,470 | 0.029823 | 68097461 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,538,502 | 0.999195 | 68097461 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,470,350 | 1,435.495800 | 68097461 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,307,947 | 3.217321 | 68097461 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,176,397 | 40,871.242040 | 68097461 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,821,517 | 1,435.418813 | 68097461 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,597,701 | 0.000021 | 68097461 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,357,738 | 0.857039 | 68097461 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,340,712 | 1,165,818.879168 | 68097461 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,339,495 | 0.029817 | 68097461 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,144,407 | 13.356078 | 68097461 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,074,614 | 0.000000 | 68097461 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,054,463 | 62.520978 | 68097461 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/cbBTC | 460 | 1,046,179 | 0.000021 | 68097461 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/VVV | 3000 | 1,046,065 | 0.043798 | 68097461 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,035,199 | 1,438.771926 | 68097461 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,033,459 | 90.981531 | 68097461 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 913,825 | 0.005688 | 68097461 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 865,858 | 443.278310 | 68097461 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 816,711 | 14,865.074938 | 68097461 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | XDP/USDC | 100 | 770,958 | 0.013732 | 68097461 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/AERO | 3000 | 758,975 | 4,616.304185 | 68097461 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 746,852 | 32,177,484.946948 | 68097461 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 708,616 | 0.000021 | 68097461 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 673,144 | 522,825.271706 | 68097461 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 671,290 | 20,971,044.722508 | 68097461 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 662,326 | 79.456269 | 68097461 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 661,878 | 0.000000 | 68097461 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | QUID/USDC | 100 | 636,399 | 0.036672 | 68097461 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 635,573 | 0.105370 | 68097461 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 629,968 | 0.001641 | 68097461 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome_slipstream | USDC/SAPIEN | 4515 | 596,554 | 32.487354 | 68097461 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 489,740 | 1,173.519935 | 68097461 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 486,043 | 0.801173 | 68097461 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 474,545 | 4,421,498.901144 | 68097461 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 467,267 | 0.268952 | 68097461 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 456,462 | 1,439.375667 | 68097461 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 448,108 | 0.025022 | 68097461 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 435,932 | 1.001810 | 68097461 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 429,633 | 1,435.671797 | 68097461 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 422,745 | 520,921.242207 | 68097461 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/AERO | 10000 | 410,185 | 4,583.720635 | 68097461 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 355,999 | 372.937904 | 68097461 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 350,812 | 1.888725 | 68097461 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 324,473 | 0.000006 | 68097461 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | USDC/MAI (stable) | 3000 | 317,275 | 1.340043 | 68097461 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 313,241 | 0.040800 | 68097461 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 310,731 | 1.001890 | 68097461 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 298,717 | 5,672.541153 | 68097461 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 282,696 | 2,870,903.227300 | 68097461 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2793 | 276,351 | 62.887427 | 68097461 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,354 | 31.371394 | 68097461 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,765 | 0.700567 | 68097461 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,140 | 0.002806 | 68097461 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 13428 ; routes examinées : 143115624 ; candidats optimisés : 339089 ; net attendu > 0 : 85 ; dernier cycle 281.0 ms
- Rejets (moteur) : {'spread_below_threshold': 139362765, 'liquidity_below_min': 2043127, 'negative_expected_net': 339004, 'unquotable': 45390, 'borrow_bound_too_small': 22280, 'cycle_budget_exhausted': 1039}
- Enregistrements de la session : 218747 ; net attendu > 0 : 85 ; simulés (eth_call de la vraie tx) : 2 (ok 1, échec 1) ; étiquettes ghost N+1 : 1/2 positives
- Décisions : {'REJECTED': 218747} ; motifs de rejet : {'below_safety_margin': 83, 'negative_expected_net': 218662, 'p_lower_below_threshold': 84, 'reliability_not_demonstrated': 1, 'simulation_failed': 1}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 68081810 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 339.987667 USDC | 0.060830 USDC | 0.000000 USDC | 0.003243 USDC | 0.057587 USDC (0.0530 €) | — | 1.69 | 0.126 (n=406) | REJECTED | below_safety_margin(57587<67997), p_lower_below_threshold(0.13<0.75) |
| 68081810 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.235866 WETH | 0.000042 WETH | 0.000000 WETH | 0.000002 WETH | 0.000040 WETH (0.0529 €) | — | 1.69 | 0.126 (n=406) | REJECTED | below_safety_margin(39906792244382<47173240408495), p_lower_below_threshold(0.13<0.75) |
| 68081810 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→cbBTC | 0.002109 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0178 €) | — | 1.90 | 0.293 (n=1767) | REJECTED | below_safety_margin(40<42), p_lower_below_threshold(0.29<0.75) |
| 68081810 | WETH→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.069879 WETH | 0.000017 WETH | 0.000000 WETH | 0.000003 WETH | 0.000013 WETH (0.0178 €) | — | 1.92 | 0.293 (n=1767) | REJECTED | below_safety_margin(13436762661041<13975821391883), p_lower_below_threshold(0.29<0.75) |
| 68081810 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 104.557458 USDC | 0.023996 USDC | 0.000000 USDC | 0.004777 USDC | 0.019219 USDC (0.0177 €) | — | 1.84 | 0.293 (n=1767) | REJECTED | below_safety_margin(19219<20911), p_lower_below_threshold(0.29<0.75) |
| 68081810 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 114.177583 USDC | 0.020738 USDC | 0.000000 USDC | 0.003243 USDC | 0.017495 USDC (0.0161 €) | — | 1.53 | 0.126 (n=406) | REJECTED | below_safety_margin(17495<22835), p_lower_below_threshold(0.13<0.75) |
| 68081810 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.079022 WETH | 0.000014 WETH | 0.000000 WETH | 0.000002 WETH | 0.000012 WETH (0.0161 €) | — | 1.53 | 0.126 (n=406) | REJECTED | below_safety_margin(12121923939190<15804352065588), p_lower_below_threshold(0.13<0.75) |
| 68081810 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.056381 WETH | 0.000014 WETH | 0.000000 WETH | 0.000003 WETH | 0.000011 WETH (0.0143 €) | — | 1.91 | 0.150 (n=62) | REJECTED | below_safety_margin(10757988822141<11276144627684), p_lower_below_threshold(0.15<0.75) |
| 68081810 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001552 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0142 €) | 0.000000 cbBTC | 2.06 | 0.150 (n=62) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 68081810 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 79.739288 USDC | 0.020006 USDC | 0.000000 USDC | 0.004777 USDC | 0.015229 USDC (0.0140 €) | — | 1.91 | 0.150 (n=62) | REJECTED | below_safety_margin(15229<15947), p_lower_below_threshold(0.15<0.75) |
| 68081810 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001342 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0089 €) | — | 1.49 | 0.150 (n=62) | REJECTED | below_safety_margin(20<26), p_lower_below_threshold(0.15<0.75) |
| 68081810 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 75.268316 USDC | 0.014446 USDC | 0.000000 USDC | 0.004777 USDC | 0.009669 USDC (0.0089 €) | — | 1.28 | 0.150 (n=62) | REJECTED | below_safety_margin(9669<15053), p_lower_below_threshold(0.15<0.75) |
| 68081810 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.048180 WETH | 0.000010 WETH | 0.000000 WETH | 0.000003 WETH | 0.000007 WETH (0.0087 €) | — | 1.36 | 0.150 (n=62) | REJECTED | below_safety_margin(6543064970972<9636058558692), p_lower_below_threshold(0.15<0.75) |
| 68086646 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 78.146939 USDC | 0.010789 USDC | 0.000000 USDC | 0.003242 USDC | 0.007547 USDC (0.0069 €) | — | 0.97 | 0.108 (n=133) | REJECTED | below_safety_margin(7547<15629), p_lower_below_threshold(0.11<0.75) |
| 68086646 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 78.146939 USDC | 0.010789 USDC | 0.000000 USDC | 0.003242 USDC | 0.007547 USDC (0.0069 €) | — | 0.97 | 0.108 (n=133) | REJECTED | below_safety_margin(7547<15629), p_lower_below_threshold(0.11<0.75) |
| 68086646 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.054474 WETH | 0.000007 WETH | 0.000000 WETH | 0.000002 WETH | 0.000005 WETH (0.0069 €) | — | 0.96 | 0.108 (n=133) | REJECTED | below_safety_margin(5232738923280<10894710347487), p_lower_below_threshold(0.11<0.75) |
| 68086646 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.054474 WETH | 0.000007 WETH | 0.000000 WETH | 0.000002 WETH | 0.000005 WETH (0.0069 €) | — | 0.96 | 0.108 (n=133) | REJECTED | below_safety_margin(5232738923280<10894710347487), p_lower_below_threshold(0.11<0.75) |
| 68086646 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.036399 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0046 €) | — | 0.95 | 0.293 (n=1767) | REJECTED | below_safety_margin(3464008546835<7279812178017), p_lower_below_threshold(0.29<0.75) |
| 68086646 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.036399 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0046 €) | — | 0.95 | 0.293 (n=1767) | REJECTED | below_safety_margin(3464008546835<7279812178017), p_lower_below_threshold(0.29<0.75) |
| 68086646 | cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000898 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0045 €) | — | 1.11 | 0.293 (n=1767) | REJECTED | below_safety_margin(10<17), p_lower_below_threshold(0.29<0.75) |
| 68086646 | cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000898 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0045 €) | — | 1.11 | 0.293 (n=1767) | REJECTED | below_safety_margin(10<17), p_lower_below_threshold(0.29<0.75) |
| 68086646 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 43.475671 USDC | 0.009331 USDC | 0.000000 USDC | 0.004557 USDC | 0.004774 USDC (0.0044 €) | — | 1.10 | 0.293 (n=1767) | REJECTED | below_safety_margin(4774<8695), p_lower_below_threshold(0.29<0.75) |
| 68086646 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 43.475671 USDC | 0.009331 USDC | 0.000000 USDC | 0.004557 USDC | 0.004774 USDC (0.0044 €) | — | 1.10 | 0.293 (n=1767) | REJECTED | below_safety_margin(4774<8695), p_lower_below_threshold(0.29<0.75) |
| 68079357 | USDC→[aerodrome_slipstream]→AERO→[uniswap_v3]→USDC | 19.004677 USDC | 0.007493 USDC | 0.000000 USDC | 0.003244 USDC | 0.004249 USDC (0.0039 €) | — | 2.24 | 0.102 (n=132) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.10<0.75) |
| 68081810 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 26.693799 USDC | 0.007937 USDC | 0.000000 USDC | 0.004559 USDC | 0.003378 USDC (0.0031 €) | — | 1.27 | 0.293 (n=1767) | REJECTED | below_safety_margin(3378<5338), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9218 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
