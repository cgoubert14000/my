# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-07T21:29:25+00:00 ; durée 45.58 min ; blocs 67429248 → 67442906 (2687 vus)

## Connexion
- Requêtes RPC : 29053 ; erreurs : 0 ; latence p50/p95 : 388.9/1,220.7 ms
- Rafraîchissements d'état : 2687 ; âge des données au dernier bloc : 8.54 s ; changements de frais LP observés (pools à frais dynamiques) : 1582
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 4320 ; cycles déclenchés par événement : 1662 ; avance médiane sur le rafraîchissement multicall : 369 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,450.01 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 230 jetons, 11432 routes
- Par DEX : uniswap_v3 113, aerodrome 155, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3535 (énumérés 234, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1457.456073, 'cbBTC': 47718.479989, 'AERO': 0.320324}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,509,512 | 1,450.011537 | 67442928 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,197,636 | 0.030530 | 67442928 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,778,124 | 0.030569 | 67442928 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,420,211 | 58.816181 | 67442928 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,361,930 | 0.000021 | 67442928 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,205,313 | 1,453.645601 | 67442928 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,957,388 | 0.030530 | 67442928 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,508,114 | 0.996021 | 67442928 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,482,720 | 1,453.726558 | 67442928 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,365,767 | 3.127202 | 67442928 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,148,110 | 42,629.523233 | 67442928 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 262 | 1,845,750 | 1,453.443027 | 67442928 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,513,510 | 0.000021 | 67442928 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,778 | 0.853279 | 67442928 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,351,822 | 1,165,126.146431 | 67442928 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,341,159 | 0.030553 | 67442928 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,121,118 | 14.050631 | 67442928 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,100,076 | 58.678324 | 67442928 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,095,824 | 0.040507 | 67442928 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,085,612 | 0.000000 | 67442928 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,039,052 | 1,450.255339 | 67442928 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,035,219 | 90.672389 | 67442928 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,030,148 | 0.000021 | 67442928 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 899,486 | 0.005528 | 67442928 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 876,864 | 432.389410 | 67442928 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 819,659 | 14,166.763496 | 67442928 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 780,134 | 4,541.817957 | 67442928 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 760,480 | 31,182,940.767832 | 67442928 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 722,412 | 0.014571 | 67442928 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 705,520 | 0.000021 | 67442928 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 691,713 | 495,705.540860 | 67442928 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 677,431 | 0.000000 | 67442928 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome | USDC/NOCK | 3000 | 651,942 | 82.007610 | 67442928 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 649,461 | 0.110061 | 67442928 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 648,116 | 22,583,842.157203 | 67442928 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 621,314 | 0.001647 | 67442928 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 605,671 | 0.033878 | 67442928 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4510 | 570,119 | 34.161432 | 67442928 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 503,413 | 1,120.756782 | 67442928 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 490,688 | 0.802267 | 67442928 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 489,823 | 0.295290 | 67442928 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 474,779 | 4,486,322.382243 | 67442928 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 472,306 | 1,452.451649 | 67442928 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 438,018 | 496,992.320459 | 67442928 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | FLOCK/USDC | 3000 | 431,024 | 0.023600 | 67442928 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 429,241 | 1,453.595653 | 67442928 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 424,780 | 4,517.834658 | 67442928 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 361,288 | 370.693036 | 67442928 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 342,327 | 1.968158 | 67442928 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,879 | 1.348427 | 67442928 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 329,455 | 0.000007 | 67442928 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 308,789 | 0.039648 | 67442928 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 301,176 | 5,669.797964 | 67442928 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/USDT | 100 | 300,282 | 1.002797 | 67442928 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/DEGEN | 3000 | 287,987 | 2,811,317.509777 | 67442928 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2715 | 287,626 | 58.803567 | 67442928 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,408 | 31.358236 | 67442928 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,916 | 0.002846 | 67442928 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67442928 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/ADS | 3000 | 235,547 | 5,216.867506 | 67442928 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |

## Recherche d'opportunités
- Cycles : 4348 ; routes examinées : 49706336 ; candidats optimisés : 174800 ; net attendu > 0 : 87 ; dernier cycle 268.3 ms
- Rejets (moteur) : {'spread_below_threshold': 48078516, 'liquidity_below_min': 1016214, 'negative_expected_net': 174713, 'unquotable': 92006, 'borrow_bound_too_small': 15579, 'cycle_budget_exhausted': 148}
- Enregistrements de la session : 105675 ; net attendu > 0 : 87 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 105675} ; motifs de rejet : {'below_safety_margin': 87, 'negative_expected_net': 105588, 'p_lower_below_threshold': 79, 'reliability_not_demonstrated': 8}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67437700 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.327736 WETH | 0.000019 WETH | 0.000000 WETH | 0.000003 WETH | 0.000016 WETH (0.0211 €) | — | 0.48 | 0.291 (n=1757) | REJECTED | below_safety_margin(15743512497194<65547127819611), p_lower_below_threshold(0.29<0.75) |
| 67437700 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.327736 WETH | 0.000019 WETH | 0.000000 WETH | 0.000003 WETH | 0.000016 WETH (0.0211 €) | — | 0.48 | 0.291 (n=1757) | REJECTED | below_safety_margin(15743512497194<65547127819611), p_lower_below_threshold(0.29<0.75) |
| 67437700 | cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.009974 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0210 €) | — | 0.48 | 0.291 (n=1757) | REJECTED | below_safety_margin(48<199), p_lower_below_threshold(0.29<0.75) |
| 67437700 | cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.009974 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0210 €) | — | 0.48 | 0.291 (n=1757) | REJECTED | below_safety_margin(48<199), p_lower_below_threshold(0.29<0.75) |
| 67437700 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 537.031621 USDC | 0.027040 USDC | 0.000000 USDC | 0.004387 USDC | 0.022653 USDC (0.0208 €) | — | 0.42 | 0.291 (n=1757) | REJECTED | below_safety_margin(22653<107406), p_lower_below_threshold(0.29<0.75) |
| 67437700 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 537.031621 USDC | 0.027040 USDC | 0.000000 USDC | 0.004387 USDC | 0.022653 USDC (0.0208 €) | — | 0.42 | 0.291 (n=1757) | REJECTED | below_safety_margin(22653<107406), p_lower_below_threshold(0.29<0.75) |
| 67437700 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.172742 WETH | 0.000016 WETH | 0.000000 WETH | 0.000002 WETH | 0.000014 WETH (0.0183 €) | — | 0.79 | 0.104 (n=129) | REJECTED | below_safety_margin(13682481167295<34548386046689), p_lower_below_threshold(0.10<0.75) |
| 67437700 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.172742 WETH | 0.000016 WETH | 0.000000 WETH | 0.000002 WETH | 0.000014 WETH (0.0183 €) | — | 0.79 | 0.104 (n=129) | REJECTED | below_safety_margin(13682481167295<34548386046689), p_lower_below_threshold(0.10<0.75) |
| 67437701 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.172740 WETH | 0.000016 WETH | 0.000000 WETH | 0.000002 WETH | 0.000014 WETH (0.0183 €) | — | 0.79 | 0.104 (n=129) | REJECTED | below_safety_margin(13682364795024<34548080430167), p_lower_below_threshold(0.10<0.75) |
| 67437701 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.172740 WETH | 0.000016 WETH | 0.000000 WETH | 0.000002 WETH | 0.000014 WETH (0.0183 €) | — | 0.79 | 0.104 (n=129) | REJECTED | below_safety_margin(13682364795024<34548080430167), p_lower_below_threshold(0.10<0.75) |
| 67437700 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 248.633820 USDC | 0.023133 USDC | 0.000000 USDC | 0.003279 USDC | 0.019854 USDC (0.0183 €) | — | 0.80 | 0.104 (n=129) | REJECTED | below_safety_margin(19854<49726), p_lower_below_threshold(0.10<0.75) |
| 67437700 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 248.633820 USDC | 0.023133 USDC | 0.000000 USDC | 0.003279 USDC | 0.019854 USDC (0.0183 €) | — | 0.80 | 0.104 (n=129) | REJECTED | below_safety_margin(19854<49726), p_lower_below_threshold(0.10<0.75) |
| 67437701 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 248.633820 USDC | 0.023133 USDC | 0.000000 USDC | 0.003279 USDC | 0.019854 USDC (0.0183 €) | — | 0.80 | 0.104 (n=129) | REJECTED | below_safety_margin(19854<49726), p_lower_below_threshold(0.10<0.75) |
| 67437701 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 248.633820 USDC | 0.023133 USDC | 0.000000 USDC | 0.003279 USDC | 0.019854 USDC (0.0183 €) | — | 0.80 | 0.104 (n=129) | REJECTED | below_safety_margin(19854<49726), p_lower_below_threshold(0.10<0.75) |
| 67440661 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.016806 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0044 €) | — | 1.96 | 0.366 (n=172) | REJECTED | below_safety_margin(3290260730934<3361130617338), p_lower_below_threshold(0.37<0.75) |
| 67440661 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 24.056486 USDC | 0.008951 USDC | 0.000000 USDC | 0.004202 USDC | 0.004749 USDC (0.0044 €) | — | 1.97 | 0.366 (n=172) | REJECTED | below_safety_margin(4749<4811), p_lower_below_threshold(0.37<0.75) |
| 67437702 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.062270 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0026 €) | — | 0.31 | 0.291 (n=1757) | REJECTED | below_safety_margin(1935374101050<12453900170576), p_lower_below_threshold(0.29<0.75) |
| 67437702 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.062270 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0026 €) | — | 0.31 | 0.291 (n=1757) | REJECTED | below_safety_margin(1935374101050<12453900170576), p_lower_below_threshold(0.29<0.75) |
| 67437700 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.062270 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0026 €) | — | 0.31 | 0.291 (n=1757) | REJECTED | below_safety_margin(1935082684666<12453900228859), p_lower_below_threshold(0.29<0.75) |
| 67437700 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.062270 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0026 €) | — | 0.31 | 0.291 (n=1757) | REJECTED | below_safety_margin(1935082684666<12453900228859), p_lower_below_threshold(0.29<0.75) |
| 67437701 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.062270 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0026 €) | — | 0.31 | 0.291 (n=1757) | REJECTED | below_safety_margin(1935034246474<12453900238546), p_lower_below_threshold(0.29<0.75) |
| 67437701 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.062270 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0026 €) | — | 0.31 | 0.291 (n=1757) | REJECTED | below_safety_margin(1935034246474<12453900238546), p_lower_below_threshold(0.29<0.75) |
| 67437700 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 90.984230 USDC | 0.007004 USDC | 0.000000 USDC | 0.004387 USDC | 0.002617 USDC (0.0024 €) | — | 0.29 | 0.291 (n=1757) | REJECTED | below_safety_margin(2617<18196), p_lower_below_threshold(0.29<0.75) |
| 67437700 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 90.984230 USDC | 0.007004 USDC | 0.000000 USDC | 0.004387 USDC | 0.002617 USDC (0.0024 €) | — | 0.29 | 0.291 (n=1757) | REJECTED | below_safety_margin(2617<18196), p_lower_below_threshold(0.29<0.75) |
| 67437701 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 90.984230 USDC | 0.007004 USDC | 0.000000 USDC | 0.004387 USDC | 0.002617 USDC (0.0024 €) | — | 0.29 | 0.291 (n=1757) | REJECTED | below_safety_margin(2617<18196), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9161 ; taux observé 0.249 ; borne inférieure crédible (0.9) 0.243 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.3% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
