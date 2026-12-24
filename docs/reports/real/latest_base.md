# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-24T14:54:03+00:00 ; durée 318.08 min ; blocs 74572882 → 74668298 (18277 vus)

## Connexion
- Requêtes RPC : 183474 ; erreurs : 20 ; latence p50/p95 : 554.4/1,539.7 ms
- Rafraîchissements d'état : 18277 ; âge des données au dernier bloc : 7.65 s ; changements de frais LP observés (pools à frais dynamiques) : 9065
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 10812 ; cycles déclenchés par événement : 4645 ; avance médiane sur le rafraîchissement multicall : 359 ms
- Gaz : base fee 0.007142 gwei ; prix ETH (pool le plus profond) : 1,575.21 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 377 pools, 221 jetons, 11362 routes
- Par DEX : uniswap_v3 116, aerodrome 147, aerodrome_slipstream 78, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3470 (énumérés 224, par paires 0), mesurés 379, sous le plancher de 10000.0 $ : 2 → gardés 377 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1567.997093, 'cbBTC': 48170.286458, 'AERO': 0.392228}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,289,584 | 1,575.207575 | 74668321 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 25,265,332 | 0.032204 | 74668321 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,781,977 | 46.280547 | 74668321 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,620,526 | 0.032284 | 74668321 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,937,354 | 1,575.788145 | 74668321 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,881,208 | 0.000020 | 74668321 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,757,204 | 1,575.265563 | 74668321 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,657,936 | 0.032194 | 74668321 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,573,149 | 0.999499 | 74668321 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,429,839 | 2.537646 | 74668321 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,245,965 | 46,012.727496 | 74668321 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 286 | 1,868,936 | 1,575.541524 | 74668321 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,752,549 | 0.000020 | 74668321 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,357,235 | 0.865212 | 74668321 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,347,296 | 46.373614 | 74668321 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,346,397 | 0.029397 | 74668321 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2550 | 1,338,463 | 0.032268 | 74668321 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,327,184 | 1,426,528.457371 | 74668321 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,122,376 | 14.032318 | 74668321 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,084,735 | 1,574.264593 | 74668321 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,065,472 | 0.000000 | 74668321 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,060,971 | 86.324103 | 74668321 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 998,475 | 0.005591 | 74668321 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 993,483 | 0.000020 | 74668321 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 934,401 | 468.271669 | 74668321 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | DRB/WETH | 10000 | 903,665 | 0.000000 | 74668321 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/AERO | 3000 | 855,961 | 3,994.507593 | 74668321 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 839,405 | 14,545.079082 | 74668321 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 827,367 | 30,970,255.796194 | 74668321 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4520 | 810,248 | 22.458139 | 74668321 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 721,488 | 0.000020 | 74668321 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 710,330 | 582,604.494848 | 74668321 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 690,918 | 22,378,547.012645 | 74668321 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 687,591 | 0.013173 | 74668321 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 643,277 | 1,046.589472 | 74668321 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 640,171 | 0.036965 | 74668321 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 639,333 | 0.001644 | 74668321 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | TIG/USDC | 10000 | 594,167 | 0.431462 | 74668321 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | USDC/NOCK | 3000 | 593,074 | 99.095749 | 74668321 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | CRV/cbBTC | 3000 | 585,350 | 0.000003 | 74668321 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| pancakeswap_v3 | ELSA/USDC | 100 | 575,314 | 0.087002 | 74668321 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 534,463 | 4,197,617.690245 | 74668321 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 533,288 | 0.797874 | 74668321 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | USDC/USDT | 100 | 515,707 | 1.000871 | 74668321 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 467,033 | 0.026407 | 74668321 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 466,292 | 3,974.825387 | 74668321 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 439,116 | 579,157.564397 | 74668321 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 428,897 | 1,575.780461 | 74668321 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 410,804 | 349.877259 | 74668321 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 11 | 385,561 | 1.000801 | 74668321 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| uniswap_v3 | WETH/cbZEC | 10000 | 381,727 | 2.051171 | 74668321 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | WETH/USDC | 3000 | 373,733 | 1,575.564049 | 74668321 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 364,401 | 0.000008 | 74668321 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 343,046 | 0.332851 | 74668321 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | AWE/USDC | 3000 | 318,056 | 0.042064 | 74668321 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 293,189 | 1.361146 | 74668321 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 292,570 | 5,990.887088 | 74668321 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 292,318 | 3,256,912.921641 | 74668321 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 286,215 | 0.032198 | 74668321 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | EURC/USDC | 500 | 274,867 | 1.070521 | 74668321 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |

## Recherche d'opportunités
- Cycles : 22921 ; routes examinées : 260428402 ; candidats optimisés : 179543 ; net attendu > 0 : 23 ; dernier cycle 1200.3 ms
- Rejets (moteur) : {'spread_below_threshold': 252236125, 'liquidity_below_min': 5043525, 'negative_expected_net': 179520, 'borrow_bound_too_small': 32094, 'cycle_budget_exhausted': 1101}
- Enregistrements de la session : 38812 ; net attendu > 0 : 23 ; simulés (eth_call de la vraie tx) : 3 (ok 0, échec 3) ; étiquettes ghost N+1 : 0/3 positives
- Décisions : {'REJECTED': 38812} ; motifs de rejet : {'below_safety_margin': 13, 'negative_expected_net': 38789, 'p_lower_below_threshold': 23, 'price_impact': 10, 'simulation_failed': 3}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 74581414 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 121.415664 USDC | 0.025580 USDC | 0.000000 USDC | 0.003537 USDC | 0.022043 USDC (0.0203 €) | — | 1.82 | 0.103 (n=139) | REJECTED | below_safety_margin(22043<24283), p_lower_below_threshold(0.10<0.75) |
| 74581414 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.077585 WETH | 0.000016 WETH | 0.000000 WETH | 0.000002 WETH | 0.000014 WETH (0.0203 €) | — | 1.81 | 0.103 (n=139) | REJECTED | below_safety_margin(14021313780571<15517084270062), p_lower_below_threshold(0.10<0.75) |
| 74581414 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 117.069661 USDC | 0.018701 USDC | 0.000000 USDC | 0.003537 USDC | 0.015164 USDC (0.0140 €) | — | 1.30 | 0.129 (n=413) | REJECTED | below_safety_margin(15164<23413), p_lower_below_threshold(0.13<0.75) |
| 74581414 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.074823 WETH | 0.000012 WETH | 0.000000 WETH | 0.000002 WETH | 0.000010 WETH (0.0139 €) | — | 1.29 | 0.129 (n=413) | REJECTED | below_safety_margin(9645148947168<14964605028224), p_lower_below_threshold(0.13<0.75) |
| 74581414 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000739 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0053 €) | — | 1.62 | 0.296 (n=1786) | REJECTED | below_safety_margin(12<14), p_lower_below_threshold(0.30<0.75) |
| 74581414 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 38.096313 USDC | 0.010464 USDC | 0.000000 USDC | 0.004732 USDC | 0.005732 USDC (0.0053 €) | — | 1.50 | 0.296 (n=1786) | REJECTED | below_safety_margin(5732<7619), p_lower_below_threshold(0.30<0.75) |
| 74581414 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.023627 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0052 €) | — | 1.51 | 0.296 (n=1786) | REJECTED | below_safety_margin(3570093680788<4725381498786), p_lower_below_threshold(0.30<0.75) |
| 74581414 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001546 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0049 €) | — | 0.71 | 0.296 (n=1786) | REJECTED | below_safety_margin(11<30), p_lower_below_threshold(0.30<0.75) |
| 74581414 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 76.736469 USDC | 0.009778 USDC | 0.000000 USDC | 0.004732 USDC | 0.005046 USDC (0.0046 €) | — | 0.66 | 0.296 (n=1786) | REJECTED | below_safety_margin(5046<15347), p_lower_below_threshold(0.30<0.75) |
| 74581414 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.047994 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0046 €) | — | 0.66 | 0.296 (n=1786) | REJECTED | below_safety_margin(3172870706508<9598702373983), p_lower_below_threshold(0.30<0.75) |
| 74581414 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001077 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0035 €) | — | 0.74 | 0.296 (n=1786) | REJECTED | below_safety_margin(8<21), p_lower_below_threshold(0.30<0.75) |
| 74581414 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.033658 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0033 €) | — | 0.67 | 0.296 (n=1786) | REJECTED | below_safety_margin(2267852633751<6731694428731), p_lower_below_threshold(0.30<0.75) |
| 74581414 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 52.866348 USDC | 0.008291 USDC | 0.000000 USDC | 0.004732 USDC | 0.003559 USDC (0.0033 €) | — | 0.67 | 0.296 (n=1786) | REJECTED | below_safety_margin(3559<10573), p_lower_below_threshold(0.30<0.75) |
| 74635314 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000021 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0022 €) | — | 24.33 | 0.012 (n=66) | REJECTED | price_impact(208bps>150.0), p_lower_below_threshold(0.01<0.75) |
| 74635314 | USDC→[aerodrome]→fBOMB→[aerodrome]→cbBTC→[pancakeswap_v3]→USDC | 0.999999 USDC | 0.002855 USDC | 0.000000 USDC | 0.000729 USDC | 0.002126 USDC (0.0020 €) | — | 21.26 | 0.012 (n=66) | REJECTED | price_impact(208bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.01<0.75) |
| 74635314 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000021 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0018 €) | — | 19.46 | 0.041 (n=52) | REJECTED | price_impact(212bps>150.0), p_lower_below_threshold(0.04<0.75) |
| 74635314 | cbBTC→[uniswap_v3]→USDC→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000021 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0018 €) | — | 19.46 | 0.089 (n=239) | REJECTED | price_impact(211bps>150.0), p_lower_below_threshold(0.09<0.75) |
| 74635314 | USDC→[aerodrome]→fBOMB→[aerodrome]→cbBTC→[pancakeswap_v3]→USDC | 0.999999 USDC | 0.002251 USDC | 0.000000 USDC | 0.000729 USDC | 0.001522 USDC (0.0014 €) | — | 15.22 | 0.041 (n=52) | REJECTED | price_impact(213bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.04<0.75) |
| 74635314 | USDC→[aerodrome]→fBOMB→[aerodrome]→cbBTC→[uniswap_v3]→USDC | 0.999999 USDC | 0.002242 USDC | 0.000000 USDC | 0.000729 USDC | 0.001513 USDC (0.0014 €) | — | 15.13 | 0.089 (n=239) | REJECTED | price_impact(213bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.09<0.75) |
| 74635314 | cbBTC→[aerodrome_slipstream]→USDC→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000021 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0013 €) | — | 14.60 | 0.089 (n=239) | REJECTED | price_impact(215bps>150.0), p_lower_below_threshold(0.09<0.75) |
| 74635314 | cbBTC→[aerodrome_slipstream]→USDC→[aerodrome]→fBOMB→[aerodrome]→cbBTC | 0.000021 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0013 €) | — | 14.60 | 0.089 (n=239) | REJECTED | price_impact(208bps>150.0), p_lower_below_threshold(0.09<0.75) |
| 74635314 | USDC→[aerodrome]→fBOMB→[aerodrome]→cbBTC→[aerodrome_slipstream]→USDC | 0.999999 USDC | 0.002162 USDC | 0.000000 USDC | 0.000729 USDC | 0.001433 USDC (0.0013 €) | — | 14.33 | 0.089 (n=239) | REJECTED | price_impact(213bps>150.0), p_lower_below_threshold(0.09<0.75) |
| 74635314 | USDC→[aerodrome]→fBOMB→[aerodrome]→cbBTC→[aerodrome_slipstream]→USDC | 0.999999 USDC | 0.001863 USDC | 0.000000 USDC | 0.000729 USDC | 0.001134 USDC (0.0010 €) | — | 11.34 | 0.089 (n=239) | REJECTED | price_impact(209bps>150.0), p_lower_below_threshold(0.09<0.75) |

## Fiabilité et décision
- Observations ghost : 9427 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
