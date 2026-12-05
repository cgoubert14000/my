# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T23:05:56+00:00 ; durée 21.36 min ; blocs 66601476 → 66607880 (2306 vus)

## Connexion
- Requêtes RPC : 19187 ; erreurs : 0 ; latence p50/p95 : 104.8/862.1 ms
- Rafraîchissements d'état : 2306 ; âge des données au dernier bloc : 5.69 s ; changements de frais LP observés (pools à frais dynamiques) : 1192
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 5843 ; cycles déclenchés par événement : 1062 ; avance médiane sur le rafraîchissement multicall : 139 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,315.16 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 370 pools, 221 jetons, 11466 routes
- Par DEX : uniswap_v3 108, aerodrome 150, aerodrome_slipstream 77, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3515 (énumérés 227, par paires 0), mesurés 373, sous le plancher de 10000.0 $ : 3 → gardés 370 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1334.751448, 'cbBTC': 43476.048216, 'AERO': 0.312168}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 66,070,342 | 1,315.161052 | 66607881 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 16,760,483 | 0.030749 | 66607881 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 5,939,229 | 56.578283 | 66607881 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,534,518 | 0.030698 | 66607881 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,024,206 | 0.000023 | 66607881 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,877,127 | 1,317.730581 | 66607881 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,686,707 | 0.030756 | 66607881 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,339,487 | 3.245948 | 66607881 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,281,849 | 1,317.281558 | 66607881 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,252,126 | 0.997699 | 66607881 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 1,961,040 | 42,080.401269 | 66607881 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 115 | 1,663,270 | 1,317.238067 | 66607881 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,462,434 | 0.854833 | 66607881 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,315,653 | 0.000023 | 66607881 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,228,598 | 1,160,400.082037 | 66607881 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,228,526 | 0.030711 | 66607881 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,078,918 | 15.491036 | 66607881 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,040,833 | 89.696914 | 66607881 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,015,263 | 0.000000 | 66607881 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 994,531 | 56.343071 | 66607881 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v2 | WETH/USDC | 3000 | 993,307 | 1,315.733412 | 66607881 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | USDC/VVV | 3000 | 984,412 | 0.042984 | 66607881 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/cbBTC | 400 | 922,709 | 0.000023 | 66607881 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 832,582 | 0.005663 | 66607881 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 801,628 | 413.200992 | 66607881 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 752,404 | 13,442.460611 | 66607881 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 740,665 | 4,274.299747 | 66607881 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 686,910 | 31,519,992.870191 | 66607881 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 668,251 | 0.000023 | 66607881 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 658,688 | 98.763179 | 66607881 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 625,404 | 0.000000 | 66607881 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 621,151 | 509,495.357095 | 66607881 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 619,432 | 0.010935 | 66607881 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 596,439 | 22,040,571.320089 | 66607881 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 581,776 | 0.031880 | 66607881 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 571,371 | 0.001718 | 66607881 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | WETH/USDC | 3000 | 543,991 | 1,316.144774 | 66607881 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| pancakeswap_v3 | ELSA/USDC | 100 | 537,841 | 0.079051 | 66607881 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4600 | 498,972 | 39.796738 | 66607881 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 444,304 | 0.805933 | 66607881 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 430,223 | 4,477,731.230444 | 66607881 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 406,130 | 1,034.269533 | 66607881 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/AERO | 10000 | 397,902 | 4,306.018360 | 66607881 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 395,007 | 1,317.814166 | 66607881 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 391,558 | 506,211.197146 | 66607881 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | TIG/USDC | 10000 | 387,709 | 0.189485 | 66607881 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 385,496 | 0.020189 | 66607881 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | USDC/MAI (stable) | 3000 | 344,970 | 1.352240 | 66607881 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/UNI | 10000 | 337,068 | 355.131499 | 66607881 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 307,483 | 1.570210 | 66607881 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 306,436 | 0.000007 | 66607881 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 298,726 | 0.037107 | 66607881 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 298,082 | 1.002383 | 66607881 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | USDC/REPPO | 3000 | 272,103 | 153.287444 | 66607881 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome | WETH/SPX | 10000 | 265,729 | 5,991.645602 | 66607881 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 258,475 | 2,881,159.757766 | 66607881 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2718 | 257,621 | 56.565586 | 66607881 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 257,438 | 31.107626 | 66607881 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,749 | 0.700098 | 66607881 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 247,630 | 0.002707 | 66607881 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 3366 ; routes examinées : 38594556 ; candidats optimisés : 25212 ; net attendu > 0 : 0 ; dernier cycle 1394.9 ms
- Rejets (moteur) : {'spread_below_threshold': 36400926, 'liquidity_below_min': 1635066, 'negative_expected_net': 25212, 'borrow_bound_too_small': 4742, 'cycle_budget_exhausted': 2237}
- Enregistrements de la session : 2109 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 2109} ; motifs de rejet : {'negative_expected_net': 2109}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 66607375 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 2.268343 USDC | 0.000839 USDC | 0.000000 USDC | 0.002967 USDC | -0.0020 | -9.38 |
| 66607377 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 2.268343 USDC | 0.000839 USDC | 0.000000 USDC | 0.002967 USDC | -0.0020 | -9.38 |
| 66607376 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 2.268343 USDC | 0.000839 USDC | 0.000000 USDC | 0.002967 USDC | -0.0020 | -9.38 |
| 66607375 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.001764 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -9.17 |
| 66607377 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.001764 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -9.17 |
| 66607376 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.001764 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0020 | -9.17 |
| 66607371 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 2.268343 USDC | 0.000839 USDC | 0.000000 USDC | 0.002969 USDC | -0.0020 | -9.39 |
| 66607371 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 2.268343 USDC | 0.000839 USDC | 0.000000 USDC | 0.002969 USDC | -0.0020 | -9.39 |
| 66607372 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 2.268343 USDC | 0.000839 USDC | 0.000000 USDC | 0.002969 USDC | -0.0020 | -9.39 |
| 66607373 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 2.268343 USDC | 0.000839 USDC | 0.000000 USDC | 0.002969 USDC | -0.0020 | -9.39 |

## Fiabilité et décision
- Observations ghost : 9056 ; taux observé 0.245 ; borne inférieure crédible (0.9) 0.239 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.9% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
