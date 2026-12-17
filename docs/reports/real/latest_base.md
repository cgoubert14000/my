# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-17T09:59:19+00:00 ; durée 134.28 min ; blocs 71515614 → 71555901 (10104 vus)

## Connexion
- Requêtes RPC : 97751 ; erreurs : 60 ; latence p50/p95 : 690.6/1,405.9 ms
- Rafraîchissements d'état : 10104 ; âge des données au dernier bloc : 6.7 s ; changements de frais LP observés (pools à frais dynamiques) : 4249
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 16897 ; cycles déclenchés par événement : 4953 ; avance médiane sur le rafraîchissement multicall : 217 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,409.25 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 222 jetons, 11466 routes
- Par DEX : uniswap_v3 117, aerodrome 147, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 126 (rejetés 2) → 531 jetons ; pools candidats 3497 (énumérés 227, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1404.532098, 'cbBTC': 45210.35625, 'AERO': 0.333424}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,178,939 | 1,409.252945 | 71555910 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,090,212 | 0.031304 | 71555910 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,469,648 | 53.602036 | 71555910 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,906,228 | 0.031368 | 71555910 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,136,392 | 1,406.896346 | 71555910 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,925,038 | 0.000022 | 71555910 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,813,983 | 0.031300 | 71555916 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,458,053 | 1,406.290422 | 71555916 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,368,777 | 0.998527 | 71555910 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,307,812 | 3.006709 | 71555910 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,104,675 | 41,943.799743 | 71555910 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,721,357 | 1,406.385817 | 71555910 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,568,135 | 0.000022 | 71555910 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,355,249 | 0.872858 | 71555910 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,316,633 | 1,160,155.173141 | 71555910 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,237,132 | 0.031367 | 71555910 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,222,636 | 0.038062 | 71555910 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,212,460 | 53.656368 | 71555910 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,073,478 | 84.324429 | 71555910 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,057,060 | 16.361886 | 71555910 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,025,840 | 1,409.400429 | 71555910 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 995,369 | 0.000000 | 71555910 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 976,450 | 0.006284 | 71555910 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 472 | 965,454 | 0.000022 | 71555910 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 852,821 | 434.366905 | 71555910 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 785,701 | 13,871.480986 | 71555910 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4555 | 770,979 | 23.888244 | 71555910 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 732,063 | 32,038,844.020851 | 71555910 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | WETH/AERO | 3000 | 731,006 | 4,232.242886 | 71555910 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 712,516 | 0.000000 | 71555910 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 666,714 | 0.000022 | 71555910 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | ELSA/USDC | 100 | 649,879 | 0.109571 | 71555919 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/BRETT | 10000 | 644,314 | 559,439.942239 | 71555910 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 625,892 | 22,014,229.963992 | 71555910 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 611,534 | 93.203107 | 71555910 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | XDP/USDC | 100 | 604,302 | 0.010240 | 71555910 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 598,646 | 0.033253 | 71555910 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 589,217 | 0.001649 | 71555910 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 584,859 | 998.988049 | 71555910 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | CRV/cbBTC | 3000 | 575,105 | 0.000003 | 71555910 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 497,534 | 1.000938 | 71555910 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | TIG/USDC | 10000 | 480,734 | 0.283429 | 71555910 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 477,215 | 4,206,662.572433 | 71555910 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 476,766 | 0.799116 | 71555910 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | FLOCK/USDC | 3000 | 471,973 | 0.026876 | 71555910 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 408,643 | 4,200.248964 | 71555910 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 401,845 | 1,406.177911 | 71555912 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 400,826 | 556,598.923556 | 71555910 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 11 | 371,212 | 1.001025 | 71555910 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 358,401 | 1,407.889763 | 71555910 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 353,855 | 355.618418 | 71555910 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 335,722 | 2.124696 | 71555910 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 328,924 | 0.000007 | 71555910 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 322,762 | 0.043318 | 71555910 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71555910 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | WETH/VVV | 8409 | 275,288 | 53.610902 | 71555910 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | WETH/SPX | 10000 | 274,934 | 5,995.256183 | 71555910 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/TALNT | 3000 | 258,523 | 30.847096 | 71555910 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| uniswap_v3 | WETH/USDC | 100 | 258,024 | 1,406.417054 | 71555910 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| uniswap_v3 | WETH/DEGEN | 3000 | 252,642 | 3,025,523.203975 | 71555910 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |

## Recherche d'opportunités
- Cycles : 15056 ; routes examinées : 172632096 ; candidats optimisés : 119129 ; net attendu > 0 : 0 ; dernier cycle 1922.6 ms
- Rejets (moteur) : {'spread_below_threshold': 168082858, 'liquidity_below_min': 2510155, 'negative_expected_net': 119129, 'cycle_budget_exhausted': 29481, 'borrow_bound_too_small': 15245, 'unquotable': 11397}
- Enregistrements de la session : 24204 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 24204} ; motifs de rejet : {'negative_expected_net': 24204}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 71521213 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.003225 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0021 | -5.07 |
| 71521214 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.003225 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0021 | -5.07 |
| 71521215 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.003225 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0021 | -5.07 |
| 71521215 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.003225 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0021 | -5.07 |
| 71521216 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.003225 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0021 | -5.07 |
| 71521217 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.003225 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0021 | -5.07 |
| 71521217 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.003225 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0021 | -5.07 |
| 71521213 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 4.458733 USDC | 0.000857 USDC | 0.000000 USDC | 0.003156 USDC | -0.0021 | -5.16 |
| 71521214 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 4.458733 USDC | 0.000857 USDC | 0.000000 USDC | 0.003156 USDC | -0.0021 | -5.16 |
| 71521215 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 4.458733 USDC | 0.000857 USDC | 0.000000 USDC | 0.003156 USDC | -0.0021 | -5.16 |

## Fiabilité et décision
- Observations ghost : 9328 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
