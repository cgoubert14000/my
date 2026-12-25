# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-25T17:09:35+00:00 ; durée 149.56 min ; blocs 75096099 → 75140956 (4609 vus)

## Connexion
- Requêtes RPC : 70936 ; erreurs : 0 ; latence p50/p95 : 730.2/1,558.7 ms
- Rafraîchissements d'état : 4609 ; âge des données au dernier bloc : 9.31 s ; changements de frais LP observés (pools à frais dynamiques) : 3591
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 5082 ; cycles déclenchés par événement : 1707 ; avance médiane sur le rafraîchissement multicall : 191 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,575.15 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 378 pools, 219 jetons, 11732 routes
- Par DEX : uniswap_v3 118, aerodrome 148, aerodrome_slipstream 77, pancakeswap_v3 25, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3471 (énumérés 223, par paires 0), mesurés 381, sous le plancher de 10000.0 $ : 3 → gardés 378 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1579.945342, 'cbBTC': 49472.253663, 'AERO': 0.410868}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,874,403 | 1,575.147874 | 75140987 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,484,315 | 0.031843 | 75140987 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,595,435 | 48.577530 | 75140987 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,627,754 | 0.031893 | 75140987 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,964,538 | 1,575.873772 | 75140987 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,607,549 | 0.000020 | 75140987 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,800,628 | 1,576.097276 | 75140987 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,665,692 | 0.031833 | 75140987 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,602,238 | 0.999503 | 75140987 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,469,582 | 2.450668 | 75140987 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,208,980 | 47,562.825460 | 75140987 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 115 | 1,871,577 | 1,576.044991 | 75140987 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,828,817 | 0.000020 | 75140987 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,095 | 0.864008 | 75140987 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | USDC/VVV | 3000 | 1,346,573 | 0.030656 | 75140987 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,342,695 | 0.031878 | 75140987 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,317,120 | 1,448,301.662293 | 75140987 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,259,164 | 48.649587 | 75140987 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v2 | WETH/USDC | 3000 | 1,084,899 | 1,576.002404 | 75140987 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,071,804 | 15.784292 | 75140987 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,057,819 | 86.839425 | 75140987 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,055,749 | 0.000000 | 75140987 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 400 | 1,002,957 | 0.000020 | 75140987 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 984,752 | 0.005552 | 75140987 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 932,189 | 473.115564 | 75140987 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | DRB/WETH | 10000 | 880,729 | 0.000000 | 75140987 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/AERO | 3000 | 869,894 | 3,862.689076 | 75140987 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 841,284 | 14,836.439374 | 75140987 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 837,272 | 21.465317 | 75140987 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 816,066 | 32,559,329.221731 | 75140987 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 730,543 | 0.000020 | 75140987 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 710,662 | 581,758.292663 | 75140987 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 689,441 | 22,628,202.628109 | 75140987 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 669,049 | 0.012494 | 75140987 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 665,759 | 1,013.495629 | 75140987 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 655,856 | 0.038506 | 75140987 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 642,192 | 0.001622 | 75140987 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 591,378 | 0.091394 | 75140987 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | USDC/NOCK | 3000 | 589,120 | 100.430400 | 75140987 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 586,062 | 0.419657 | 75140987 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 540,417 | 0.000003 | 75140987 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 533,270 | 0.797868 | 75140987 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 531,739 | 4,241,641.947007 | 75140987 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 504,184 | 1.000589 | 75140987 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 482,912 | 0.027814 | 75140987 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 474,189 | 3,849.054415 | 75140987 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 452,856 | 1,576.121606 | 75140987 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 439,595 | 578,371.272886 | 75140987 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 408,631 | 353.100691 | 75140987 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 394,349 | 1.972979 | 75140987 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 8 | 386,222 | 1.000657 | 75140987 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 373,394 | 1,579.753008 | 75140987 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 372,732 | 0.000008 | 75140987 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 318,878 | 0.042282 | 75140987 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 317,192 | 0.321390 | 75140987 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| uniswap_v3 | EURC/USDC | 500 | 297,576 | 1.068834 | 75140987 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | WETH/SPX | 10000 | 294,411 | 5,915.770926 | 75140987 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,385 | 1.351522 | 75140987 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 288,891 | 0.031842 | 75140987 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | WETH/DEGEN | 3000 | 288,225 | 3,349,686.504912 | 75140987 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |

## Recherche d'opportunités
- Cycles : 6315 ; routes examinées : 74087580 ; candidats optimisés : 41905 ; net attendu > 0 : 5 ; dernier cycle 641.2 ms
- Rejets (moteur) : {'spread_below_threshold': 71717281, 'liquidity_below_min': 1384494, 'negative_expected_net': 41900, 'borrow_bound_too_small': 8285, 'unquotable': 2926, 'cycle_budget_exhausted': 1097}
- Enregistrements de la session : 10034 ; net attendu > 0 : 5 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 10034} ; motifs de rejet : {'below_safety_margin': 5, 'negative_expected_net': 10029, 'p_lower_below_threshold': 5}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 75101323 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→cbBTC | 0.000293 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0018 €) | — | 1.36 | 0.107 (n=34) | REJECTED | below_safety_margin(4<5), p_lower_below_threshold(0.11<0.75) |
| 75101323 | WETH→[aerodrome]→cbBTC→[pancakeswap_v3]→WETH | 0.007826 WETH | 0.000003 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0015 €) | — | 1.29 | 0.107 (n=34) | REJECTED | below_safety_margin(1008635737997<1565106624451), p_lower_below_threshold(0.11<0.75) |
| 75101323 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→cbBTC→[pancakeswap_v3]→USDC | 14.737749 USDC | 0.005214 USDC | 0.000000 USDC | 0.004534 USDC | 0.000680 USDC (0.0006 €) | — | 0.46 | 0.265 (n=106) | REJECTED | below_safety_margin(680<2947), p_lower_below_threshold(0.27<0.75) |
| 75101323 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome]→cbBTC | 0.000293 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0005 €) | — | 0.34 | 0.265 (n=106) | REJECTED | below_safety_margin(1<5), p_lower_below_threshold(0.27<0.75) |
| 75101323 | WETH→[aerodrome]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.007826 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0004 €) | — | 0.38 | 0.265 (n=106) | REJECTED | below_safety_margin(297780157229<1565106624451), p_lower_below_threshold(0.27<0.75) |

## Fiabilité et décision
- Observations ghost : 9430 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
