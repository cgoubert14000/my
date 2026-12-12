# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-12T04:58:24+00:00 ; durée 324.13 min ; blocs 69208379 → 69305604 (28367 vus)

## Connexion
- Requêtes RPC : 240633 ; erreurs : 18 ; latence p50/p95 : 652.6/1,543.6 ms
- Rafraîchissements d'état : 28367 ; âge des données au dernier bloc : 6.91 s ; changements de frais LP observés (pools à frais dynamiques) : 7215
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 24795 ; cycles déclenchés par événement : 9251 ; avance médiane sur le rafraîchissement multicall : 203 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,460.04 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 381 pools, 229 jetons, 10812 routes
- Par DEX : uniswap_v3 113, aerodrome 154, aerodrome_slipstream 78, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3504 (énumérés 231, par paires 0), mesurés 383, sous le plancher de 10000.0 $ : 2 → gardés 381 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1443.120407, 'cbBTC': 46923.86266, 'AERO': 0.334098}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,888,683 | 1,460.041680 | 69305625 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,379,141 | 0.030675 | 69305625 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,132,465 | 65.213131 | 69305625 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,035,658 | 0.030751 | 69305625 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,587,871 | 0.000021 | 69305625 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,251,330 | 1,459.643007 | 69305625 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,028,087 | 0.030680 | 69305625 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,539,969 | 1,459.119837 | 69305625 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 214 | 2,504,447 | 0.998631 | 69305625 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,353,117 | 2.986446 | 69305625 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,168,937 | 42,393.361514 | 69305625 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 200 | 1,746,628 | 1,459.175723 | 69305625 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,648,403 | 0.000021 | 69305625 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,344,155 | 1,194,816.044628 | 69305625 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2510 | 1,343,346 | 0.030736 | 69305625 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,124,488 | 65.564666 | 69305625 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,098,861 | 14.786302 | 69305625 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | USDC/VVV | 3000 | 1,085,389 | 0.044670 | 69305625 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,050,370 | 0.000000 | 69305625 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,043,389 | 1,459.987492 | 69305625 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,041,368 | 89.604777 | 69305625 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 532 | 963,332 | 0.000021 | 69305625 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 887,415 | 0.005394 | 69305625 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 872,251 | 459.710426 | 69305625 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 811,291 | 4,359.262542 | 69305625 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 803,541 | 14,971.906459 | 69305625 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 752,670 | 32,681,854.592001 | 69305625 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 732,874 | 0.860748 | 69305625 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | DRB/WETH | 10000 | 715,808 | 0.000000 | 69305625 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 699,867 | 0.000021 | 69305625 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 674,800 | 76.545914 | 69305625 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 670,892 | 550,591.939355 | 69305625 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 660,806 | 0.113528 | 69305625 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 652,538 | 22,596,284.888591 | 69305625 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 634,949 | 30.302563 | 69305625 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | QUID/USDC | 100 | 631,871 | 0.036233 | 69305625 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 613,854 | 0.001601 | 69305625 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 609,438 | 0.010481 | 69305625 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 516,804 | 1,128.853495 | 69305625 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 494,078 | 4,208,237.571141 | 69305625 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 493,314 | 0.801173 | 69305625 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 482,211 | 0.285416 | 69305625 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 476,383 | 0.000003 | 69305625 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/USDC | 3000 | 454,882 | 1,463.133283 | 69305625 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 451,960 | 0.025306 | 69305625 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 440,140 | 1.001224 | 69305625 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 434,840 | 1,459.687752 | 69305625 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 423,237 | 4,328.461635 | 69305625 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 418,191 | 553,825.403700 | 69305625 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 372,105 | 2.001506 | 69305625 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 343,938 | 384.993843 | 69305625 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 340,162 | 0.000007 | 69305625 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 310,877 | 0.040187 | 69305625 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 301,385 | 1.001294 | 69305625 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/MAI (stable) | 3000 | 301,167 | 1.360992 | 69305625 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 291,876 | 6,120.687157 | 69305625 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 282,877 | 2,954,081.958434 | 69305625 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2748 | 262,278 | 65.200116 | 69305625 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,744 | 31.276070 | 69305625 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,892 | 0.701169 | 69305625 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 37617 ; routes examinées : 404152560 ; candidats optimisés : 459699 ; net attendu > 0 : 115 ; dernier cycle 1774.9 ms
- Rejets (moteur) : {'spread_below_threshold': 391624799, 'liquidity_below_min': 8272412, 'negative_expected_net': 459584, 'borrow_bound_too_small': 39566, 'unquotable': 33940, 'cycle_budget_exhausted': 17286}
- Enregistrements de la session : 221900 ; net attendu > 0 : 115 ; simulés (eth_call de la vraie tx) : 11 (ok 7, échec 4) ; étiquettes ghost N+1 : 3/10 positives
- Décisions : {'REJECTED': 221900} ; motifs de rejet : {'below_safety_margin': 86, 'negative_expected_net': 221785, 'p_lower_below_threshold': 103, 'reliability_not_demonstrated': 12, 'sim_below_estimate': 6, 'simulated_net_nonpositive': 6, 'simulation_failed': 4}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 69208741 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 45.768155 USDC | 0.012255 USDC | 0.000000 USDC | 0.003043 USDC | 0.009212 USDC (0.0085 €) | — | 2.01 | 0.248 (n=35) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.25<0.75) |
| 69208757 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 45.768155 USDC | 0.012255 USDC | 0.000000 USDC | 0.003043 USDC | 0.009212 USDC (0.0085 €) | 0.009212 USDC | 2.01 | 0.241 (n=36) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 69208741 | WETH→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.031875 WETH | 0.000008 WETH | 0.000000 WETH | 0.000002 WETH | 0.000006 WETH (0.0085 €) | — | 2.00 | 0.248 (n=35) | REJECTED | below_safety_margin(6368890743960<6374923822575), p_lower_below_threshold(0.25<0.75) |
| 69208757 | WETH→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.031875 WETH | 0.000008 WETH | 0.000000 WETH | 0.000002 WETH | 0.000006 WETH (0.0085 €) | — | 2.00 | 0.241 (n=36) | REJECTED | below_safety_margin(6368890743960<6374923822575), p_lower_below_threshold(0.24<0.75) |
| 69241124 | cbBTC→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH→[aerodrome]→cbBTC | 0.000326 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0048 €) | — | 3.37 | 0.334 (n=261) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 69216629 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 3.295296 USDC | 0.009475 USDC | 0.000000 USDC | 0.004346 USDC | 0.005129 USDC (0.0047 €) | — | 15.56 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.002294 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0047 €) | -0.000002 WETH | 15.40 | 0.185 (n=264) | REJECTED | sim_below_estimate(742786119558<6538494789800), simulated_net_nonpositive, p_lower_below_threshold(0.19<0.75) |
| 69216629 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 3.263526 USDC | 0.009311 USDC | 0.000000 USDC | 0.004346 USDC | 0.004965 USDC (0.0046 €) | — | 15.21 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.002249 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0045 €) | -0.000002 WETH | 15.20 | 0.185 (n=264) | REJECTED | sim_below_estimate(759769429477<6424966420809), simulated_net_nonpositive, p_lower_below_threshold(0.19<0.75) |
| 69246741 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 89.543910 USDC | 0.009277 USDC | 0.000000 USDC | 0.004381 USDC | 0.004896 USDC (0.0045 €) | — | 0.55 | 0.294 (n=1770) | REJECTED | below_safety_margin(4896<17908), p_lower_below_threshold(0.29<0.75) |
| 69246742 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 89.543910 USDC | 0.009277 USDC | 0.000000 USDC | 0.004381 USDC | 0.004896 USDC (0.0045 €) | — | 0.55 | 0.294 (n=1770) | REJECTED | below_safety_margin(4896<17908), p_lower_below_threshold(0.29<0.75) |
| 69246743 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 89.543910 USDC | 0.009277 USDC | 0.000000 USDC | 0.004381 USDC | 0.004896 USDC (0.0045 €) | — | 0.55 | 0.294 (n=1770) | REJECTED | below_safety_margin(4896<17908), p_lower_below_threshold(0.29<0.75) |
| 69246744 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 89.543910 USDC | 0.009277 USDC | 0.000000 USDC | 0.004381 USDC | 0.004896 USDC (0.0045 €) | — | 0.55 | 0.294 (n=1770) | REJECTED | below_safety_margin(4896<17908), p_lower_below_threshold(0.29<0.75) |
| 69246745 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 89.543910 USDC | 0.009277 USDC | 0.000000 USDC | 0.004381 USDC | 0.004896 USDC (0.0045 €) | — | 0.55 | 0.294 (n=1770) | REJECTED | below_safety_margin(4896<17908), p_lower_below_threshold(0.29<0.75) |
| 69246741 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.066931 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0045 €) | — | 0.50 | 0.294 (n=1770) | REJECTED | below_safety_margin(3333073173594<13386273100332), p_lower_below_threshold(0.29<0.75) |
| 69246742 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.066931 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0045 €) | — | 0.50 | 0.294 (n=1770) | REJECTED | below_safety_margin(3333073173594<13386273100332), p_lower_below_threshold(0.29<0.75) |
| 69246743 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.066931 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0045 €) | — | 0.50 | 0.294 (n=1770) | REJECTED | below_safety_margin(3333073173594<13386273100332), p_lower_below_threshold(0.29<0.75) |
| 69246744 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.066931 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0045 €) | — | 0.50 | 0.294 (n=1770) | REJECTED | below_safety_margin(3333073173594<13386273100332), p_lower_below_threshold(0.29<0.75) |
| 69246745 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.066931 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0045 €) | — | 0.50 | 0.294 (n=1770) | REJECTED | below_safety_margin(3333073173594<13386273100332), p_lower_below_threshold(0.29<0.75) |
| 69216629 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 3.239665 USDC | 0.009186 USDC | 0.000000 USDC | 0.004346 USDC | 0.004840 USDC (0.0045 €) | — | 14.94 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69241124 | WETH→[aerodrome]→cbBTC→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH | 0.012533 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0044 €) | — | 2.65 | 0.367 (n=174) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.37<0.75) |
| 69216629 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.002249 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0044 €) | -0.000002 WETH | 14.81 | 0.185 (n=264) | REJECTED | sim_below_estimate(655982795818<6338736993929), simulated_net_nonpositive, p_lower_below_threshold(0.19<0.75) |
| 69241124 | USDC→[sushiswap_v3]→WETH→[aerodrome]→cbBTC→[pancakeswap_v3]→USDC | 18.006083 USDC | 0.008978 USDC | 0.000000 USDC | 0.004167 USDC | 0.004811 USDC (0.0044 €) | — | 2.67 | 0.367 (n=174) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.37<0.75) |
| 69246741 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.001845 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0044 €) | — | 0.54 | 0.294 (n=1770) | REJECTED | below_safety_margin(10<36), p_lower_below_threshold(0.29<0.75) |
| 69246742 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.001845 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0044 €) | — | 0.54 | 0.294 (n=1770) | REJECTED | below_safety_margin(10<36), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9250 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
