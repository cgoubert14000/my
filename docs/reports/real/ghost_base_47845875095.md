# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-07T17:16:59+00:00 ; durée 137.99 min ; blocs 67325799 → 67367179 (13515 vus)

## Connexion
- Requêtes RPC : 114434 ; erreurs : 20 ; latence p50/p95 : 140.8/1,062.8 ms
- Rafraîchissements d'état : 13515 ; âge des données au dernier bloc : 6.47 s ; changements de frais LP observés (pools à frais dynamiques) : 9154
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 794 ; cycles déclenchés par événement : 195 ; avance médiane sur le rafraîchissement multicall : 125 ms
- Gaz : base fee 0.006237 gwei ; prix ETH (pool le plus profond) : 1,454.28 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 230 jetons, 11526 routes
- Par DEX : uniswap_v3 111, aerodrome 155, aerodrome_slipstream 81, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3534 (énumérés 235, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1451.28893, 'cbBTC': 46527.731562, 'AERO': 0.319484}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,641,320 | 1,454.276701 | 67367197 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,066,450 | 0.030694 | 67367197 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,779,255 | 0.030622 | 67367197 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,359,846 | 60.291130 | 67367197 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,356,697 | 0.000021 | 67367197 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,235,413 | 1,454.931786 | 67367197 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,967,804 | 0.030684 | 67367197 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,495,894 | 0.997407 | 67367197 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,488,376 | 1,454.972461 | 67367197 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,367,312 | 3.123314 | 67367197 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,149,158 | 42,838.889518 | 67367197 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 115 | 1,848,451 | 1,454.837297 | 67367197 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,416,892 | 0.000021 | 67367197 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,520 | 0.853181 | 67367197 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,355,799 | 1,165,126.146431 | 67367197 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2570 | 1,341,394 | 0.030635 | 67367197 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,104,537 | 14.587305 | 67367197 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,097,681 | 0.000000 | 67367197 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,094,740 | 59.916321 | 67367197 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,082,229 | 0.041442 | 67367197 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,040,551 | 1,454.312089 | 67367197 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,035,122 | 90.689298 | 67367197 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 496 | 1,027,786 | 0.000021 | 67367197 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 915,112 | 0.005561 | 67367197 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 877,748 | 436.470377 | 67367197 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 816,240 | 14,252.482632 | 67367197 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 781,348 | 4,539.692937 | 67367197 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 760,708 | 31,329,709.754977 | 67367197 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 722,600 | 0.014592 | 67367197 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 704,440 | 0.000021 | 67367197 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 694,291 | 494,654.687621 | 67367197 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 686,918 | 0.000000 | 67367197 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | ELSA/USDC | 100 | 670,568 | 0.117429 | 67367197 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | USDC/NOCK | 3000 | 656,066 | 80.979694 | 67367197 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/TOSHI | 10000 | 651,371 | 22,620,915.729388 | 67367197 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 624,289 | 0.001672 | 67367197 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 602,543 | 0.033608 | 67367197 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4530 | 573,339 | 33.898610 | 67367197 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | TIG/USDC | 10000 | 500,638 | 0.308431 | 67367197 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 494,733 | 1,158.196441 | 67367197 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 492,132 | 0.802267 | 67367197 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 480,211 | 4,410,992.846332 | 67367197 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 473,000 | 1,455.132139 | 67367197 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | WETH/BRETT | 4049 | 439,792 | 497,789.144601 | 67367197 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 429,815 | 1,455.002034 | 67367197 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | FLOCK/USDC | 3000 | 427,274 | 0.023310 | 67367197 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 425,669 | 4,517.834658 | 67367197 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 361,182 | 372.016350 | 67367197 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 345,298 | 1.925080 | 67367197 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 330,145 | 1.367098 | 67367197 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 328,904 | 0.000007 | 67367197 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 308,847 | 0.039663 | 67367197 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 302,758 | 5,643.763589 | 67367197 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 289,255 | 2,802,643.851662 | 67367197 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2709 | 286,170 | 60.297486 | 67367197 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | USDC/USDT | 100 | 268,606 | 1.003014 | 67367197 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/TALNT | 3000 | 256,257 | 31.395054 | 67367197 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,916 | 0.002846 | 67367197 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67367197 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/ADS | 3000 | 236,018 | 5,225.587393 | 67367197 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |

## Recherche d'opportunités
- Cycles : 13709 ; routes examinées : 158009934 ; candidats optimisés : 349150 ; net attendu > 0 : 344 ; dernier cycle 2112.2 ms
- Rejets (moteur) : {'spread_below_threshold': 152295548, 'liquidity_below_min': 3367358, 'negative_expected_net': 348806, 'unquotable': 301504, 'borrow_bound_too_small': 31326, 'cycle_budget_exhausted': 13201}
- Enregistrements de la session : 202094 ; net attendu > 0 : 344 ; simulés (eth_call de la vraie tx) : 30 (ok 20, échec 10) ; étiquettes ghost N+1 : 12/26 positives
- Décisions : {'REJECTED': 202094} ; motifs de rejet : {'below_safety_margin': 260, 'negative_expected_net': 201750, 'p_lower_below_threshold': 331, 'reliability_not_demonstrated': 13, 'sim_below_estimate': 4, 'simulation_failed': 10, 'stale_data': 6}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67336892 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 735.999676 USDC | 0.288996 USDC | 0.000000 USDC | 0.007888 USDC | 0.281108 USDC (0.2586 €) | — | 3.82 | 0.094 (n=125) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.500916 WETH | 0.000196 WETH | 0.000000 WETH | 0.000005 WETH | 0.000191 WETH (0.2581 €) | 0.000191 WETH | 3.81 | 0.094 (n=125) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 67336892 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 325.219745 USDC | 0.129443 USDC | 0.000000 USDC | 0.008412 USDC | 0.121031 USDC (0.1113 €) | — | 3.72 | 0.080 (n=525) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.221830 WETH | 0.000088 WETH | 0.000000 WETH | 0.000006 WETH | 0.000082 WETH (0.1111 €) | 0.000082 WETH | 3.71 | 0.080 (n=525) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 67336892 | USDC→[aerodrome]→AERO→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 304.096481 USDC | 0.129389 USDC | 0.000000 USDC | 0.010065 USDC | 0.119324 USDC (0.1098 €) | — | 3.92 | 0.193 (n=350) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[aerodrome]→AERO→[uniswap_v3]→WETH | 0.206839 WETH | 0.000088 WETH | 0.000000 WETH | 0.000007 WETH | 0.000081 WETH (0.1095 €) | 0.000081 WETH | 3.92 | 0.193 (n=350) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 67336892 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 242.868327 USDC | 0.103683 USDC | 0.000000 USDC | 0.007888 USDC | 0.095795 USDC (0.0881 €) | — | 3.94 | 0.094 (n=125) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.165624 WETH | 0.000070 WETH | 0.000000 WETH | 0.000005 WETH | 0.000065 WETH (0.0879 €) | — | 3.93 | 0.094 (n=125) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 67336892 | USDC→[uniswap_v2]→WETH→[uniswap_v3]→USDC | 223.112072 USDC | 0.100172 USDC | 0.000000 USDC | 0.006817 USDC | 0.093355 USDC (0.0859 €) | — | 4.18 | 0.002 (n=5) | REJECTED | reliability_not_demonstrated |
| 67336892 | WETH→[uniswap_v3]→USDC→[uniswap_v2]→WETH | 0.151934 WETH | 0.000068 WETH | 0.000000 WETH | 0.000005 WETH | 0.000063 WETH (0.0857 €) | — | 4.18 | 0.002 (n=5) | REJECTED | reliability_not_demonstrated |
| 67327492 | USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC→[uniswap_v3]→USDC | 265.575758 USDC | 0.104928 USDC | 0.000000 USDC | 0.015615 USDC | 0.089313 USDC (0.0822 €) | — | 3.36 | 0.194 (n=348) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |
| 67327492 | cbBTC→[uniswap_v3]→USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC | 0.005310 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0816 €) | — | 3.54 | 0.194 (n=348) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |
| 67336892 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 152.958858 USDC | 0.094372 USDC | 0.000000 USDC | 0.011065 USDC | 0.083307 USDC (0.0766 €) | — | 5.45 | 0.355 (n=673) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.103999 WETH | 0.000064 WETH | 0.000000 WETH | 0.000008 WETH | 0.000057 WETH (0.0765 €) | — | 5.44 | 0.355 (n=673) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 67327063 | USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 220.564606 USDC | 0.096261 USDC | 0.000000 USDC | 0.013649 USDC | 0.082612 USDC (0.0760 €) | 0.012418 USDC | 3.75 | 0.331 (n=255) | REJECTED | sim_below_estimate(26067<96261), p_lower_below_threshold(0.33<0.75) |
| 67327063 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC | 0.004423 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0754 €) | 0.000000 cbBTC | 3.96 | 0.331 (n=255) | REJECTED | sim_below_estimate(64<204), p_lower_below_threshold(0.33<0.75) |
| 67336892 | USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 145.059392 USDC | 0.084886 USDC | 0.000000 USDC | 0.011065 USDC | 0.073821 USDC (0.0679 €) | — | 5.09 | 0.355 (n=673) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH | 0.098849 WETH | 0.000058 WETH | 0.000000 WETH | 0.000008 WETH | 0.000050 WETH (0.0677 €) | — | 5.07 | 0.355 (n=673) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 67336892 | USDC→[pancakeswap_v3]→USDT→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 142.063788 USDC | 0.083180 USDC | 0.000000 USDC | 0.011065 USDC | 0.072115 USDC (0.0663 €) | — | 5.08 | 0.243 (n=1381) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→USDT→[uniswap_v3]→WETH | 0.096954 WETH | 0.000057 WETH | 0.000000 WETH | 0.000008 WETH | 0.000049 WETH (0.0662 €) | — | 5.05 | 0.243 (n=1381) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67336892 | USDC→[aerodrome]→AERO→[aerodrome]→WETH→[uniswap_v3]→USDC | 118.387614 USDC | 0.078510 USDC | 0.000000 USDC | 0.009589 USDC | 0.068921 USDC (0.0634 €) | — | 5.82 | 0.193 (n=350) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[aerodrome]→AERO→[aerodrome]→WETH | 0.080665 WETH | 0.000053 WETH | 0.000000 WETH | 0.000007 WETH | 0.000047 WETH (0.0633 €) | — | 5.81 | 0.193 (n=350) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 67336892 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 229.716392 USDC | 0.076283 USDC | 0.000000 USDC | 0.007888 USDC | 0.068395 USDC (0.0629 €) | — | 2.98 | 0.104 (n=129) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.156327 WETH | 0.000052 WETH | 0.000000 WETH | 0.000005 WETH | 0.000046 WETH (0.0628 €) | — | 2.97 | 0.104 (n=129) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67327062 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 267.054264 USDC | 0.069245 USDC | 0.000000 USDC | 0.014220 USDC | 0.055025 USDC (0.0506 €) | — | 2.06 | 0.158 (n=59) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.16<0.75) |

## Fiabilité et décision
- Observations ghost : 9143 ; taux observé 0.249 ; borne inférieure crédible (0.9) 0.243 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.3% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ✅ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
