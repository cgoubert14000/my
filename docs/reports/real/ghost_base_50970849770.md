# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-22T07:08:02+00:00 ; durée 155.17 min ; blocs 73617954 → 73664509 (17307 vus)

## Connexion
- Requêtes RPC : 134838 ; erreurs : 0 ; latence p50/p95 : 157.8/835.0 ms
- Rafraîchissements d'état : 17307 ; âge des données au dernier bloc : 5.53 s ; changements de frais LP observés (pools à frais dynamiques) : 6689
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 23592 ; cycles déclenchés par événement : 7075 ; avance médiane sur le rafraîchissement multicall : 216 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,449.75 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 378 pools, 220 jetons, 11678 routes
- Par DEX : uniswap_v3 115, aerodrome 146, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3477 (énumérés 225, par paires 0), mesurés 380, sous le plancher de 10000.0 $ : 2 → gardés 378 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1500.259618, 'cbBTC': 45688.170989, 'AERO': 0.384484}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 66,736,889 | 1,449.749289 | 73664524 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,761,300 | 0.032385 | 73664524 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,929,656 | 49.440037 | 73664524 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,225,906 | 0.032446 | 73664524 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,653,299 | 0.000022 | 73664524 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,518,013 | 1,448.477685 | 73664524 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,549,317 | 1,449.137459 | 73664524 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,512,879 | 0.032390 | 73664524 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,374,132 | 2.687813 | 73664524 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,352,282 | 1.000003 | 73664524 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,144,025 | 42,772.964724 | 73664524 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,720,257 | 1,449.244177 | 73664524 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,666,038 | 0.000022 | 73664524 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,357,851 | 0.868367 | 73664524 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,289,270 | 1,280,457.865700 | 73664524 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,243,735 | 49.520037 | 73664524 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,235,282 | 0.033946 | 73664524 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2560 | 1,233,889 | 0.032428 | 73664524 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | USDC/SEND | 3000 | 1,063,284 | 85.948939 | 73664524 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,040,175 | 1,449.524575 | 73664524 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,015,675 | 18.247142 | 73664524 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 957,994 | 0.000000 | 73664524 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 922,261 | 0.005640 | 73664524 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 905,042 | 0.000022 | 73664524 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 860,309 | 476.131577 | 73664524 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 795,108 | 3,899.385679 | 73664524 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 765,804 | 0.000000 | 73664524 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 764,065 | 14,687.401606 | 73664524 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 757,808 | 31,521,055.887458 | 73664524 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 735,905 | 25.656148 | 73664524 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | XDP/USDC | 100 | 685,562 | 0.013088 | 73664524 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 653,593 | 0.000022 | 73664524 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 648,580 | 596,614.575104 | 73664524 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | QUID/USDC | 100 | 645,520 | 0.037507 | 73664524 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/MORPHO | 3000 | 613,777 | 949.199873 | 73664524 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | WETH/TOSHI | 10000 | 610,981 | 24,015,108.164175 | 73664524 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 595,203 | 0.092654 | 73664524 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | USDC/NOCK | 3000 | 591,250 | 99.708061 | 73664524 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 588,552 | 0.001664 | 73664524 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 551,041 | 0.000003 | 73664524 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 540,305 | 0.358103 | 73664524 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 490,843 | 0.797874 | 73664524 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 482,286 | 4,361,822.813870 | 73664524 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | USDC/USDT | 100 | 451,859 | 1.001819 | 73664524 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 442,870 | 0.024479 | 73664524 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 436,397 | 3,872.169764 | 73664524 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 404,759 | 1,449.033353 | 73664524 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4043 | 399,074 | 595,625.743059 | 73664524 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 380,285 | 345.620525 | 73664524 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 11 | 370,023 | 1.001890 | 73664524 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 362,550 | 1,450.630124 | 73664524 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 337,901 | 0.000008 | 73664524 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 317,008 | 0.041787 | 73664524 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 315,538 | 0.032383 | 73664524 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,959 | 1.362143 | 73664524 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/cbZEC | 10000 | 296,574 | 2.422614 | 73664524 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/MORPHO | 10000 | 282,810 | 0.649285 | 73664524 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| uniswap_v3 | WETH/DEGEN | 3000 | 278,295 | 3,050,799.127264 | 73664524 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | EURC/USDC | 500 | 271,893 | 1.067981 | 73664524 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | WETH/SPX | 10000 | 270,000 | 5,958.440860 | 73664524 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |

## Recherche d'opportunités
- Cycles : 24381 ; routes examinées : 284721318 ; candidats optimisés : 127030 ; net attendu > 0 : 0 ; dernier cycle 1219.7 ms
- Rejets (moteur) : {'spread_below_threshold': 275209901, 'liquidity_below_min': 5322852, 'unquotable': 536382, 'negative_expected_net': 127030, 'borrow_bound_too_small': 24381, 'cycle_budget_exhausted': 592}
- Enregistrements de la session : 26 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 26} ; motifs de rejet : {'negative_expected_net': 26}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 73651104 | cbBTC→[aerodrome]→tBTC→[pancakeswap_v3]→cbBTC | 0.000022 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0033 | -35.87 |
| 73651104 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000022 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0033 | -35.87 |
| 73651104 | cbBTC→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC | 0.000022 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0033 | -35.87 |
| 73621593 | cbBTC→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC | 0.000022 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0034 | -36.58 |
| 73621593 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000022 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0034 | -36.58 |
| 73621593 | cbBTC→[aerodrome]→tBTC→[pancakeswap_v3]→cbBTC | 0.000022 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0034 | -36.58 |
| 73621649 | cbBTC→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC | 0.000022 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0034 | -36.58 |
| 73621649 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000022 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0034 | -36.58 |
| 73621649 | cbBTC→[aerodrome]→tBTC→[pancakeswap_v3]→cbBTC | 0.000022 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0034 | -36.58 |
| 73619901 | cbBTC→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC | 0.000022 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0034 | -36.58 |

## Fiabilité et décision
- Observations ghost : 9372 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
