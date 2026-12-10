# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-10T00:24:08+00:00 ; durée 330.08 min ; blocs 68260315 → 68359310 (26905 vus)

## Connexion
- Requêtes RPC : 234738 ; erreurs : 155 ; latence p50/p95 : 310.1/1,983.2 ms
- Rafraîchissements d'état : 26905 ; âge des données au dernier bloc : 10.89 s ; changements de frais LP observés (pools à frais dynamiques) : 16252
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 22710 ; cycles déclenchés par événement : 8787 ; avance médiane sur le rafraîchissement multicall : 290 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,506.41 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 229 jetons, 10920 routes
- Par DEX : uniswap_v3 113, aerodrome 155, aerodrome_slipstream 78, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3523 (énumérés 234, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 4 → gardés 383 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1508.297193, 'cbBTC': 50913.849502, 'AERO': 0.343392}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 75,224,708 | 1,506.377076 | 68359346 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,480,163 | 0.029997 | 68359346 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,569,575 | 60.490841 | 68359346 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,338,950 | 0.029985 | 68359346 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,333,109 | 1,502.634120 | 68359346 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,223,665 | 0.000020 | 68359346 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,076,596 | 0.030001 | 68359346 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,641,466 | 0.999734 | 68359346 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,611,846 | 1,502.000376 | 68359346 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,409,240 | 2.933182 | 68359346 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,289,001 | 40,518.752475 | 68359346 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 208 | 1,822,885 | 1,502.252802 | 68359346 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,610,094 | 0.000020 | 68359346 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,405,087 | 1,163,990.601986 | 68359346 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,400,446 | 0.029976 | 68359346 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,276 | 0.854712 | 68359346 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,163,431 | 60.921179 | 68359346 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,113,674 | 0.040230 | 68359346 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,111,920 | 14.346814 | 68359346 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,092,407 | 0.000000 | 68359346 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 568 | 1,079,848 | 0.000020 | 68359346 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v2 | WETH/USDC | 3000 | 1,059,534 | 1,506.526379 | 68359346 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,042,215 | 89.459197 | 68359346 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 903,439 | 451.164741 | 68359346 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | CLANKER/WETH | 10000 | 902,790 | 0.005303 | 68359346 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 845,952 | 15,044.200956 | 68359346 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 825,205 | 4,400.025549 | 68359346 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 779,011 | 32,396,960.271401 | 68359346 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 746,288 | 0.000000 | 68359346 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 733,358 | 0.000020 | 68359346 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 690,301 | 555,613.542883 | 68359346 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 680,946 | 22,164,246.893691 | 68359346 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 680,277 | 0.012912 | 68359346 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | USDC/NOCK | 3000 | 654,841 | 81.283161 | 68359346 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 652,714 | 0.001626 | 68359346 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 640,562 | 0.106929 | 68359346 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 634,488 | 0.036489 | 68359346 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4540 | 591,661 | 32.867558 | 68359346 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 515,527 | 1,177.607930 | 68359346 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 508,981 | 0.801173 | 68359346 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | CRV/cbBTC | 3000 | 502,194 | 0.000003 | 68359346 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 496,698 | 4,427,661.506280 | 68359346 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 481,696 | 0.285508 | 68359346 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 466,042 | 1,506.551520 | 68359346 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 451,387 | 0.025275 | 68359346 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 447,293 | 1,502.701817 | 68359346 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 436,580 | 4,405.402368 | 68359346 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | USDC/USDT | 8 | 434,906 | 1.001335 | 68359346 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | WETH/BRETT | 4067 | 428,962 | 551,914.499243 | 68359346 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 371,142 | 1.902653 | 68359346 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 364,099 | 383.395057 | 68359346 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 351,165 | 0.000007 | 68359346 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 313,645 | 0.040905 | 68359346 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 309,366 | 5,799.715212 | 68359346 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/MAI (stable) | 3000 | 303,803 | 1.377805 | 68359346 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 295,395 | 1.001321 | 68359346 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/DEGEN | 3000 | 293,921 | 2,913,802.275809 | 68359346 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2763 | 293,338 | 60.491109 | 68359346 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 286,739 | 0.029996 | 68359346 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/TALNT | 3000 | 256,160 | 31.419005 | 68359346 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 35691 ; routes examinées : 389745720 ; candidats optimisés : 209796 ; net attendu > 0 : 215 ; dernier cycle 2826.3 ms
- Rejets (moteur) : {'spread_below_threshold': 379079495, 'liquidity_below_min': 6275861, 'negative_expected_net': 209581, 'borrow_bound_too_small': 43721, 'cycle_budget_exhausted': 1294}
- Enregistrements de la session : 44182 ; net attendu > 0 : 215 ; simulés (eth_call de la vraie tx) : 7 (ok 5, échec 2) ; étiquettes ghost N+1 : 0/5 positives
- Décisions : {'REJECTED': 44182} ; motifs de rejet : {'below_safety_margin': 207, 'negative_expected_net': 43967, 'p_lower_below_threshold': 213, 'reliability_not_demonstrated': 2, 'simulation_failed': 2}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 68288063 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 167.364760 USDC | 0.056011 USDC | 0.000000 USDC | 0.003602 USDC | 0.052409 USDC (0.0482 €) | 0.052409 USDC | 3.13 | 0.098 (n=129) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 68288063 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.113184 WETH | 0.000038 WETH | 0.000000 WETH | 0.000002 WETH | 0.000035 WETH (0.0482 €) | 0.000035 WETH | 3.12 | 0.098 (n=129) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 68288063 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 148.103505 USDC | 0.039147 USDC | 0.000000 USDC | 0.003377 USDC | 0.035770 USDC (0.0329 €) | — | 2.42 | 0.126 (n=406) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 68288063 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.100246 WETH | 0.000026 WETH | 0.000000 WETH | 0.000002 WETH | 0.000024 WETH (0.0329 €) | 0.000024 WETH | 2.41 | 0.126 (n=406) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 68288063 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 182.507747 USDC | 0.034589 USDC | 0.000000 USDC | 0.004964 USDC | 0.029625 USDC (0.0273 €) | — | 1.62 | 0.293 (n=1767) | REJECTED | below_safety_margin(29625<36501), p_lower_below_threshold(0.29<0.75) |
| 68288063 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.119628 WETH | 0.000023 WETH | 0.000000 WETH | 0.000003 WETH | 0.000020 WETH (0.0272 €) | — | 1.67 | 0.293 (n=1767) | REJECTED | below_safety_margin(19979837396993<23925677261736), p_lower_below_threshold(0.29<0.75) |
| 68288063 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.003336 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0269 €) | — | 1.77 | 0.293 (n=1767) | REJECTED | below_safety_margin(59<66), p_lower_below_threshold(0.29<0.75) |
| 68288038 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 114.894469 USDC | 0.026611 USDC | 0.000000 USDC | 0.003377 USDC | 0.023234 USDC (0.0214 €) | — | 2.02 | 0.108 (n=133) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.11<0.75) |
| 68288038 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 114.894469 USDC | 0.026611 USDC | 0.000000 USDC | 0.003377 USDC | 0.023234 USDC (0.0214 €) | 0.023234 USDC | 2.02 | 0.108 (n=133) | REJECTED | p_lower_below_threshold(0.11<0.75) |
| 68288038 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.077782 WETH | 0.000018 WETH | 0.000000 WETH | 0.000002 WETH | 0.000016 WETH (0.0214 €) | — | 2.02 | 0.108 (n=133) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.11<0.75) |
| 68288038 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.077782 WETH | 0.000018 WETH | 0.000000 WETH | 0.000002 WETH | 0.000016 WETH (0.0214 €) | 0.000016 WETH | 2.02 | 0.108 (n=133) | REJECTED | p_lower_below_threshold(0.11<0.75) |
| 68263628 | cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.004613 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0181 €) | — | 0.85 | 0.293 (n=1767) | REJECTED | below_safety_margin(39<92), p_lower_below_threshold(0.29<0.75) |
| 68263629 | cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.004613 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0181 €) | — | 0.85 | 0.293 (n=1767) | REJECTED | below_safety_margin(39<92), p_lower_below_threshold(0.29<0.75) |
| 68263628 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.158596 WETH | 0.000017 WETH | 0.000000 WETH | 0.000004 WETH | 0.000013 WETH (0.0180 €) | — | 0.82 | 0.293 (n=1767) | REJECTED | below_safety_margin(13055814852717<31719270215739), p_lower_below_threshold(0.29<0.75) |
| 68263629 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.158596 WETH | 0.000017 WETH | 0.000000 WETH | 0.000004 WETH | 0.000013 WETH (0.0180 €) | — | 0.82 | 0.293 (n=1767) | REJECTED | below_safety_margin(13055814852717<31719270215739), p_lower_below_threshold(0.29<0.75) |
| 68263628 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 228.874814 USDC | 0.025130 USDC | 0.000000 USDC | 0.005731 USDC | 0.019399 USDC (0.0178 €) | — | 0.85 | 0.293 (n=1767) | REJECTED | below_safety_margin(19399<45774), p_lower_below_threshold(0.29<0.75) |
| 68263629 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 228.874814 USDC | 0.025130 USDC | 0.000000 USDC | 0.005731 USDC | 0.019399 USDC (0.0178 €) | — | 0.85 | 0.293 (n=1767) | REJECTED | below_safety_margin(19399<45774), p_lower_below_threshold(0.29<0.75) |
| 68288038 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 111.225494 USDC | 0.022204 USDC | 0.000000 USDC | 0.003377 USDC | 0.018827 USDC (0.0173 €) | — | 1.69 | 0.126 (n=406) | REJECTED | below_safety_margin(18827<22245), p_lower_below_threshold(0.13<0.75) |
| 68288038 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 111.225494 USDC | 0.022204 USDC | 0.000000 USDC | 0.003377 USDC | 0.018827 USDC (0.0173 €) | — | 1.69 | 0.126 (n=406) | REJECTED | below_safety_margin(18827<22245), p_lower_below_threshold(0.13<0.75) |
| 68288038 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.075944 WETH | 0.000015 WETH | 0.000000 WETH | 0.000002 WETH | 0.000013 WETH (0.0173 €) | — | 1.67 | 0.126 (n=406) | REJECTED | below_safety_margin(12702926411539<15188779676815), p_lower_below_threshold(0.13<0.75) |
| 68288038 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.075944 WETH | 0.000015 WETH | 0.000000 WETH | 0.000002 WETH | 0.000013 WETH (0.0173 €) | — | 1.67 | 0.126 (n=406) | REJECTED | below_safety_margin(12702868267128<15188779676815), p_lower_below_threshold(0.13<0.75) |
| 68288063 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 111.671327 USDC | 0.020908 USDC | 0.000000 USDC | 0.003377 USDC | 0.017531 USDC (0.0161 €) | — | 1.57 | 0.106 (n=135) | REJECTED | below_safety_margin(17531<22334), p_lower_below_threshold(0.11<0.75) |
| 68288063 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.075635 WETH | 0.000014 WETH | 0.000000 WETH | 0.000002 WETH | 0.000012 WETH (0.0161 €) | — | 1.56 | 0.106 (n=135) | REJECTED | below_safety_margin(11822660777437<15127086422907), p_lower_below_threshold(0.11<0.75) |
| 68288063 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 109.295870 USDC | 0.018550 USDC | 0.000000 USDC | 0.003602 USDC | 0.014948 USDC (0.0138 €) | — | 1.37 | 0.126 (n=406) | REJECTED | below_safety_margin(14948<21859), p_lower_below_threshold(0.13<0.75) |
| 68288063 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.073800 WETH | 0.000013 WETH | 0.000000 WETH | 0.000002 WETH | 0.000010 WETH (0.0137 €) | — | 1.37 | 0.126 (n=406) | REJECTED | below_safety_margin(10077419973610<14760044888707), p_lower_below_threshold(0.13<0.75) |

## Fiabilité et décision
- Observations ghost : 9224 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
