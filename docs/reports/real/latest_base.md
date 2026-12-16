# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-16T02:25:21+00:00 ; durée 330.02 min ; blocs 70888695 → 70987701 (23576 vus)

## Connexion
- Requêtes RPC : 197820 ; erreurs : 1096 ; latence p50/p95 : 604.6/3,141.2 ms
- Rafraîchissements d'état : 23574 ; âge des données au dernier bloc : 6.84 s ; changements de frais LP observés (pools à frais dynamiques) : 9678
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 34077 ; cycles déclenchés par événement : 11990 ; avance médiane sur le rafraîchissement multicall : 248 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,387.24 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 377 pools, 224 jetons, 10874 routes
- Par DEX : uniswap_v3 112, aerodrome 150, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3497 (énumérés 229, par paires 0), mesurés 379, sous le plancher de 10000.0 $ : 2 → gardés 377 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1406.380214, 'cbBTC': 45396.654372, 'AERO': 0.323741}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,693,087 | 1,387.241526 | 70987701 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,909,943 | 0.031079 | 70987701 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,024,770 | 59.894596 | 70987701 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,850,015 | 0.031155 | 70987701 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 3,935,975 | 1,387.113940 | 70987701 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,812,500 | 0.000022 | 70987701 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,780,499 | 0.031091 | 70987701 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,338,683 | 1,387.073549 | 70987701 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,336,373 | 1.000014 | 70987701 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,284,246 | 3.129732 | 70987701 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,109,226 | 40,468.574203 | 70987701 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 115 | 1,699,240 | 1,387.065880 | 70987701 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,551,670 | 0.000022 | 70987701 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,290,526 | 1,170,139.839581 | 70987701 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,221,675 | 0.031139 | 70987701 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,105,970 | 59.976776 | 70987701 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,099,334 | 0.043041 | 70987701 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,059,068 | 16.278535 | 70987701 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,043,659 | 89.211850 | 70987701 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,017,536 | 1,387.203573 | 70987701 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 980,206 | 0.000000 | 70987701 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 412 | 950,315 | 0.000022 | 70987701 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 939,515 | 0.006113 | 70987701 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 865,727 | 0.867012 | 70987701 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 834,275 | 446.569051 | 70987701 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 773,502 | 4,334.994230 | 70987701 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 767,817 | 14,378.502026 | 70987701 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 713,819 | 32,889,751.695754 | 70987701 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4600 | 713,743 | 26.474908 | 70987701 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | DRB/WETH | 10000 | 687,292 | 0.000000 | 70987701 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 661,795 | 0.000022 | 70987701 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 638,169 | 549,483.335114 | 70987701 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 635,374 | 0.104978 | 70987701 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | XDP/USDC | 100 | 613,642 | 0.010573 | 70987701 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 607,068 | 22,575,396.575047 | 70987701 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 600,960 | 96.511829 | 70987701 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 597,843 | 0.033187 | 70987701 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 580,189 | 0.001626 | 70987701 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 547,930 | 1,053.440080 | 70987701 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 488,959 | 0.293231 | 70987701 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 476,329 | 4,090,266.464231 | 70987701 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 470,864 | 0.000003 | 70987701 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 469,219 | 0.799459 | 70987701 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | FLOCK/USDC | 3000 | 456,003 | 0.025589 | 70987701 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 400,469 | 1,387.140512 | 70987701 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 397,992 | 546,278.977666 | 70987701 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/AERO | 10000 | 397,528 | 4,315.325998 | 70987701 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome | WETH/USDC | 3000 | 355,831 | 1,390.072611 | 70987701 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 345,520 | 361.186454 | 70987701 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 320,566 | 0.000007 | 70987701 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 318,288 | 2.233844 | 70987701 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 314,765 | 0.041198 | 70987701 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,543 | 1.365429 | 70987701 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 293,130 | 1.002048 | 70987701 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 274,703 | 5,819.193098 | 70987701 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 263,443 | 3,074,013.209004 | 70987701 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8412 | 261,441 | 59.883430 | 70987701 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 258,164 | 30.933117 | 70987701 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 250,919 | 0.691869 | 70987701 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/USDC | 100 | 249,715 | 1,387.106297 | 70987701 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |

## Recherche d'opportunités
- Cycles : 35563 ; routes examinées : 234584802 ; candidats optimisés : 96293 ; net attendu > 0 : 0 ; dernier cycle 149.6 ms
- Rejets (moteur) : {'spread_below_threshold': 228339470, 'liquidity_below_min': 3215807, 'unquotable': 474606, 'negative_expected_net': 96293, 'borrow_bound_too_small': 21673, 'cycle_budget_exhausted': 5305}
- Enregistrements de la session : 10980 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 10980} ; motifs de rejet : {'negative_expected_net': 10980}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 70986163 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.004327 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0016 | -2.85 |
| 70986163 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 5.805964 USDC | 0.001430 USDC | 0.000000 USDC | 0.003143 USDC | -0.0016 | -2.95 |
| 70983536 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 13.506550 USDC | 0.001140 USDC | 0.000000 USDC | 0.002942 USDC | -0.0017 | -1.33 |
| 70986163 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.003713 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0019 | -4.04 |
| 70986163 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 4.997199 USDC | 0.001061 USDC | 0.000000 USDC | 0.003143 USDC | -0.0019 | -4.17 |
| 70983744 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000080 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0021 | -6.24 |
| 70983744 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 3.575729 USDC | 0.000847 USDC | 0.000000 USDC | 0.003137 USDC | -0.0021 | -6.40 |
| 70983743 | WETH→[pancakeswap_v3]→AUKI→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.003568 WETH | 0.000001 WETH | 0.000000 WETH | 0.000003 WETH | -0.0023 | -4.95 |
| 70983743 | WETH→[pancakeswap_v3]→AUKI→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.003568 WETH | 0.000001 WETH | 0.000000 WETH | 0.000003 WETH | -0.0023 | -4.95 |
| 70983742 | WETH→[pancakeswap_v3]→AUKI→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.003568 WETH | 0.000001 WETH | 0.000000 WETH | 0.000003 WETH | -0.0023 | -4.95 |

## Fiabilité et décision
- Observations ghost : 9306 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
