# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-18T00:36:51+00:00 ; durée 310.88 min ; blocs 71725881 → 71819130 (5290 vus)

## Connexion
- Requêtes RPC : 137875 ; erreurs : 388 ; latence p50/p95 : 631.4/1,759.1 ms
- Rafraîchissements d'état : 5290 ; âge des données au dernier bloc : 10.12 s ; changements de frais LP observés (pools à frais dynamiques) : 9432
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 4881 ; cycles déclenchés par événement : 1499 ; avance médiane sur le rafraîchissement multicall : 336 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,449.72 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 384 pools, 225 jetons, 11534 routes
- Par DEX : uniswap_v3 116, aerodrome 150, aerodrome_slipstream 82, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 129 (rejetés 2) → 534 jetons ; pools candidats 3501 (énumérés 231, par paires 0), mesurés 386, sous le plancher de 10000.0 $ : 2 → gardés 384 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1487.457992, 'cbBTC': 46073.699896, 'AERO': 0.352519}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,857,153 | 1,449.716287 | 71819160 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,224,442 | 0.032014 | 71819160 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,561,257 | 55.151449 | 71819160 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,846,215 | 0.032092 | 71819160 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,361,007 | 0.000022 | 71819160 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,352,803 | 1,448.325449 | 71819160 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,834,553 | 0.032026 | 71819160 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,510,693 | 1,448.200151 | 71819160 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,381,963 | 2.811613 | 71819160 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,381,920 | 0.999769 | 71819160 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,165,189 | 41,940.546796 | 71819160 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 262 | 1,765,788 | 1,448.004656 | 71819160 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,599,169 | 0.000022 | 71819160 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,344,952 | 1,176,574.977305 | 71819160 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2515 | 1,254,625 | 0.032078 | 71819160 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,248,621 | 55.232460 | 71819160 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,207,848 | 0.037772 | 71819160 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,122,848 | 0.868556 | 71819160 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | USDC/SEND | 3000 | 1,072,968 | 84.404481 | 71819160 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,041,066 | 17.046258 | 71819160 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,040,635 | 1,449.305253 | 71819160 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,016,216 | 0.000000 | 71819160 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 970,561 | 0.000022 | 71819160 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 963,856 | 0.005981 | 71819160 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 873,413 | 444.275360 | 71819160 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 790,464 | 13,891.336178 | 71819160 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 777,967 | 23.602214 | 71819160 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/AERO | 3000 | 771,713 | 4,082.185812 | 71819160 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 758,351 | 31,558,746.478316 | 71819160 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 727,059 | 0.000000 | 71819160 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 661,766 | 0.000022 | 71819160 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 655,169 | 578,877.375561 | 71819160 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 638,462 | 0.105829 | 71819160 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 631,374 | 22,772,621.772181 | 71819160 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 618,155 | 91.217164 | 71819160 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 610,399 | 0.034268 | 71819160 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | CRV/cbBTC | 3000 | 603,853 | 0.000003 | 71819160 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | WETH/MORPHO | 3000 | 603,839 | 1,002.279748 | 71819160 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | XDP/USDC | 100 | 597,713 | 0.010028 | 71819160 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 591,377 | 0.001642 | 71819160 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | USDC/USDT | 100 | 499,768 | 1.001330 | 71819160 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | TIG/USDC | 10000 | 495,829 | 0.301250 | 71819160 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 491,974 | 4,188,753.629379 | 71819160 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 490,448 | 0.799141 | 71819160 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | FLOCK/USDC | 3000 | 477,381 | 0.027323 | 71819160 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 428,580 | 4,094.851406 | 71819160 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 408,388 | 1,448.110268 | 71819160 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 405,086 | 576,833.100343 | 71819160 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 11 | 371,128 | 1.001359 | 71819160 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 363,383 | 1,452.047805 | 71819160 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 357,400 | 360.626400 | 71819160 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 341,187 | 0.000008 | 71819160 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 337,991 | 2.193159 | 71819160 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 314,735 | 0.041190 | 71819160 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71819160 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 283,486 | 2,813,370.768843 | 71819160 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | WETH/SPX | 10000 | 279,744 | 6,128.150248 | 71819160 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 8439 | 262,549 | 55.144997 | 71819160 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 259,019 | 30.729071 | 71819160 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 252,698 | 0.032012 | 71819160 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 6788 ; routes examinées : 78292792 ; candidats optimisés : 32016 ; net attendu > 0 : 0 ; dernier cycle 708.3 ms
- Rejets (moteur) : {'spread_below_threshold': 75979024, 'liquidity_below_min': 1369672, 'negative_expected_net': 32016, 'borrow_bound_too_small': 8006, 'unquotable': 1708, 'cycle_budget_exhausted': 17}
- Enregistrements de la session : 10405 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 10405} ; motifs de rejet : {'negative_expected_net': 10405}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 71764957 | WETH→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.017019 WETH | 0.000002 WETH | 0.000000 WETH | 0.000002 WETH | -0.0007 | -0.30 |
| 71764957 | cbBTC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.000387 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0008 | -0.52 |
| 71764957 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.000832 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0008 | -0.24 |
| 71764957 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.025623 WETH | 0.000002 WETH | 0.000000 WETH | 0.000002 WETH | -0.0009 | -0.25 |
| 71802363 | WETH→[sushiswap_v3]→USDC→[uniswap_v3]→WETH | 0.014815 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0011 | -0.56 |
| 71802363 | USDC→[uniswap_v3]→WETH→[sushiswap_v3]→USDC | 20.937364 USDC | 0.002575 USDC | 0.000000 USDC | 0.003761 USDC | -0.0011 | -0.57 |
| 71795713 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→cbBTC | 0.000110 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0013 | -2.73 |
| 71795743 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→cbBTC | 0.000110 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0013 | -2.73 |
| 71795684 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome]→cbBTC | 0.000110 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0013 | -2.73 |
| 71764957 | cbBTC→[aerodrome_slipstream]→AERO→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.000405 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0013 | -0.74 |

## Fiabilité et décision
- Observations ghost : 9337 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
