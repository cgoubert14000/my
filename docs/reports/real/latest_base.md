# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-09T20:22:07+00:00 ; durée 88.07 min ; blocs 68260315 → 68286743 (7868 vus)

## Connexion
- Requêtes RPC : 64644 ; erreurs : 80 ; latence p50/p95 : 210.7/920.5 ms
- Rafraîchissements d'état : 7868 ; âge des données au dernier bloc : 3.49 s ; changements de frais LP observés (pools à frais dynamiques) : 6408
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 4935 ; cycles déclenchés par événement : 1602 ; avance médiane sur le rafraîchissement multicall : 262 ms
- Gaz : base fee 0.005187 gwei ; prix ETH (pool le plus profond) : 1,476.76 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 229 jetons, 10920 routes
- Par DEX : uniswap_v3 113, aerodrome 155, aerodrome_slipstream 78, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3523 (énumérés 234, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 4 → gardés 383 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1508.297193, 'cbBTC': 50913.849502, 'AERO': 0.343392}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,640,840 | 1,476.758535 | 68286743 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,097,441 | 0.029918 | 68286743 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,343,097 | 62.362939 | 68286743 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,200,793 | 0.029870 | 68286743 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,267,712 | 1,477.780725 | 68286743 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,201,649 | 0.000020 | 68286743 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,019,130 | 0.029924 | 68286743 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,605,888 | 1,477.223183 | 68286743 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,590,023 | 1.000007 | 68286743 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,392,146 | 2.984340 | 68286743 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,234,115 | 40,876.082508 | 68286743 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 464 | 1,853,272 | 1,476.659807 | 68286743 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,591,232 | 0.000020 | 68286743 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,376,463 | 1,165,626.529194 | 68286743 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,373,829 | 0.029877 | 68286743 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,357,734 | 0.856761 | 68286743 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,127,685 | 62.645380 | 68286743 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,110,392 | 14.396516 | 68286743 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,090,375 | 0.000000 | 68286743 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 1,077,412 | 0.042286 | 68286743 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,063,715 | 0.000020 | 68286743 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v2 | WETH/USDC | 3000 | 1,049,002 | 1,477.229860 | 68286743 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,042,202 | 89.461381 | 68286743 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 886,221 | 0.005312 | 68286743 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 882,743 | 457.726193 | 68286743 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 825,200 | 15,293.423845 | 68286743 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 810,512 | 4,420.388332 | 68286743 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 766,065 | 32,210,512.790785 | 68286743 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 747,054 | 0.000000 | 68286743 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 721,994 | 0.000020 | 68286743 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 677,485 | 0.012821 | 68286743 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 676,237 | 556,089.986599 | 68286743 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 672,305 | 21,895,692.986628 | 68286743 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 650,730 | 82.313424 | 68286743 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 640,657 | 0.001622 | 68286743 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 637,342 | 0.036762 | 68286743 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 633,959 | 0.104811 | 68286743 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4770 | 589,854 | 32.989702 | 68286743 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 498,962 | 0.801173 | 68286743 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | WETH/MORPHO | 3000 | 495,582 | 1,204.631534 | 68286743 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | CRV/cbBTC | 3000 | 493,609 | 0.000003 | 68286743 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 488,569 | 4,397,765.407353 | 68286743 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 468,662 | 0.270449 | 68286743 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 461,433 | 1,477.752328 | 68286743 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 445,587 | 0.024811 | 68286743 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 439,460 | 1,477.485868 | 68286743 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | USDC/USDT | 11 | 435,213 | 1.001433 | 68286743 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/AERO | 10000 | 428,542 | 4,388.667423 | 68286743 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 420,275 | 556,507.068362 | 68286743 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 357,600 | 382.416718 | 68286743 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 345,966 | 2.010854 | 68286743 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 345,119 | 0.000007 | 68286743 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 311,136 | 0.040254 | 68286743 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 303,803 | 1.377805 | 68286743 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 301,314 | 5,875.519656 | 68286743 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/USDT | 100 | 295,392 | 1.001368 | 68286743 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/DEGEN | 3000 | 288,379 | 2,908,899.331148 | 68286743 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2721 | 284,207 | 62.410818 | 68286743 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 281,290 | 0.029916 | 68286743 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/TALNT | 3000 | 256,139 | 31.424028 | 68286743 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 9469 ; routes examinées : 103401480 ; candidats optimisés : 44269 ; net attendu > 0 : 165 ; dernier cycle 244.1 ms
- Rejets (moteur) : {'spread_below_threshold': 100413757, 'liquidity_below_min': 1744839, 'negative_expected_net': 44104, 'borrow_bound_too_small': 10026, 'cycle_budget_exhausted': 338}
- Enregistrements de la session : 7785 ; net attendu > 0 : 165 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 7785} ; motifs de rejet : {'below_safety_margin': 165, 'negative_expected_net': 7620, 'p_lower_below_threshold': 165}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 68263628 | cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.004613 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0181 €) | — | 0.85 | 0.293 (n=1767) | REJECTED | below_safety_margin(39<92), p_lower_below_threshold(0.29<0.75) |
| 68263629 | cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.004613 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0181 €) | — | 0.85 | 0.293 (n=1767) | REJECTED | below_safety_margin(39<92), p_lower_below_threshold(0.29<0.75) |
| 68263628 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.158596 WETH | 0.000017 WETH | 0.000000 WETH | 0.000004 WETH | 0.000013 WETH (0.0180 €) | — | 0.82 | 0.293 (n=1767) | REJECTED | below_safety_margin(13055814852717<31719270215739), p_lower_below_threshold(0.29<0.75) |
| 68263629 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.158596 WETH | 0.000017 WETH | 0.000000 WETH | 0.000004 WETH | 0.000013 WETH (0.0180 €) | — | 0.82 | 0.293 (n=1767) | REJECTED | below_safety_margin(13055814852717<31719270215739), p_lower_below_threshold(0.29<0.75) |
| 68263628 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 228.874814 USDC | 0.025130 USDC | 0.000000 USDC | 0.005731 USDC | 0.019399 USDC (0.0178 €) | — | 0.85 | 0.293 (n=1767) | REJECTED | below_safety_margin(19399<45774), p_lower_below_threshold(0.29<0.75) |
| 68263629 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 228.874814 USDC | 0.025130 USDC | 0.000000 USDC | 0.005731 USDC | 0.019399 USDC (0.0178 €) | — | 0.85 | 0.293 (n=1767) | REJECTED | below_safety_margin(19399<45774), p_lower_below_threshold(0.29<0.75) |
| 68260660 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→USDC | 88.791151 USDC | 0.017961 USDC | 0.000000 USDC | 0.003414 USDC | 0.014547 USDC (0.0134 €) | — | 1.64 | 0.126 (n=406) | REJECTED | below_safety_margin(14547<17758), p_lower_below_threshold(0.13<0.75) |
| 68260660 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→USDC | 88.791151 USDC | 0.017961 USDC | 0.000000 USDC | 0.003414 USDC | 0.014547 USDC (0.0134 €) | — | 1.64 | 0.126 (n=406) | REJECTED | below_safety_margin(14547<17758), p_lower_below_threshold(0.13<0.75) |
| 68260660 | WETH→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH | 0.058636 WETH | 0.000012 WETH | 0.000000 WETH | 0.000002 WETH | 0.000010 WETH (0.0133 €) | — | 1.64 | 0.126 (n=406) | REJECTED | below_safety_margin(9605735795303<11727166856178), p_lower_below_threshold(0.13<0.75) |
| 68260660 | WETH→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH | 0.058636 WETH | 0.000012 WETH | 0.000000 WETH | 0.000002 WETH | 0.000010 WETH (0.0133 €) | — | 1.64 | 0.126 (n=406) | REJECTED | below_safety_margin(9605735795303<11727166856178), p_lower_below_threshold(0.13<0.75) |
| 68263627 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002050 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0102 €) | — | 1.07 | 0.148 (n=63) | REJECTED | below_safety_margin(22<40), p_lower_below_threshold(0.15<0.75) |
| 68263628 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002050 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0102 €) | — | 1.07 | 0.148 (n=63) | REJECTED | below_safety_margin(22<40), p_lower_below_threshold(0.15<0.75) |
| 68263629 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002050 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0102 €) | — | 1.07 | 0.148 (n=63) | REJECTED | below_safety_margin(22<40), p_lower_below_threshold(0.15<0.75) |
| 68260660 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 61.714723 USDC | 0.015561 USDC | 0.000000 USDC | 0.004566 USDC | 0.010995 USDC (0.0101 €) | — | 1.78 | 0.293 (n=1767) | REJECTED | below_safety_margin(10995<12342), p_lower_below_threshold(0.29<0.75) |
| 68260660 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 61.714723 USDC | 0.015561 USDC | 0.000000 USDC | 0.004566 USDC | 0.010995 USDC (0.0101 €) | — | 1.78 | 0.293 (n=1767) | REJECTED | below_safety_margin(10995<12342), p_lower_below_threshold(0.29<0.75) |
| 68263627 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.074542 WETH | 0.000011 WETH | 0.000000 WETH | 0.000004 WETH | 0.000007 WETH (0.0101 €) | — | 0.98 | 0.148 (n=63) | REJECTED | below_safety_margin(7309961505592<14908346004050), p_lower_below_threshold(0.15<0.75) |
| 68260660 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.040636 WETH | 0.000010 WETH | 0.000000 WETH | 0.000003 WETH | 0.000007 WETH (0.0101 €) | — | 1.79 | 0.293 (n=1767) | REJECTED | below_safety_margin(7256154707330<8127233831310), p_lower_below_threshold(0.29<0.75) |
| 68260660 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.040636 WETH | 0.000010 WETH | 0.000000 WETH | 0.000003 WETH | 0.000007 WETH (0.0101 €) | — | 1.79 | 0.293 (n=1767) | REJECTED | below_safety_margin(7256154707330<8127233831310), p_lower_below_threshold(0.29<0.75) |
| 68263628 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.074542 WETH | 0.000011 WETH | 0.000000 WETH | 0.000004 WETH | 0.000007 WETH (0.0101 €) | — | 0.98 | 0.148 (n=63) | REJECTED | below_safety_margin(7307700880361<14908346004050), p_lower_below_threshold(0.15<0.75) |
| 68263629 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.074542 WETH | 0.000011 WETH | 0.000000 WETH | 0.000004 WETH | 0.000007 WETH (0.0101 €) | — | 0.98 | 0.148 (n=63) | REJECTED | below_safety_margin(7307700880361<14908346004050), p_lower_below_threshold(0.15<0.75) |
| 68263627 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 103.179046 USDC | 0.016661 USDC | 0.000000 USDC | 0.005728 USDC | 0.010933 USDC (0.0101 €) | — | 1.06 | 0.148 (n=63) | REJECTED | below_safety_margin(10933<20635), p_lower_below_threshold(0.15<0.75) |
| 68263628 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 103.179046 USDC | 0.016661 USDC | 0.000000 USDC | 0.005731 USDC | 0.010930 USDC (0.0101 €) | — | 1.06 | 0.148 (n=63) | REJECTED | below_safety_margin(10930<20635), p_lower_below_threshold(0.15<0.75) |
| 68263629 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 103.179046 USDC | 0.016661 USDC | 0.000000 USDC | 0.005731 USDC | 0.010930 USDC (0.0101 €) | — | 1.06 | 0.148 (n=63) | REJECTED | below_safety_margin(10930<20635), p_lower_below_threshold(0.15<0.75) |
| 68263628 | cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.004247 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0088 €) | — | 0.45 | 0.293 (n=1767) | REJECTED | below_safety_margin(19<84), p_lower_below_threshold(0.29<0.75) |
| 68263629 | cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.004247 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0088 €) | — | 0.45 | 0.293 (n=1767) | REJECTED | below_safety_margin(19<84), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9219 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
