# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T16:16:39+00:00 ; durée 304.62 min ; blocs 66393684 → 66485086 (16587 vus)

## Connexion
- Requêtes RPC : 147223 ; erreurs : 115 ; latence p50/p95 : 390.0/1,522.1 ms
- Rafraîchissements d'état : 16587 ; âge des données au dernier bloc : 7.06 s ; changements de frais LP observés (pools à frais dynamiques) : 23883
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 18548 ; cycles déclenchés par événement : 3124 ; avance médiane sur le rafraîchissement multicall : 312 ms
- Gaz : base fee 0.005288 gwei ; prix ETH (pool le plus profond) : 1,292.44 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 371 pools, 226 jetons, 11120 routes
- Par DEX : uniswap_v3 107, aerodrome 154, aerodrome_slipstream 75, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3556 (énumérés 229, par paires 0), mesurés 374, sous le plancher de 10000.0 $ : 3 → gardés 371 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1396.051571, 'cbBTC': 43979.871466, 'AERO': 0.302309}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 65,414,793 | 1,292.442415 | 66485103 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,967,418 | 0.030501 | 66485103 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 5,821,288 | 56.877585 | 66485103 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,406,003 | 0.030481 | 66485103 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,888,722 | 0.000024 | 66485103 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,853,433 | 1,294.030914 | 66485103 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,639,745 | 0.030510 | 66485103 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,297,860 | 3.477381 | 66485103 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,199,770 | 1.000039 | 66485103 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,156,798 | 1,294.064706 | 66485103 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | WETH/KTA | 3000 | 1,903,563 | 43,130.318809 | 66485103 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 534 | 1,636,966 | 1,294.401546 | 66485103 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,463,555 | 0.853578 | 66485103 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,221,355 | 1,133,987.204168 | 66485103 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2530 | 1,206,296 | 0.030473 | 66485103 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,084,996 | 15.290134 | 66485103 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,040,787 | 89.704819 | 66485103 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/VVV | 3000 | 1,003,481 | 0.043923 | 66485103 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,003,193 | 57.321803 | 66485103 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,001,164 | 0.000000 | 66485103 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 984,991 | 1,292.721838 | 66485103 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 918,509 | 0.000024 | 66485103 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/cbBTC | 3000 | 861,064 | 0.000024 | 66485103 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | CLANKER/WETH | 10000 | 823,337 | 0.005629 | 66485103 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 788,959 | 0.000024 | 66485103 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 779,740 | 435.754585 | 66485103 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 727,915 | 14,278.454407 | 66485103 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 700,653 | 4,478.537009 | 66485103 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 691,090 | 29,695,708.317131 | 66485103 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 649,701 | 101.514474 | 66485103 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 623,006 | 0.000000 | 66485103 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | XDP/USDC | 100 | 614,366 | 0.010770 | 66485103 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 602,190 | 529,142.961472 | 66485103 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 588,490 | 21,871,835.282940 | 66485103 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 569,343 | 0.030893 | 66485103 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 560,168 | 0.001682 | 66485103 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | WETH/USDC | 3000 | 539,271 | 1,291.982030 | 66485103 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| pancakeswap_v3 | ELSA/USDC | 100 | 534,562 | 0.078369 | 66485103 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 486,500 | 41.009495 | 66485103 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 435,086 | 0.811994 | 66485103 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 421,460 | 4,503,467.949644 | 66485103 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 385,689 | 0.187556 | 66485103 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | WETH/USDC | 500 | 384,455 | 1,294.337217 | 66485103 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 381,098 | 4,459.333542 | 66485103 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 377,162 | 529,761.840325 | 66485103 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | FLOCK/USDC | 3000 | 374,607 | 0.019395 | 66485103 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 372,886 | 1,021.904495 | 66485103 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/MAI (stable) | 3000 | 345,761 | 1.346844 | 66485103 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/cbZEC | 10000 | 302,409 | 1.679178 | 66485103 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 297,710 | 361.247655 | 66485103 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 293,611 | 0.000007 | 66485103 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 293,156 | 0.035736 | 66485103 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 293,010 | 1.002659 | 66485103 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | USDC/REPPO | 3000 | 264,975 | 158.748510 | 66485103 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome | WETH/SPX | 10000 | 259,699 | 6,058.254426 | 66485103 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 258,551 | 2,636,414.074713 | 66485103 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 257,221 | 31.160352 | 66485103 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | WETH/VVV | 2856 | 253,137 | 56.865352 | 66485103 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,679 | 0.699764 | 66485103 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 246,243 | 0.002677 | 66485103 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 19710 ; routes examinées : 184680960 ; candidats optimisés : 112522 ; net attendu > 0 : 669 ; dernier cycle 448.6 ms
- Rejets (moteur) : {'spread_below_threshold': 172631724, 'liquidity_below_min': 8268648, 'borrow_bound_too_small': 143377, 'negative_expected_net': 111853, 'unquotable': 9878, 'cycle_budget_exhausted': 8577}
- Enregistrements de la session : 17228 ; net attendu > 0 : 415 ; simulés (eth_call de la vraie tx) : 21 (ok 18, échec 3) ; étiquettes ghost N+1 : 12/21 positives
- Décisions : {'REJECTED': 17228} ; motifs de rejet : {'below_safety_margin': 141, 'negative_expected_net': 16813, 'p_lower_below_threshold': 386, 'reliability_not_demonstrated': 29, 'sim_below_estimate': 2, 'simulation_failed': 3, 'stale_data': 61}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66458779 | USDC→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 847.938021 USDC | 0.923974 USDC | 0.000000 USDC | 0.003279 USDC | 0.920695 USDC (0.8470 €) | — | 10.86 | 0.011 (n=124) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 66458779 | cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.019410 cbBTC | 0.000022 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000021 cbBTC (0.8454 €) | — | 11.05 | 0.011 (n=124) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 66458779 | USDC→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 909.785534 USDC | 0.862587 USDC | 0.000000 USDC | 0.003279 USDC | 0.859308 USDC (0.7906 €) | — | 9.45 | 0.011 (n=124) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 66458779 | cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.020714 cbBTC | 0.000020 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000020 cbBTC (0.7886 €) | — | 9.66 | 0.011 (n=124) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 66458779 | USDC→[aerodrome_slipstream]→cbBTC→[uniswap_v3]→USDC | 584.459157 USDC | 0.631508 USDC | 0.000000 USDC | 0.003279 USDC | 0.628229 USDC (0.5780 €) | — | 10.75 | 0.054 (n=39) | REJECTED | p_lower_below_threshold(0.05<0.75) |
| 66458779 | cbBTC→[uniswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.013426 cbBTC | 0.000015 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000015 cbBTC (0.5765 €) | — | 10.89 | 0.054 (n=39) | REJECTED | p_lower_below_threshold(0.05<0.75) |
| 66458779 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[uniswap_v3]→WETH | 0.439070 WETH | 0.000437 WETH | 0.000000 WETH | 0.000003 WETH | 0.000433 WETH (0.5229 €) | — | 9.87 | 0.164 (n=252) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.16<0.75) |
| 66458779 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 467.799970 USDC | 0.393681 USDC | 0.000000 USDC | 0.004549 USDC | 0.389132 USDC (0.3580 €) | — | 8.32 | 0.164 (n=252) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66458779 | cbBTC→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.010752 cbBTC | 0.000009 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000009 cbBTC (0.3572 €) | — | 8.43 | 0.164 (n=252) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66458779 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.357804 WETH | 0.000299 WETH | 0.000000 WETH | 0.000003 WETH | 0.000296 WETH (0.3570 €) | — | 8.27 | 0.164 (n=252) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.16<0.75) |
| 66458779 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 417.013057 USDC | 0.371026 USDC | 0.000000 USDC | 0.004549 USDC | 0.366477 USDC (0.3372 €) | — | 8.79 | 0.164 (n=252) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66458779 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.311560 WETH | 0.000282 WETH | 0.000000 WETH | 0.000003 WETH | 0.000279 WETH (0.3364 €) | — | 8.95 | 0.164 (n=252) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.16<0.75) |
| 66458779 | cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.009176 cbBTC | 0.000009 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000009 cbBTC (0.3363 €) | — | 9.30 | 0.164 (n=252) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66458779 | USDC→[uniswap_v2]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 392.272573 USDC | 0.342290 USDC | 0.000000 USDC | 0.004142 USDC | 0.338148 USDC (0.3111 €) | — | 8.62 | 0.006 (n=1) | REJECTED | reliability_not_demonstrated |
| 66458779 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[uniswap_v2]→WETH | 0.301745 WETH | 0.000260 WETH | 0.000000 WETH | 0.000003 WETH | 0.000257 WETH (0.3103 €) | — | 8.52 | 0.006 (n=1) | REJECTED | reliability_not_demonstrated |
| 66458779 | cbBTC→[uniswap_v3]→USDC→[uniswap_v2]→WETH→[pancakeswap_v3]→cbBTC | 0.009087 cbBTC | 0.000008 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000008 cbBTC (0.3103 €) | — | 8.66 | 0.006 (n=1) | REJECTED | reliability_not_demonstrated |
| 66429552 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.245787 WETH | 0.000288 WETH | 0.000000 WETH | 0.000027 WETH | 0.000261 WETH (0.3016 €) | 0.000261 WETH | 10.61 | 0.161 (n=251) | REJECTED | stale_data(6329ms>4000.0), p_lower_below_threshold(0.16<0.75) |
| 66429552 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 314.976660 USDC | 0.362331 USDC | 0.000000 USDC | 0.034533 USDC | 0.327798 USDC (0.3016 €) | — | 10.41 | 0.161 (n=251) | REJECTED | stale_data(6334ms>4000.0), p_lower_below_threshold(0.16<0.75) |
| 66429552 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.007335 cbBTC | 0.000009 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000008 cbBTC (0.3015 €) | — | 10.91 | 0.161 (n=251) | REJECTED | stale_data(6339ms>4000.0), p_lower_below_threshold(0.16<0.75) |
| 66458779 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 280.937985 USDC | 0.290502 USDC | 0.000000 USDC | 0.004549 USDC | 0.285953 USDC (0.2631 €) | — | 10.18 | 0.164 (n=252) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66458779 | cbBTC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.006381 cbBTC | 0.000007 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000007 cbBTC (0.2626 €) | — | 10.44 | 0.164 (n=252) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66458779 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.213166 WETH | 0.000221 WETH | 0.000000 WETH | 0.000003 WETH | 0.000217 WETH (0.2623 €) | — | 10.20 | 0.164 (n=252) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66429552 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.004100 cbBTC | 0.000007 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000007 cbBTC (0.2484 €) | — | 16.07 | 0.011 (n=124) | REJECTED | stale_data(6154ms>4000.0), p_lower_below_threshold(0.01<0.75) |
| 66429552 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 168.599156 USDC | 0.297413 USDC | 0.000000 USDC | 0.027718 USDC | 0.269695 USDC (0.2481 €) | — | 16.00 | 0.011 (n=124) | REJECTED | stale_data(6151ms>4000.0), p_lower_below_threshold(0.01<0.75) |
| 66458779 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 315.928683 USDC | 0.272378 USDC | 0.000000 USDC | 0.004749 USDC | 0.267629 USDC (0.2462 €) | — | 8.47 | 0.164 (n=252) | REJECTED | p_lower_below_threshold(0.16<0.75) |

## Fiabilité et décision
- Observations ghost : 9030 ; taux observé 0.244 ; borne inférieure crédible (0.9) 0.239 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.9% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
