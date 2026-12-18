# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-18T15:40:53+00:00 ; durée 167.41 min ; blocs 72040129 → 72090351 (14784 vus)

## Connexion
- Requêtes RPC : 122447 ; erreurs : 0 ; latence p50/p95 : 334.9/1,255.2 ms
- Rafraîchissements d'état : 14784 ; âge des données au dernier bloc : 7.77 s ; changements de frais LP observés (pools à frais dynamiques) : 8257
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 9711 ; cycles déclenchés par événement : 3182 ; avance médiane sur le rafraîchissement multicall : 207 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,471.33 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 382 pools, 222 jetons, 11540 routes
- Par DEX : uniswap_v3 117, aerodrome 147, aerodrome_slipstream 82, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 126 (rejetés 2) → 531 jetons ; pools candidats 3494 (énumérés 228, par paires 0), mesurés 384, sous le plancher de 10000.0 $ : 2 → gardés 382 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1436.511979, 'cbBTC': 44374.311303, 'AERO': 0.356338}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,372,679 | 1,471.328884 | 72090372 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,925,602 | 0.032790 | 72090372 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,756,819 | 53.567333 | 72090372 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,151,572 | 0.032709 | 72090372 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,424,480 | 1,468.548986 | 72090372 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,084,576 | 0.000022 | 72090372 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,810,579 | 0.032788 | 72090372 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,527,139 | 1,468.609299 | 72090372 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,372,201 | 2.825859 | 72090372 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,360,014 | 0.999952 | 72090372 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,213,886 | 41,320.814725 | 72090372 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 247 | 1,791,309 | 1,468.747782 | 72090372 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,615,520 | 0.000022 | 72090372 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,833 | 0.869789 | 72090372 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,356,959 | 1,190,566.351945 | 72090372 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,338,288 | 0.036512 | 72090372 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,262,629 | 53.507461 | 72090372 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2580 | 1,252,095 | 0.032721 | 72090372 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | USDC/SEND | 3000 | 1,072,697 | 84.447289 | 72090372 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,048,447 | 1,471.303033 | 72090372 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,035,622 | 17.291400 | 72090372 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,031,960 | 0.000000 | 72090372 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 963,370 | 0.000022 | 72090372 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 958,317 | 0.005834 | 72090372 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 881,631 | 455.687568 | 72090372 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | USDC/SAPIEN | 4510 | 799,244 | 22.740161 | 72090372 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 782,933 | 13,925.506163 | 72090372 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 773,113 | 4,146.706537 | 72090372 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 763,592 | 32,132,258.783239 | 72090372 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 734,062 | 0.000000 | 72090372 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 664,544 | 579,863.048986 | 72090372 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 656,173 | 0.000022 | 72090372 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | ELSA/USDC | 100 | 636,236 | 0.105093 | 72090372 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 635,368 | 23,110,869.097189 | 72090372 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 612,018 | 0.034409 | 72090372 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/MORPHO | 3000 | 601,794 | 1,002.359635 | 72090372 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | XDP/USDC | 100 | 596,387 | 0.009976 | 72090372 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | USDC/NOCK | 3000 | 595,138 | 98.409281 | 72090372 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 584,856 | 0.001635 | 72090372 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 581,821 | 0.000003 | 72090372 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 523,175 | 1.000737 | 72090372 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | TIG/USDC | 10000 | 500,719 | 0.307088 | 72090372 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 498,164 | 0.797843 | 72090372 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 492,647 | 4,303,125.971590 | 72090372 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 473,609 | 0.027005 | 72090372 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 428,875 | 4,115.232145 | 72090372 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 413,809 | 1,468.471497 | 72090372 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 410,804 | 583,316.984529 | 72090372 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 11 | 372,634 | 1.000759 | 72090372 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 366,063 | 1,471.557320 | 72090372 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 363,840 | 358.741949 | 72090372 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 338,645 | 0.000008 | 72090372 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 338,098 | 2.247632 | 72090372 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 316,008 | 0.041524 | 72090372 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,887 | 1.354837 | 72090372 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 285,863 | 6,044.910870 | 72090372 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 282,099 | 3,036,853.418398 | 72090372 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8409 | 267,401 | 53.587725 | 72090372 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | DOLA/USDC (stable) | 3000 | 264,115 | 0.755998 | 72090372 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome | USDC/TALNT | 3000 | 259,258 | 30.672544 | 72090372 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 17965 ; routes examinées : 207316100 ; candidats optimisés : 185546 ; net attendu > 0 : 79 ; dernier cycle 1391.3 ms
- Rejets (moteur) : {'spread_below_threshold': 201305460, 'liquidity_below_min': 3357914, 'negative_expected_net': 185467, 'borrow_bound_too_small': 20135, 'cycle_budget_exhausted': 12419, 'pool_quarantined': 11472}
- Enregistrements de la session : 52122 ; net attendu > 0 : 55 ; simulés (eth_call de la vraie tx) : 8 (ok 2, échec 6) ; étiquettes ghost N+1 : 5/8 positives
- Décisions : {'REJECTED': 52122} ; motifs de rejet : {'below_safety_margin': 17, 'negative_expected_net': 52067, 'p_lower_below_threshold': 53, 'price_impact': 2, 'reliability_not_demonstrated': 2, 'simulation_failed': 6}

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
- Observations ghost : 9345 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
