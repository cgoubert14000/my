# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-24T15:43:31+00:00 ; durée 21.2 min ; blocs 74676795 → 74683151 (2270 vus)

## Connexion
- Requêtes RPC : 18702 ; erreurs : 0 ; latence p50/p95 : 152.9/871.1 ms
- Rafraîchissements d'état : 2270 ; âge des données au dernier bloc : 6.81 s ; changements de frais LP observés (pools à frais dynamiques) : 1191
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 546 ; cycles déclenchés par événement : 173 ; avance médiane sur le rafraîchissement multicall : 157 ms
- Gaz : base fee 0.005871 gwei ; prix ETH (pool le plus profond) : 1,580.35 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 220 jetons, 11474 routes
- Par DEX : uniswap_v3 119, aerodrome 147, aerodrome_slipstream 77, pancakeswap_v3 27, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3470 (énumérés 223, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1578.471671, 'cbBTC': 49356.497258, 'AERO': 0.395786}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,133,664 | 1,580.353207 | 74683167 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 25,299,478 | 0.032014 | 74683167 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,730,402 | 47.207071 | 74683167 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,666,675 | 0.032091 | 74683167 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,954,146 | 1,579.108454 | 74683167 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,793,553 | 0.000020 | 74683167 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,764,671 | 1,578.427441 | 74683167 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,675,383 | 0.032013 | 74683167 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,596,899 | 0.999499 | 74683167 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,432,415 | 2.532276 | 74683167 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,253,717 | 45,995.780819 | 74683167 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 270 | 1,875,272 | 1,578.735082 | 74683167 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,833,833 | 0.000020 | 74683167 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,356,539 | 0.865212 | 74683167 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,349,309 | 47.053482 | 74683167 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2520 | 1,348,278 | 0.032076 | 74683167 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,339,576 | 0.029802 | 74683167 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | WETH/FAI | 10000 | 1,331,846 | 1,425,830.768597 | 74683167 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,118,695 | 14.142515 | 74683167 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,086,539 | 1,579.324261 | 74683167 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,066,435 | 0.000000 | 74683167 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,060,721 | 86.364835 | 74683167 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 1,005,300 | 0.005622 | 74683167 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 520 | 1,001,343 | 0.000020 | 74683167 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 938,129 | 466.894233 | 74683167 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | DRB/WETH | 10000 | 920,505 | 0.000000 | 74683167 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/AERO | 3000 | 858,130 | 3,993.714888 | 74683167 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 846,110 | 14,586.458160 | 74683167 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 826,520 | 31,333,548.710255 | 74683167 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4605 | 813,573 | 22.328264 | 74683167 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 727,094 | 0.000020 | 74683167 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 713,622 | 580,247.957957 | 74683167 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 694,344 | 22,310,870.349403 | 74683167 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 687,215 | 0.013160 | 74683167 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 645,413 | 0.037476 | 74683167 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/MORPHO | 3000 | 644,841 | 1,047.938213 | 74683167 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 644,225 | 0.001639 | 74683167 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | TIG/USDC | 10000 | 596,058 | 0.434189 | 74683167 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | USDC/NOCK | 3000 | 592,512 | 99.283594 | 74683167 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 577,189 | 0.087553 | 74683167 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 573,073 | 0.000003 | 74683167 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 535,030 | 0.797874 | 74683167 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 533,168 | 4,245,742.294389 | 74683167 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 515,737 | 1.000754 | 74683167 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 479,681 | 0.027451 | 74683167 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 467,531 | 3,974.825387 | 74683167 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 441,487 | 576,859.435513 | 74683167 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 430,095 | 1,579.115866 | 74683167 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 411,411 | 351.139870 | 74683167 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 11 | 385,602 | 1.000751 | 74683167 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| uniswap_v3 | WETH/cbZEC | 10000 | 383,214 | 2.048427 | 74683167 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | WETH/USDC | 3000 | 374,343 | 1,582.683035 | 74683167 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 366,610 | 0.000008 | 74683167 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 322,775 | 0.331617 | 74683167 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | AWE/USDC | 3000 | 319,482 | 0.042442 | 74683167 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 297,308 | 5,839.436209 | 74683167 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | EURC/USDC | 500 | 293,337 | 1.071198 | 74683167 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | USDC/MAI (stable) | 3000 | 293,189 | 1.361146 | 74683167 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 291,055 | 3,303,726.758412 | 74683167 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 288,526 | 0.032015 | 74683167 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 2442 ; routes examinées : 28019508 ; candidats optimisés : 19261 ; net attendu > 0 : 10 ; dernier cycle 275.4 ms
- Rejets (moteur) : {'spread_below_threshold': 27211408, 'liquidity_below_min': 470697, 'negative_expected_net': 19251, 'borrow_bound_too_small': 3388, 'cycle_budget_exhausted': 165}
- Enregistrements de la session : 1741 ; net attendu > 0 : 10 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 1741} ; motifs de rejet : {'below_safety_margin': 10, 'negative_expected_net': 1731, 'reliability_not_demonstrated': 10}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 74683147 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 20.520013 USDC | 0.007121 USDC | 0.000000 USDC | 0.004114 USDC | 0.003007 USDC (0.0028 €) | — | 1.47 | 0.310 (n=23) | REJECTED | below_safety_margin(3007<4104), reliability_not_demonstrated |
| 74683148 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 20.520013 USDC | 0.007121 USDC | 0.000000 USDC | 0.004114 USDC | 0.003007 USDC (0.0028 €) | — | 1.47 | 0.310 (n=23) | REJECTED | below_safety_margin(3007<4104), reliability_not_demonstrated |
| 74683149 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 20.520013 USDC | 0.007121 USDC | 0.000000 USDC | 0.004114 USDC | 0.003007 USDC (0.0028 €) | — | 1.47 | 0.310 (n=23) | REJECTED | below_safety_margin(3007<4104), reliability_not_demonstrated |
| 74683150 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 20.520013 USDC | 0.007121 USDC | 0.000000 USDC | 0.004114 USDC | 0.003007 USDC (0.0028 €) | — | 1.47 | 0.310 (n=23) | REJECTED | below_safety_margin(3007<4104), reliability_not_demonstrated |
| 74683151 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 20.520013 USDC | 0.007121 USDC | 0.000000 USDC | 0.004114 USDC | 0.003007 USDC (0.0028 €) | — | 1.47 | 0.310 (n=23) | REJECTED | below_safety_margin(3007<4104), reliability_not_demonstrated |
| 74683147 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000419 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0027 €) | — | 1.43 | 0.310 (n=23) | REJECTED | below_safety_margin(6<8), reliability_not_demonstrated |
| 74683148 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000419 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0027 €) | — | 1.43 | 0.310 (n=23) | REJECTED | below_safety_margin(6<8), reliability_not_demonstrated |
| 74683149 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000419 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0027 €) | — | 1.43 | 0.310 (n=23) | REJECTED | below_safety_margin(6<8), reliability_not_demonstrated |
| 74683150 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000419 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0027 €) | — | 1.43 | 0.310 (n=23) | REJECTED | below_safety_margin(6<8), reliability_not_demonstrated |
| 74683151 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000419 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0027 €) | — | 1.43 | 0.310 (n=23) | REJECTED | below_safety_margin(6<8), reliability_not_demonstrated |

## Fiabilité et décision
- Observations ghost : 9427 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
