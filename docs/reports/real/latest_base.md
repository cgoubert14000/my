# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-07T19:45:55+00:00 ; durée 286.94 min ; blocs 67325799 → 67411849 (27235 vus)

## Connexion
- Requêtes RPC : 233948 ; erreurs : 75 ; latence p50/p95 : 134.5/1,022.5 ms
- Rafraîchissements d'état : 27235 ; âge des données au dernier bloc : 5.84 s ; changements de frais LP observés (pools à frais dynamiques) : 16593
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 18513 ; cycles déclenchés par événement : 4325 ; avance médiane sur le rafraîchissement multicall : 150 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,456.57 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 230 jetons, 11526 routes
- Par DEX : uniswap_v3 111, aerodrome 155, aerodrome_slipstream 81, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3534 (énumérés 235, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1451.28893, 'cbBTC': 46527.731562, 'AERO': 0.319484}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,740,722 | 1,456.571720 | 67411850 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,171,227 | 0.030553 | 67411850 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,813,768 | 0.030628 | 67411850 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,446,609 | 58.864523 | 67411850 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,358,825 | 0.000021 | 67411850 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,220,986 | 1,457.419551 | 67411850 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,980,653 | 0.030541 | 67411850 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,511,744 | 0.997416 | 67411850 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,492,830 | 1,456.968093 | 67411851 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,368,637 | 3.119628 | 67411850 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,158,069 | 42,620.028346 | 67411850 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 123 | 1,855,727 | 1,457.015522 | 67411850 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,423,357 | 0.000021 | 67411850 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,778 | 0.853279 | 67411850 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,357,938 | 1,165,126.146431 | 67411850 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,346,720 | 0.030614 | 67411850 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,121,366 | 14.042724 | 67411850 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,104,130 | 58.601756 | 67411850 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,098,481 | 0.000000 | 67411850 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 1,097,909 | 0.040413 | 67411850 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,041,395 | 1,456.253260 | 67411850 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,035,121 | 90.689522 | 67411850 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 484 | 1,033,549 | 0.000021 | 67411850 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 916,605 | 0.005561 | 67411850 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 879,408 | 435.840798 | 67411850 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 820,355 | 14,261.167155 | 67411850 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 782,341 | 4,536.739243 | 67411850 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 764,417 | 31,126,578.513807 | 67411850 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 717,358 | 0.014394 | 67411850 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 707,952 | 0.000021 | 67411850 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 694,843 | 495,705.540860 | 67411850 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 685,360 | 0.000000 | 67411850 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome | USDC/NOCK | 3000 | 652,987 | 81.745343 | 67411850 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/TOSHI | 10000 | 651,049 | 22,583,842.157203 | 67411850 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 651,047 | 0.110605 | 67411850 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 622,992 | 0.001644 | 67411850 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 605,678 | 0.033879 | 67411850 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4550 | 570,291 | 34.146688 | 67411850 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | TIG/USDC | 10000 | 500,803 | 0.308617 | 67411850 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 498,061 | 1,145.160249 | 67411850 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 492,908 | 0.802267 | 67411850 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 479,188 | 4,443,952.271444 | 67411850 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 473,373 | 1,460.825457 | 67411850 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 440,000 | 497,173.682455 | 67411850 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 431,054 | 1,457.372142 | 67411850 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | FLOCK/USDC | 3000 | 429,365 | 0.023471 | 67411850 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 426,257 | 4,517.834658 | 67411850 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 361,830 | 372.016304 | 67411850 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 340,280 | 1.995495 | 67411850 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 330,385 | 0.000007 | 67411850 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | USDC/MAI (stable) | 3000 | 327,317 | 1.366865 | 67411850 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 309,119 | 0.039733 | 67411850 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 303,236 | 5,643.763589 | 67411850 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/USDT | 100 | 299,983 | 1.002836 | 67411850 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome_slipstream | WETH/VVV | 2703 | 288,793 | 58.866818 | 67411850 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/DEGEN | 3000 | 288,768 | 2,820,549.382014 | 67411850 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 256,308 | 31.382620 | 67411850 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,916 | 0.002846 | 67411850 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67411850 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/ADS | 3000 | 236,299 | 5,231.625948 | 67411850 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |

## Recherche d'opportunités
- Cycles : 31558 ; routes examinées : 363737508 ; candidats optimisés : 924361 ; net attendu > 0 : 626 ; dernier cycle 358.1 ms
- Rejets (moteur) : {'spread_below_threshold': 351723984, 'liquidity_below_min': 6995350, 'negative_expected_net': 923735, 'unquotable': 694182, 'borrow_bound_too_small': 57286, 'cycle_budget_exhausted': 26201}
- Enregistrements de la session : 606776 ; net attendu > 0 : 626 ; simulés (eth_call de la vraie tx) : 51 (ok 33, échec 18) ; étiquettes ghost N+1 : 19/44 positives
- Décisions : {'REJECTED': 606776} ; motifs de rejet : {'below_safety_margin': 461, 'negative_expected_net': 606150, 'p_lower_below_threshold': 611, 'reliability_not_demonstrated': 15, 'sim_below_estimate': 4, 'simulation_failed': 18, 'stale_data': 30}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67385889 | USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC→[uniswap_v3]→USDC | 446.599178 USDC | 0.299485 USDC | 0.000000 USDC | 0.004251 USDC | 0.295234 USDC (0.2716 €) | — | 6.61 | 0.195 (n=351) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |
| 67385889 | cbBTC→[uniswap_v3]→USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC | 0.008970 cbBTC | 0.000006 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000006 cbBTC (0.2710 €) | — | 6.84 | 0.195 (n=351) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |
| 67336892 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 735.999676 USDC | 0.288996 USDC | 0.000000 USDC | 0.007888 USDC | 0.281108 USDC (0.2586 €) | — | 3.82 | 0.094 (n=125) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.500916 WETH | 0.000196 WETH | 0.000000 WETH | 0.000005 WETH | 0.000191 WETH (0.2581 €) | 0.000191 WETH | 3.81 | 0.094 (n=125) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 67385889 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC | 0.005014 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000003 cbBTC (0.1257 €) | — | 5.68 | 0.328 (n=257) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 67336892 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 325.219745 USDC | 0.129443 USDC | 0.000000 USDC | 0.008412 USDC | 0.121031 USDC (0.1113 €) | — | 3.72 | 0.080 (n=525) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.221830 WETH | 0.000088 WETH | 0.000000 WETH | 0.000006 WETH | 0.000082 WETH (0.1111 €) | 0.000082 WETH | 3.71 | 0.080 (n=525) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 67336892 | USDC→[aerodrome]→AERO→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 304.096481 USDC | 0.129389 USDC | 0.000000 USDC | 0.010065 USDC | 0.119324 USDC (0.1098 €) | — | 3.92 | 0.193 (n=350) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[aerodrome]→AERO→[uniswap_v3]→WETH | 0.206839 WETH | 0.000088 WETH | 0.000000 WETH | 0.000007 WETH | 0.000081 WETH (0.1095 €) | 0.000081 WETH | 3.92 | 0.193 (n=350) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 67336892 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 242.868327 USDC | 0.103683 USDC | 0.000000 USDC | 0.007888 USDC | 0.095795 USDC (0.0881 €) | — | 3.94 | 0.094 (n=125) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.165624 WETH | 0.000070 WETH | 0.000000 WETH | 0.000005 WETH | 0.000065 WETH (0.0879 €) | — | 3.93 | 0.094 (n=125) | REJECTED | p_lower_below_threshold(0.09<0.75) |
| 67388419 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 224.760979 USDC | 0.097935 USDC | 0.000000 USDC | 0.003325 USDC | 0.094610 USDC (0.0870 €) | — | 4.21 | 0.100 (n=126) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67388419 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.152717 WETH | 0.000066 WETH | 0.000000 WETH | 0.000002 WETH | 0.000064 WETH (0.0869 €) | 0.000064 WETH | 4.20 | 0.100 (n=126) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67336892 | USDC→[uniswap_v2]→WETH→[uniswap_v3]→USDC | 223.112072 USDC | 0.100172 USDC | 0.000000 USDC | 0.006817 USDC | 0.093355 USDC (0.0859 €) | — | 4.18 | 0.002 (n=5) | REJECTED | reliability_not_demonstrated |
| 67336892 | WETH→[uniswap_v3]→USDC→[uniswap_v2]→WETH | 0.151934 WETH | 0.000068 WETH | 0.000000 WETH | 0.000005 WETH | 0.000063 WETH (0.0857 €) | — | 4.18 | 0.002 (n=5) | REJECTED | reliability_not_demonstrated |
| 67388419 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 230.616679 USDC | 0.094302 USDC | 0.000000 USDC | 0.003325 USDC | 0.090977 USDC (0.0837 €) | — | 3.94 | 0.081 (n=529) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 67388419 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.155974 WETH | 0.000064 WETH | 0.000000 WETH | 0.000002 WETH | 0.000062 WETH (0.0835 €) | 0.000062 WETH | 3.96 | 0.081 (n=529) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 67327492 | USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC→[uniswap_v3]→USDC | 265.575758 USDC | 0.104928 USDC | 0.000000 USDC | 0.015615 USDC | 0.089313 USDC (0.0822 €) | — | 3.36 | 0.194 (n=348) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |
| 67327492 | cbBTC→[uniswap_v3]→USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC | 0.005310 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0816 €) | — | 3.54 | 0.194 (n=348) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |
| 67336892 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 152.958858 USDC | 0.094372 USDC | 0.000000 USDC | 0.011065 USDC | 0.083307 USDC (0.0766 €) | — | 5.45 | 0.355 (n=673) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.103999 WETH | 0.000064 WETH | 0.000000 WETH | 0.000008 WETH | 0.000057 WETH (0.0765 €) | — | 5.44 | 0.355 (n=673) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 67327063 | USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 220.564606 USDC | 0.096261 USDC | 0.000000 USDC | 0.013649 USDC | 0.082612 USDC (0.0760 €) | 0.012418 USDC | 3.75 | 0.331 (n=255) | REJECTED | sim_below_estimate(26067<96261), p_lower_below_threshold(0.33<0.75) |
| 67327063 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome]→AERO→[aerodrome_slipstream]→cbBTC | 0.004423 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0754 €) | 0.000000 cbBTC | 3.96 | 0.331 (n=255) | REJECTED | sim_below_estimate(64<204), p_lower_below_threshold(0.33<0.75) |
| 67336892 | USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 145.059392 USDC | 0.084886 USDC | 0.000000 USDC | 0.011065 USDC | 0.073821 USDC (0.0679 €) | — | 5.09 | 0.355 (n=673) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 67336892 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH | 0.098849 WETH | 0.000058 WETH | 0.000000 WETH | 0.000008 WETH | 0.000050 WETH (0.0677 €) | — | 5.07 | 0.355 (n=673) | REJECTED | p_lower_below_threshold(0.36<0.75) |

## Fiabilité et décision
- Observations ghost : 9161 ; taux observé 0.249 ; borne inférieure crédible (0.9) 0.243 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.3% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ✅ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
