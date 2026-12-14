# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-14T04:15:18+00:00 ; durée 330.06 min ; blocs 70057659 → 70156677 (18868 vus)

## Connexion
- Requêtes RPC : 179114 ; erreurs : 10 ; latence p50/p95 : 442.1/1,652.8 ms
- Rafraîchissements d'état : 18868 ; âge des données au dernier bloc : 7.46 s ; changements de frais LP observés (pools à frais dynamiques) : 13108
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 23497 ; cycles déclenchés par événement : 8933 ; avance médiane sur le rafraîchissement multicall : 312 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,471.75 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 377 pools, 226 jetons, 10688 routes
- Par DEX : uniswap_v3 111, aerodrome 154, aerodrome_slipstream 77, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3505 (énumérés 230, par paires 0), mesurés 379, sous le plancher de 10000.0 $ : 2 → gardés 377 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1469.975403, 'cbBTC': 47784.691818, 'AERO': 0.340936}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,176,193 | 1,471.752278 | 70156699 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,607,774 | 0.031100 | 70156699 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,291,005 | 62.965733 | 70156699 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,033,206 | 0.031023 | 70156699 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,618,444 | 0.000021 | 70156699 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,394,109 | 1,471.432290 | 70156699 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,928,799 | 0.031109 | 70156699 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,530,971 | 1,470.821233 | 70156699 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,489,950 | 0.998748 | 70156699 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,374,642 | 2.921784 | 70156699 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,238,704 | 40,433.121107 | 70156699 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 146 | 1,763,694 | 1,470.997719 | 70156699 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,669,609 | 0.000021 | 70156699 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,355,604 | 1,193,638.612233 | 70156699 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2510 | 1,294,000 | 0.031037 | 70156699 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,154,550 | 62.935249 | 70156699 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,133,512 | 0.042812 | 70156699 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,096,845 | 0.862382 | 70156699 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,087,662 | 15.180850 | 70156699 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,047,735 | 1,472.258824 | 70156699 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,044,596 | 0.000000 | 70156699 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,040,702 | 89.719516 | 70156699 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 991,205 | 0.006085 | 70156699 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 460 | 958,713 | 0.000021 | 70156699 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 879,294 | 458.939784 | 70156699 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 804,460 | 14,782.547754 | 70156699 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 804,108 | 4,302.758279 | 70156699 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | USDC/SAPIEN | 4585 | 762,734 | 23.775075 | 70156699 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 757,492 | 32,844,907.655365 | 70156699 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 741,233 | 0.000000 | 70156699 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 700,132 | 0.000021 | 70156699 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 677,374 | 75.965123 | 70156699 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 673,906 | 0.118127 | 70156699 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/BRETT | 10000 | 669,907 | 566,613.220229 | 70156699 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 648,222 | 22,819,988.514863 | 70156699 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 629,708 | 0.036029 | 70156699 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 610,974 | 0.001605 | 70156699 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 597,799 | 0.010056 | 70156699 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 556,416 | 1,101.775535 | 70156699 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 497,809 | 0.799441 | 70156699 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 492,283 | 0.297278 | 70156699 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 489,340 | 4,361,043.634444 | 70156699 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 473,636 | 0.000003 | 70156699 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 458,171 | 0.025793 | 70156699 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 436,048 | 1.001439 | 70156699 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 435,207 | 1,471.479756 | 70156699 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 429,222 | 4,288.787454 | 70156699 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4064 | 415,321 | 563,167.299504 | 70156699 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/USDC | 3000 | 367,499 | 1,475.141877 | 70156699 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 365,140 | 367.082741 | 70156699 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 360,418 | 2.047527 | 70156699 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 340,269 | 0.000007 | 70156699 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 311,486 | 0.040344 | 70156699 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 301,167 | 1.355652 | 70156699 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 298,415 | 0.031099 | 70156699 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | USDC/USDT | 100 | 297,096 | 1.001510 | 70156699 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 291,436 | 6,238.052735 | 70156699 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 283,583 | 2,985,894.296298 | 70156699 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2709 | 272,211 | 62.972351 | 70156699 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 257,291 | 31.143307 | 70156699 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 27800 ; routes examinées : 297126400 ; candidats optimisés : 179512 ; net attendu > 0 : 5 ; dernier cycle 493.4 ms
- Rejets (moteur) : {'spread_below_threshold': 288524535, 'liquidity_below_min': 5056222, 'negative_expected_net': 179507, 'borrow_bound_too_small': 31996, 'unquotable': 8234, 'cycle_budget_exhausted': 563}
- Enregistrements de la session : 27199 ; net attendu > 0 : 5 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 27199} ; motifs de rejet : {'below_safety_margin': 5, 'negative_expected_net': 27194, 'p_lower_below_threshold': 5}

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
