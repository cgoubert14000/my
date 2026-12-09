# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-09T19:27:24+00:00 ; durée 33.35 min ; blocs 68260315 → 68270325 (2962 vus)

## Connexion
- Requêtes RPC : 24818 ; erreurs : 28 ; latence p50/p95 : 269.6/935.1 ms
- Rafraîchissements d'état : 2962 ; âge des données au dernier bloc : 4.83 s ; changements de frais LP observés (pools à frais dynamiques) : 2767
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 634 ; cycles déclenchés par événement : 267 ; avance médiane sur le rafraîchissement multicall : 311 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,476.95 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 229 jetons, 10920 routes
- Par DEX : uniswap_v3 113, aerodrome 155, aerodrome_slipstream 78, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3523 (énumérés 234, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 4 → gardés 383 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1508.297193, 'cbBTC': 50913.849502, 'AERO': 0.343392}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,461,057 | 1,476.948703 | 68270326 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,120,710 | 0.029825 | 68270326 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,325,827 | 62.720065 | 68270326 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,210,659 | 0.029750 | 68270326 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,261,140 | 1,478.410221 | 68270326 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,205,093 | 0.000020 | 68270326 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,023,366 | 0.029817 | 68270326 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,605,962 | 1,478.581243 | 68270326 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 206 | 2,598,396 | 1.000007 | 68270326 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,400,528 | 2.963534 | 68270326 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,229,461 | 41,057.489860 | 68270326 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 162 | 1,852,653 | 1,478.740101 | 68270326 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,592,495 | 0.000020 | 68270326 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,376,640 | 1,165,626.529194 | 68270326 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2535 | 1,375,606 | 0.029765 | 68270326 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,362,127 | 0.856809 | 68270326 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,125,172 | 62.840938 | 68270326 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,116,351 | 14.203856 | 68270326 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,090,446 | 0.000000 | 68270326 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 1,074,331 | 0.042483 | 68270326 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,066,684 | 0.000020 | 68270326 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v2 | WETH/USDC | 3000 | 1,049,055 | 1,477.176468 | 68270326 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,042,216 | 89.459068 | 68270326 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 885,714 | 0.005308 | 68270326 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 883,188 | 456.947269 | 68270326 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 827,367 | 15,328.622812 | 68270326 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 814,811 | 4,385.136083 | 68270326 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 766,493 | 32,170,947.380947 | 68270326 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 726,818 | 0.000000 | 68270326 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 724,094 | 0.000020 | 68270326 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 676,324 | 556,089.986599 | 68270326 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 674,759 | 0.012722 | 68270326 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 673,622 | 21,826,415.899655 | 68270326 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 648,842 | 82.793164 | 68270326 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 642,660 | 0.001621 | 68270326 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 637,777 | 0.036804 | 68270326 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 634,891 | 0.105112 | 68270326 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 586,250 | 33.247750 | 68270326 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 499,438 | 1,194.091237 | 68270326 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 499,026 | 0.801173 | 68270326 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | CRV/cbBTC | 3000 | 495,221 | 0.000003 | 68270326 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 491,023 | 4,355,461.261580 | 68270326 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 468,663 | 0.270449 | 68270326 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 461,464 | 1,480.686112 | 68270326 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 446,916 | 0.024919 | 68270326 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 439,698 | 1,478.410221 | 68270326 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | USDC/USDT | 11 | 435,114 | 1.001542 | 68270326 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/AERO | 10000 | 430,071 | 4,360.123410 | 68270326 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4043 | 420,327 | 556,968.370214 | 68270326 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 358,243 | 382.417080 | 68270326 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 348,631 | 1.988013 | 68270326 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 347,046 | 0.000007 | 68270326 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 312,573 | 0.040626 | 68270326 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 303,803 | 1.377805 | 68270326 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 301,353 | 5,875.519656 | 68270326 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/USDT | 100 | 295,378 | 1.001486 | 68270326 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/DEGEN | 3000 | 288,793 | 2,901,092.187633 | 68270326 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2766 | 283,551 | 62.745424 | 68270326 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 281,264 | 0.029820 | 68270326 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/TALNT | 3000 | 256,093 | 31.435430 | 68270326 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 3228 ; routes examinées : 35249760 ; candidats optimisés : 20328 ; net attendu > 0 : 156 ; dernier cycle 289.8 ms
- Rejets (moteur) : {'spread_below_threshold': 34233371, 'liquidity_below_min': 518070, 'negative_expected_net': 20172, 'borrow_bound_too_small': 3680, 'cycle_budget_exhausted': 28}
- Enregistrements de la session : 5043 ; net attendu > 0 : 156 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 5043} ; motifs de rejet : {'below_safety_margin': 156, 'negative_expected_net': 4887, 'p_lower_below_threshold': 156}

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
