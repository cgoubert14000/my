# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-14T03:56:34+00:00 ; durée 311.32 min ; blocs 70057659 → 70151054 (17811 vus)

## Connexion
- Requêtes RPC : 168850 ; erreurs : 10 ; latence p50/p95 : 475.8/1,598.8 ms
- Rafraîchissements d'état : 17811 ; âge des données au dernier bloc : 7.78 s ; changements de frais LP observés (pools à frais dynamiques) : 12362
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 22254 ; cycles déclenchés par événement : 8400 ; avance médiane sur le rafraîchissement multicall : 320 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,471.75 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 377 pools, 226 jetons, 10688 routes
- Par DEX : uniswap_v3 111, aerodrome 154, aerodrome_slipstream 77, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3505 (énumérés 230, par paires 0), mesurés 379, sous le plancher de 10000.0 $ : 2 → gardés 377 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1469.975403, 'cbBTC': 47784.691818, 'AERO': 0.340936}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,208,435 | 1,471.750427 | 70151078 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,632,590 | 0.031054 | 70151078 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,296,208 | 62.861350 | 70151078 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,039,302 | 0.031006 | 70151078 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,622,773 | 0.000021 | 70151078 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,294,096 | 1,473.602312 | 70151078 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,931,632 | 0.031053 | 70151078 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,530,959 | 1,473.052786 | 70151078 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,493,651 | 0.998748 | 70151078 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,373,845 | 2.923745 | 70151078 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,240,480 | 40,368.972861 | 70151078 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 123 | 1,756,119 | 1,473.097708 | 70151078 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,671,327 | 0.000021 | 70151078 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,355,603 | 1,193,638.612233 | 70151078 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,295,080 | 0.031019 | 70151078 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,155,368 | 62.935249 | 70151078 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,133,027 | 0.042631 | 70151078 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,096,845 | 0.862382 | 70151078 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,085,503 | 15.258923 | 70151078 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,047,734 | 1,472.033497 | 70151078 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,044,044 | 0.000000 | 70151078 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,040,702 | 89.719516 | 70151078 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 981,020 | 0.006010 | 70151078 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 959,987 | 0.000021 | 70151078 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 879,048 | 459.493184 | 70151078 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 804,724 | 14,820.204675 | 70151078 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 803,716 | 4,307.412952 | 70151078 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | USDC/SAPIEN | 6345 | 787,195 | 22.704817 | 70151078 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 757,462 | 32,848,490.510440 | 70151078 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 741,235 | 0.000000 | 70151078 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 701,084 | 0.000021 | 70151078 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 677,394 | 75.960672 | 70151078 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 672,712 | 0.117671 | 70151078 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/BRETT | 10000 | 669,624 | 567,314.062292 | 70151078 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 647,628 | 22,842,088.905136 | 70151078 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 629,376 | 0.035998 | 70151078 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 611,196 | 0.001601 | 70151078 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 597,972 | 0.010061 | 70151078 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 556,040 | 1,103.038286 | 70151078 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 497,808 | 0.799441 | 70151078 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 492,283 | 0.297278 | 70151078 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 489,519 | 4,357,826.673890 | 70151078 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 474,335 | 0.000003 | 70151078 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 457,531 | 0.025741 | 70151078 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 436,048 | 1.001465 | 70151078 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 435,206 | 1,473.603637 | 70151078 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 429,078 | 4,288.787454 | 70151078 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 415,051 | 563,898.953258 | 70151078 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/USDC | 3000 | 367,499 | 1,477.621047 | 70151078 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 365,140 | 367.082741 | 70151078 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 360,510 | 2.046806 | 70151078 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 340,388 | 0.000007 | 70151078 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 311,486 | 0.040344 | 70151078 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 301,167 | 1.355652 | 70151078 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 298,759 | 0.031056 | 70151078 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | USDC/USDT | 100 | 297,096 | 1.001510 | 70151078 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 291,436 | 6,238.052735 | 70151078 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 283,443 | 2,988,654.819546 | 70151078 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2730 | 272,395 | 62.853111 | 70151078 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 257,289 | 31.143735 | 70151078 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 26210 ; routes examinées : 280132480 ; candidats optimisés : 166786 ; net attendu > 0 : 5 ; dernier cycle 606.3 ms
- Rejets (moteur) : {'spread_below_threshold': 272043564, 'liquidity_below_min': 4771324, 'negative_expected_net': 166781, 'borrow_bound_too_small': 30146, 'unquotable': 7442, 'cycle_budget_exhausted': 563}
- Enregistrements de la session : 23363 ; net attendu > 0 : 5 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 23363} ; motifs de rejet : {'below_safety_margin': 5, 'negative_expected_net': 23358, 'p_lower_below_threshold': 5}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 70139827 | USDC→[uniswap_v3]→ELSA→[pancakeswap_v3]→USDC | 16.382590 USDC | 0.003703 USDC | 0.000000 USDC | 0.003322 USDC | 0.000381 USDC (0.0004 €) | — | 0.23 | 0.126 (n=407) | REJECTED | below_safety_margin(381<3276), p_lower_below_threshold(0.13<0.75) |
| 70139828 | USDC→[uniswap_v3]→ELSA→[pancakeswap_v3]→USDC | 16.382590 USDC | 0.003703 USDC | 0.000000 USDC | 0.003322 USDC | 0.000381 USDC (0.0004 €) | — | 0.23 | 0.126 (n=407) | REJECTED | below_safety_margin(381<3276), p_lower_below_threshold(0.13<0.75) |
| 70139828 | USDC→[uniswap_v3]→ELSA→[pancakeswap_v3]→USDC | 16.382590 USDC | 0.003703 USDC | 0.000000 USDC | 0.003322 USDC | 0.000381 USDC (0.0004 €) | — | 0.23 | 0.126 (n=407) | REJECTED | below_safety_margin(381<3276), p_lower_below_threshold(0.13<0.75) |
| 70139829 | USDC→[uniswap_v3]→ELSA→[pancakeswap_v3]→USDC | 16.382590 USDC | 0.003703 USDC | 0.000000 USDC | 0.003322 USDC | 0.000381 USDC (0.0004 €) | — | 0.23 | 0.126 (n=407) | REJECTED | below_safety_margin(381<3276), p_lower_below_threshold(0.13<0.75) |
| 70139830 | USDC→[uniswap_v3]→ELSA→[pancakeswap_v3]→USDC | 16.382590 USDC | 0.003703 USDC | 0.000000 USDC | 0.003322 USDC | 0.000381 USDC (0.0004 €) | — | 0.23 | 0.126 (n=407) | REJECTED | below_safety_margin(381<3276), p_lower_below_threshold(0.13<0.75) |

## Fiabilité et décision
- Observations ghost : 9252 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
