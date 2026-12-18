# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-18T13:11:44+00:00 ; durée 18.27 min ; blocs 72040129 → 72045623 (1625 vus)

## Connexion
- Requêtes RPC : 12700 ; erreurs : 0 ; latence p50/p95 : 261.6/1,245.4 ms
- Rafraîchissements d'état : 1625 ; âge des données au dernier bloc : 4.49 s ; changements de frais LP observés (pools à frais dynamiques) : 573
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 2087 ; cycles déclenchés par événement : 813 ; avance médiane sur le rafraîchissement multicall : 201 ms
- Gaz : base fee 0.005126 gwei ; prix ETH (pool le plus profond) : 1,432.94 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 382 pools, 222 jetons, 11540 routes
- Par DEX : uniswap_v3 117 (quarantaine 2), aerodrome 147, aerodrome_slipstream 82, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 126 (rejetés 2) → 531 jetons ; pools candidats 3494 (énumérés 228, par paires 0), mesurés 384, sous le plancher de 10000.0 $ : 2 → gardés 382 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1436.511979, 'cbBTC': 44374.311303, 'AERO': 0.356338}
- Pools en quarantaine : 2 — uniswap_v3:USDC/SUP@0xF39B8a: simulation failed ×5 (model/chain mismatch) — until block 72045538; uniswap_v3:WETH/SUP@0xc4838F: simulation failed ×5 (model/chain mismatch) — until block 72045538

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 67,813,923 | 1,432.941770 | 72045641 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,817,418 | 0.032413 | 72045641 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,564,416 | 53.830698 | 72045641 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,155,997 | 0.032332 | 72045641 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,322,864 | 1,430.512155 | 72045641 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,995,950 | 0.000023 | 72045641 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,776,240 | 0.032426 | 72045641 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,472,532 | 1,430.679542 | 72045641 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,375,597 | 2.817784 | 72045641 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,325,222 | 0.999895 | 72045641 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,158,628 | 41,225.047236 | 72045641 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 193 | 1,748,976 | 1,430.823533 | 72045641 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,562,456 | 0.000023 | 72045641 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,357,241 | 0.869134 | 72045641 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | USDC/VVV | 3000 | 1,328,520 | 0.037459 | 72045641 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | WETH/FAI | 10000 | 1,328,195 | 1,178,692.587205 | 72045641 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,234,236 | 53.823441 | 72045641 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,229,582 | 0.032351 | 72045641 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | USDC/SEND | 3000 | 1,072,931 | 84.410337 | 72045641 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,034,653 | 1,433.538087 | 72045641 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,032,934 | 17.414375 | 72045641 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,003,267 | 0.000000 | 72045641 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 950,701 | 0.000023 | 72045641 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 949,576 | 0.005957 | 72045641 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 862,493 | 446.413626 | 72045641 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | USDC/SAPIEN | 4550 | 786,675 | 23.251788 | 72045641 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 774,017 | 13,809.354220 | 72045641 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 767,248 | 4,034.071460 | 72045641 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 744,822 | 31,991,342.286884 | 72045641 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 719,024 | 0.000000 | 72045641 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 650,328 | 571,693.302656 | 72045641 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 647,136 | 0.000023 | 72045641 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | ELSA/USDC | 100 | 636,159 | 0.105072 | 72045641 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 625,296 | 22,698,546.717344 | 72045641 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 609,986 | 0.034230 | 72045641 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | CRV/cbBTC | 3000 | 590,692 | 0.000003 | 72045641 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | WETH/MORPHO | 3000 | 588,498 | 984.900184 | 72045641 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 587,408 | 101.016625 | 72045641 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | XDP/USDC | 100 | 587,119 | 0.009680 | 72045641 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 577,391 | 0.001642 | 72045641 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | USDC/USDT | 100 | 521,356 | 1.001020 | 72045641 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | TIG/USDC | 10000 | 497,524 | 0.303260 | 72045641 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 485,167 | 0.797843 | 72045641 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 482,720 | 4,250,988.592033 | 72045641 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 469,663 | 0.026678 | 72045641 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 423,855 | 4,037.139255 | 72045641 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 404,152 | 1,430.512155 | 72045641 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4091 | 403,124 | 575,882.645256 | 72045641 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 11 | 372,520 | 1.001106 | 72045641 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 361,256 | 1,433.990804 | 72045641 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 354,362 | 358.741947 | 72045641 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 335,950 | 0.000008 | 72045641 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 331,364 | 2.230876 | 72045641 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 315,617 | 0.041421 | 72045641 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,896 | 1.354762 | 72045641 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 280,286 | 5,964.015829 | 72045641 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 273,761 | 2,951,921.448817 | 72045641 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | DOLA/USDC (stable) | 3000 | 264,115 | 0.755998 | 72045641 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | WETH/VVV | 8409 | 260,242 | 53.829033 | 72045641 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 259,261 | 30.671714 | 72045641 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 2437 ; routes examinées : 28122980 ; candidats optimisés : 21115 ; net attendu > 0 : 36 ; dernier cycle 258.4 ms
- Rejets (moteur) : {'spread_below_threshold': 27213723, 'liquidity_below_min': 582153, 'negative_expected_net': 21079, 'pool_quarantined': 5280, 'borrow_bound_too_small': 2558, 'cycle_budget_exhausted': 44}
- Enregistrements de la session : 16617 ; net attendu > 0 : 36 ; simulés (eth_call de la vraie tx) : 6 (ok 0, échec 6) ; étiquettes ghost N+1 : 3/6 positives
- Décisions : {'REJECTED': 16617} ; motifs de rejet : {'negative_expected_net': 16581, 'p_lower_below_threshold': 34, 'price_impact': 2, 'reliability_not_demonstrated': 2, 'simulation_failed': 6}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 72045238 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.057856 WETH | 0.005383 WETH | 0.000000 WETH | 0.000003 WETH | 0.005380 WETH (7.0983 €) | — | 929.94 | 0.176 (n=58) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.18<0.75) |
| 72045238 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 82.877249 USDC | 7.711372 USDC | 0.000000 USDC | 0.004316 USDC | 7.707056 USDC (7.0905 €) | — | 929.94 | 0.176 (n=58) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 72045238 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.057596 WETH | 0.005361 WETH | 0.000000 WETH | 0.000003 WETH | 0.005358 WETH (7.0686 €) | — | 930.23 | 0.096 (n=54) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.10<0.75) |
| 72045238 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.057631 WETH | 0.005357 WETH | 0.000000 WETH | 0.000003 WETH | 0.005354 WETH (7.0641 €) | — | 929.07 | 0.096 (n=54) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.10<0.75) |
| 72045238 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 82.469250 USDC | 7.675873 USDC | 0.000000 USDC | 0.004316 USDC | 7.671557 USDC (7.0578 €) | — | 930.23 | 0.096 (n=54) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 72045238 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 82.527743 USDC | 7.671750 USDC | 0.000000 USDC | 0.004316 USDC | 7.667434 USDC (7.0540 €) | — | 929.07 | 0.096 (n=54) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 72045238 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.055299 WETH | 0.005139 WETH | 0.000000 WETH | 0.000003 WETH | 0.005136 WETH (6.7759 €) | — | 928.75 | 0.096 (n=54) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 72045238 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 79.179816 USDC | 7.358109 USDC | 0.000000 USDC | 0.004316 USDC | 7.353793 USDC (6.7655 €) | — | 928.75 | 0.096 (n=54) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 72045238 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.054684 WETH | 0.005092 WETH | 0.000000 WETH | 0.000003 WETH | 0.005089 WETH (6.7147 €) | — | 930.70 | 0.176 (n=58) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 72045238 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 78.225400 USDC | 7.284752 USDC | 0.000000 USDC | 0.004316 USDC | 7.280436 USDC (6.6980 €) | — | 930.70 | 0.176 (n=58) | REJECTED | p_lower_below_threshold(0.18<0.75) |
| 72045238 | WETH→[sushiswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.053003 WETH | 0.004932 WETH | 0.000000 WETH | 0.000003 WETH | 0.004929 WETH (6.5031 €) | — | 929.97 | 0.096 (n=54) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 72045238 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[sushiswap_v3]→USDC | 75.580139 USDC | 7.033024 USDC | 0.000000 USDC | 0.004316 USDC | 7.028708 USDC (6.4664 €) | — | 929.97 | 0.096 (n=54) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 72045238 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.039047 WETH | 0.003671 WETH | 0.000000 WETH | 0.000003 WETH | 0.003668 WETH (4.8389 €) | — | 939.31 | 0.096 (n=54) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 72045238 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 55.827157 USDC | 5.248220 USDC | 0.000000 USDC | 0.004316 USDC | 5.243904 USDC (4.8244 €) | — | 939.31 | 0.096 (n=54) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 72045238 | WETH→[uniswap_v2]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.038364 WETH | 0.003603 WETH | 0.000000 WETH | 0.000003 WETH | 0.003601 WETH (4.7504 €) | — | 938.54 | 0.006 (n=1) | REJECTED | reliability_not_demonstrated |
| 72045238 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v2]→USDC | 54.749910 USDC | 5.142340 USDC | 0.000000 USDC | 0.003871 USDC | 5.138469 USDC (4.7274 €) | — | 938.53 | 0.006 (n=1) | REJECTED | reliability_not_demonstrated |
| 72045238 | WETH→[aerodrome]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.037080 WETH | 0.003558 WETH | 0.000000 WETH | 0.000003 WETH | 0.003555 WETH (4.6902 €) | — | 958.74 | 0.009 (n=31) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 72045238 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[aerodrome]→USDC | 52.844712 USDC | 5.070539 USDC | 0.000000 USDC | 0.004118 USDC | 5.066421 USDC (4.6611 €) | — | 958.74 | 0.009 (n=31) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 72045238 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.024128 WETH | 0.002248 WETH | 0.000000 WETH | 0.000003 WETH | 0.002245 WETH (2.9614 €) | — | 930.30 | 0.096 (n=54) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 72045238 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 32.893862 USDC | 3.064420 USDC | 0.000000 USDC | 0.004534 USDC | 3.059886 USDC (2.8151 €) | — | 930.23 | 0.096 (n=54) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 72045238 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.000697 WETH | 0.000064 WETH | 0.000000 WETH | 0.000003 WETH | 0.000061 WETH (0.0800 €) | — | 869.88 | 0.096 (n=54) | REJECTED | price_impact(161bps>150.0), p_lower_below_threshold(0.10<0.75) |
| 72045238 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 0.999999 USDC | 0.091304 USDC | 0.000000 USDC | 0.004316 USDC | 0.086988 USDC (0.0800 €) | — | 869.88 | 0.096 (n=54) | REJECTED | price_impact(161bps>150.0), p_lower_below_threshold(0.10<0.75) |
| 72045218 | WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.011638 WETH | 0.000019 WETH | 0.000000 WETH | 0.000003 WETH | 0.000016 WETH (0.0216 €) | — | 14.04 | 0.140 (n=178) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.14<0.75) |
| 72045218 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC | 16.562578 USDC | 0.027724 USDC | 0.000000 USDC | 0.004316 USDC | 0.023408 USDC (0.0215 €) | — | 14.13 | 0.140 (n=178) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 72045218 | WETH→[uniswap_v3]→SUP→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.011495 WETH | 0.000019 WETH | 0.000000 WETH | 0.000003 WETH | 0.000016 WETH (0.0207 €) | — | 13.66 | 0.193 (n=268) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |

## Fiabilité et décision
- Observations ghost : 9343 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
