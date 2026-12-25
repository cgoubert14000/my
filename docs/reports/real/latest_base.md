# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-25T22:10:06+00:00 ; durée 103.21 min ; blocs 75200169 → 75231121 (8744 vus)

## Connexion
- Requêtes RPC : 77356 ; erreurs : 0 ; latence p50/p95 : 228.0/884.1 ms
- Rafraîchissements d'état : 8744 ; âge des données au dernier bloc : 7.64 s ; changements de frais LP observés (pools à frais dynamiques) : 2635
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 10536 ; cycles déclenchés par événement : 3995 ; avance médiane sur le rafraîchissement multicall : 292 ms
- Gaz : base fee 0.005001 gwei ; prix ETH (pool le plus profond) : 1,597.83 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 377 pools, 219 jetons, 11656 routes
- Par DEX : uniswap_v3 117, aerodrome 148, aerodrome_slipstream 77, pancakeswap_v3 25, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3467 (énumérés 223, par paires 0), mesurés 379, sous le plancher de 10000.0 $ : 2 → gardés 377 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1573.424571, 'cbBTC': 49376.473263, 'AERO': 0.407205}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,520,101 | 1,597.834245 | 75231145 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,806,910 | 0.031924 | 75231145 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,710,454 | 48.507248 | 75231145 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,716,654 | 0.031844 | 75231145 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 5,020,004 | 1,601.435527 | 75231145 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,636,134 | 0.000020 | 75231145 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,832,049 | 1,600.831701 | 75231145 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,700,756 | 0.031919 | 75231145 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,632,958 | 0.999508 | 75231145 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,493,211 | 2.400646 | 75231145 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,226,913 | 48,157.654271 | 75231145 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 301 | 1,892,229 | 1,601.129499 | 75231145 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,837,158 | 0.000020 | 75231145 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,364,697 | 0.030578 | 75231145 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2520 | 1,359,772 | 0.031860 | 75231145 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,157 | 0.863965 | 75231145 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,333,418 | 1,454,112.724253 | 75231145 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,280,426 | 48.441423 | 75231145 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v2 | WETH/USDC | 3000 | 1,092,700 | 1,597.835855 | 75231145 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,066,636 | 15.986283 | 75231145 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,066,527 | 0.000000 | 75231145 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,057,437 | 86.902104 | 75231145 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 568 | 1,011,873 | 0.000020 | 75231145 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 998,500 | 0.005549 | 75231145 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 944,305 | 475.835216 | 75231145 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | DRB/WETH | 10000 | 887,290 | 0.000000 | 75231145 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/AERO | 3000 | 885,828 | 3,830.760196 | 75231145 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 850,067 | 14,891.492043 | 75231145 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 834,603 | 21.568093 | 75231145 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 829,776 | 32,317,426.431363 | 75231145 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 738,490 | 0.000020 | 75231145 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 721,025 | 581,452.762266 | 75231145 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 698,100 | 22,699,994.225929 | 75231145 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 676,281 | 1,008.421047 | 75231145 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | XDP/USDC | 100 | 672,102 | 0.012607 | 75231145 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 657,163 | 0.038639 | 75231145 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 649,270 | 0.001620 | 75231145 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 597,890 | 97.507472 | 75231145 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 591,259 | 0.427219 | 75231145 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | ELSA/USDC | 100 | 590,055 | 0.091018 | 75231145 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 540,951 | 0.797868 | 75231145 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 535,709 | 4,300,341.566247 | 75231145 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 525,416 | 0.000003 | 75231145 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 483,906 | 1.000561 | 75231145 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 483,696 | 0.027879 | 75231145 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 482,142 | 3,851.076024 | 75231145 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 458,269 | 1,601.505576 | 75231145 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4103 | 446,038 | 582,577.090116 | 75231145 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 414,059 | 353.834796 | 75231145 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 402,392 | 1.936547 | 75231145 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 8 | 386,231 | 1.000543 | 75231145 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 378,491 | 0.000008 | 75231145 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | WETH/USDC | 3000 | 376,073 | 1,598.226789 | 75231145 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome | AWE/USDC | 3000 | 323,884 | 0.043620 | 75231145 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 321,572 | 0.325329 | 75231145 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| uniswap_v3 | EURC/USDC | 500 | 301,417 | 1.069153 | 75231145 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | WETH/SPX | 10000 | 298,846 | 5,908.032020 | 75231145 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,385 | 1.351522 | 75231145 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 292,477 | 0.031923 | 75231145 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | WETH/DEGEN | 3000 | 289,766 | 3,405,789.890166 | 75231145 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |

## Recherche d'opportunités
- Cycles : 12738 ; routes examinées : 148474128 ; candidats optimisés : 101659 ; net attendu > 0 : 0 ; dernier cycle 207.4 ms
- Rejets (moteur) : {'spread_below_threshold': 144881342, 'liquidity_below_min': 2288138, 'negative_expected_net': 101659, 'borrow_bound_too_small': 882, 'cycle_budget_exhausted': 444}
- Enregistrements de la session : 10111 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 10111} ; motifs de rejet : {'negative_expected_net': 10111}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 75229182 | USDC→[aerodrome]→AUKI→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 9.142628 USDC | 0.005144 USDC | 0.000000 USDC | 0.005671 USDC | -0.0005 | -0.58 |
| 75229182 | WETH→[uniswap_v3]→USDC→[aerodrome]→AUKI→[uniswap_v3]→WETH | 0.005782 WETH | 0.000003 WETH | 0.000000 WETH | 0.000004 WETH | -0.0005 | -0.58 |
| 75229182 | USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 8.383958 USDC | 0.004696 USDC | 0.000000 USDC | 0.005671 USDC | -0.0009 | -1.16 |
| 75229182 | WETH→[uniswap_v3]→USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH | 0.005355 WETH | 0.000003 WETH | 0.000000 WETH | 0.000004 WETH | -0.0009 | -1.15 |
| 75229182 | USDC→[aerodrome]→AUKI→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 8.861299 USDC | 0.004857 USDC | 0.000000 USDC | 0.005971 USDC | -0.0010 | -1.26 |
| 75229182 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AUKI→[uniswap_v3]→WETH | 0.005614 WETH | 0.000003 WETH | 0.000000 WETH | 0.000004 WETH | -0.0010 | -1.25 |
| 75229182 | USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 8.151291 USDC | 0.004431 USDC | 0.000000 USDC | 0.005971 USDC | -0.0014 | -1.89 |
| 75229182 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH | 0.005163 WETH | 0.000003 WETH | 0.000000 WETH | 0.000004 WETH | -0.0014 | -1.88 |
| 75229182 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 5.771586 USDC | 0.004193 USDC | 0.000000 USDC | 0.005944 USDC | -0.0016 | -3.03 |
| 75229182 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.003642 WETH | 0.000003 WETH | 0.000000 WETH | 0.000004 WETH | -0.0016 | -3.03 |

## Fiabilité et décision
- Observations ghost : 9430 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
