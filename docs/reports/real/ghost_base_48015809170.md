# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-08T11:29:34+00:00 ; durée 195.13 min ; blocs 67636437 → 67694986 (6088 vus)

## Connexion
- Requêtes RPC : 128514 ; erreurs : 132 ; latence p50/p95 : 434.4/1,161.4 ms
- Rafraîchissements d'état : 6089 ; âge des données au dernier bloc : 3.31 s ; changements de frais LP observés (pools à frais dynamiques) : 6857
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 23504 ; cycles déclenchés par événement : 5356 ; avance médiane sur le rafraîchissement multicall : 197 ms
- Gaz : base fee 0.005048 gwei ; prix ETH (pool le plus profond) : 1,461.30 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 228 jetons, 11724 routes
- Par DEX : uniswap_v3 112, aerodrome 153, aerodrome_slipstream 81, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 132 (rejetés 2) → 537 jetons ; pools candidats 3517 (énumérés 233, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1439.170083, 'cbBTC': 47566.694799, 'AERO': 0.314484}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,280,838 | 1,461.304781 | 67694976 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,506,977 | 0.030580 | 67694976 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,788,637 | 0.030505 | 67694976 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,248,431 | 62.928800 | 67694976 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,384,572 | 0.000021 | 67694976 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,156,669 | 1,464.863138 | 67694984 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,978,319 | 0.030588 | 67694984 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,513,404 | 0.999915 | 67694976 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,508,723 | 1,464.824266 | 67694983 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,338,326 | 3.188309 | 67694976 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,207,613 | 40,991.821460 | 67694983 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 286 | 1,849,780 | 1,464.945250 | 67694976 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,536,943 | 0.000021 | 67694976 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,370,318 | 1,151,616.426317 | 67694976 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,853 | 0.854543 | 67694976 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,349,385 | 0.030517 | 67694976 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,134,030 | 13.657344 | 67694981 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,101,166 | 0.000000 | 67694976 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,100,060 | 62.767317 | 67694976 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,058,511 | 0.043116 | 67694976 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,043,154 | 1,461.686850 | 67694976 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 424 | 1,036,097 | 0.000021 | 67694976 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome | USDC/SEND | 3000 | 1,033,740 | 90.931940 | 67694976 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 926,575 | 0.005638 | 67694976 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 886,597 | 425.433214 | 67694976 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 830,641 | 13,939.635438 | 67694976 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 768,634 | 4,651.356209 | 67694976 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 761,301 | 31,944,761.395486 | 67694976 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 709,945 | 0.013965 | 67694988 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 709,610 | 0.000021 | 67694976 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 696,941 | 496,020.158750 | 67694976 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 691,030 | 0.000000 | 67694976 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 659,379 | 22,218,054.178038 | 67694976 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 641,405 | 84.724142 | 67694984 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 634,034 | 0.104955 | 67694976 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 627,134 | 0.001658 | 67694976 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 621,147 | 0.035253 | 67694976 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4510 | 553,278 | 35.498800 | 67694976 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 525,787 | 1,079.122246 | 67694976 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 493,742 | 0.801168 | 67694976 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 477,229 | 0.280604 | 67694976 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 473,191 | 4,587,609.832195 | 67694976 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 462,296 | 1,464.341754 | 67694976 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 445,129 | 0.024707 | 67694976 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4070 | 441,288 | 499,262.480223 | 67694976 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 432,643 | 1,464.963979 | 67694976 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 415,296 | 4,620.354572 | 67694976 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 365,190 | 367.358310 | 67694976 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 355,452 | 1.894740 | 67694976 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,686 | 1.349301 | 67694976 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 325,718 | 0.000007 | 67694976 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 321,435 | 1.002050 | 67694976 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 320,965 | 0.042837 | 67694976 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 304,737 | 5,624.659553 | 67694976 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 291,523 | 2,788,055.892200 | 67694976 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2703 | 282,033 | 62.947455 | 67694976 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,605 | 31.310120 | 67694976 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,583 | 0.002839 | 67694976 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67694976 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/ADS | 3000 | 237,483 | 5,212.532225 | 67694976 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |

## Recherche d'opportunités
- Cycles : 11444 ; routes examinées : 134169456 ; candidats optimisés : 240163 ; net attendu > 0 : 165 ; dernier cycle 334.2 ms
- Rejets (moteur) : {'spread_below_threshold': 130621307, 'liquidity_below_min': 1995387, 'negative_expected_net': 239998, 'unquotable': 27414, 'borrow_bound_too_small': 21721, 'cycle_budget_exhausted': 10661}
- Enregistrements de la session : 151160 ; net attendu > 0 : 157 ; simulés (eth_call de la vraie tx) : 9 (ok 5, échec 4) ; étiquettes ghost N+1 : 7/9 positives
- Décisions : {'REJECTED': 151160} ; motifs de rejet : {'below_safety_margin': 106, 'negative_expected_net': 151003, 'p_lower_below_threshold': 155, 'reliability_not_demonstrated': 2, 'sim_below_estimate': 3, 'simulation_failed': 4, 'stale_data': 1}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.210146 WETH | 0.000029 WETH | 0.000000 WETH | 0.000003 WETH | 0.000026 WETH (0.0343 €) | — | 1.23 | 0.292 (n=1762) | REJECTED | below_safety_margin(25868212394196<42029266671782), p_lower_below_threshold(0.29<0.75) |
| 67681286 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 298.346936 USDC | 0.041664 USDC | 0.000000 USDC | 0.004383 USDC | 0.037281 USDC (0.0343 €) | — | 1.25 | 0.292 (n=1762) | REJECTED | below_safety_margin(37281<59669), p_lower_below_threshold(0.29<0.75) |
| 67681286 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.005857 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0340 €) | — | 1.33 | 0.292 (n=1762) | REJECTED | below_safety_margin(78<117), p_lower_below_threshold(0.29<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.181475 WETH | 0.000025 WETH | 0.000000 WETH | 0.000003 WETH | 0.000022 WETH (0.0295 €) | — | 1.22 | 0.377 (n=686) | REJECTED | below_safety_margin(22208972638027<36294915198048), p_lower_below_threshold(0.38<0.75) |
| 67681286 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 258.518241 USDC | 0.036398 USDC | 0.000000 USDC | 0.004383 USDC | 0.032015 USDC (0.0295 €) | — | 1.24 | 0.377 (n=686) | REJECTED | below_safety_margin(32015<51703), p_lower_below_threshold(0.38<0.75) |
| 67681286 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.005632 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0292 €) | — | 1.19 | 0.377 (n=686) | REJECTED | below_safety_margin(67<112), p_lower_below_threshold(0.38<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→WETH | 0.201701 WETH | 0.000024 WETH | 0.000000 WETH | 0.000003 WETH | 0.000021 WETH (0.0282 €) | — | 1.05 | 0.377 (n=686) | REJECTED | below_safety_margin(21234105817761<40340269310043), p_lower_below_threshold(0.38<0.75) |
| 67681286 | USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 290.657193 USDC | 0.034889 USDC | 0.000000 USDC | 0.004383 USDC | 0.030506 USDC (0.0281 €) | — | 1.05 | 0.377 (n=686) | REJECTED | below_safety_margin(30506<58131), p_lower_below_threshold(0.38<0.75) |
| 67681286 | cbBTC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.005395 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0279 €) | — | 1.19 | 0.377 (n=686) | REJECTED | below_safety_margin(64<107), p_lower_below_threshold(0.38<0.75) |
| 67694891 | USDC→[aerodrome]→AERO→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 38.259598 USDC | 0.019566 USDC | 0.000000 USDC | 0.004215 USDC | 0.015351 USDC (0.0141 €) | — | 4.01 | 0.335 (n=260) | REJECTED | p_lower_below_threshold(0.34<0.75) |
| 67694891 | WETH→[uniswap_v3]→USDC→[aerodrome]→AERO→[pancakeswap_v3]→WETH | 0.026107 WETH | 0.000013 WETH | 0.000000 WETH | 0.000003 WETH | 0.000010 WETH (0.0141 €) | 0.000005 WETH | 4.01 | 0.335 (n=260) | REJECTED | sim_below_estimate(7593194183686<13355171120732), p_lower_below_threshold(0.34<0.75) |
| 67694891 | USDC→[aerodrome_slipstream]→USDbC→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 28.009757 USDC | 0.018696 USDC | 0.000000 USDC | 0.004417 USDC | 0.014279 USDC (0.0131 €) | — | 5.10 | 0.358 (n=676) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 67694891 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→USDbC→[uniswap_v3]→WETH | 0.019034 WETH | 0.000013 WETH | 0.000000 WETH | 0.000003 WETH | 0.000010 WETH (0.0131 €) | — | 5.12 | 0.358 (n=676) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.36<0.75) |
| 67694891 | USDC→[aerodrome]→AERO→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 36.385636 USDC | 0.016167 USDC | 0.000000 USDC | 0.004215 USDC | 0.011952 USDC (0.0110 €) | — | 3.28 | 0.218 (n=149) | REJECTED | p_lower_below_threshold(0.22<0.75) |
| 67694891 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AERO→[pancakeswap_v3]→WETH | 0.024904 WETH | 0.000011 WETH | 0.000000 WETH | 0.000003 WETH | 0.000008 WETH (0.0110 €) | — | 3.27 | 0.218 (n=149) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.22<0.75) |
| 67694891 | USDC→[aerodrome_slipstream]→USDbC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 26.407708 USDC | 0.015875 USDC | 0.000000 USDC | 0.004417 USDC | 0.011458 USDC (0.0105 €) | — | 4.34 | 0.243 (n=1386) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67694891 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→USDbC→[uniswap_v3]→WETH | 0.018033 WETH | 0.000011 WETH | 0.000000 WETH | 0.000003 WETH | 0.000008 WETH (0.0105 €) | — | 4.33 | 0.243 (n=1386) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 67681286 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 89.858672 USDC | 0.013481 USDC | 0.000000 USDC | 0.004383 USDC | 0.009098 USDC (0.0084 €) | — | 1.01 | 0.292 (n=1762) | REJECTED | below_safety_margin(9098<17971), p_lower_below_threshold(0.29<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.062159 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0083 €) | — | 1.01 | 0.292 (n=1762) | REJECTED | below_safety_margin(6288132767730<12431879575612), p_lower_below_threshold(0.29<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.065419 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0083 €) | — | 0.96 | 0.292 (n=1762) | REJECTED | below_safety_margin(6278146684835<13083731704094), p_lower_below_threshold(0.29<0.75) |
| 67681286 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.001789 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0083 €) | — | 1.06 | 0.292 (n=1762) | REJECTED | below_safety_margin(19<35), p_lower_below_threshold(0.29<0.75) |
| 67681286 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→cbBTC | 0.001857 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0083 €) | — | 1.02 | 0.292 (n=1762) | REJECTED | below_safety_margin(19<37), p_lower_below_threshold(0.29<0.75) |
| 67681286 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 80.367942 USDC | 0.013118 USDC | 0.000000 USDC | 0.004383 USDC | 0.008735 USDC (0.0080 €) | — | 1.09 | 0.292 (n=1762) | REJECTED | below_safety_margin(8735<16073), p_lower_below_threshold(0.29<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→WETH | 0.064647 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0078 €) | — | 0.91 | 0.377 (n=686) | REJECTED | below_safety_margin(5885532951279<12929360705157), p_lower_below_threshold(0.38<0.75) |
| 67694891 | USDC→[uniswap_v3]→AERO→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 24.825466 USDC | 0.012788 USDC | 0.000000 USDC | 0.004417 USDC | 0.008371 USDC (0.0077 €) | — | 3.37 | 0.243 (n=1386) | REJECTED | p_lower_below_threshold(0.24<0.75) |

## Fiabilité et décision
- Observations ghost : 9184 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
