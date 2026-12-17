# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-17T09:22:42+00:00 ; durée 97.66 min ; blocs 71515614 → 71544904 (8783 vus)

## Connexion
- Requêtes RPC : 76784 ; erreurs : 60 ; latence p50/p95 : 173.4/1,332.8 ms
- Rafraîchissements d'état : 8783 ; âge des données au dernier bloc : 6.22 s ; changements de frais LP observés (pools à frais dynamiques) : 2900
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 9220 ; cycles déclenchés par événement : 2906 ; avance médiane sur le rafraîchissement multicall : 141 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,403.74 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 222 jetons, 11466 routes
- Par DEX : uniswap_v3 117, aerodrome 147, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 126 (rejetés 2) → 531 jetons ; pools candidats 3497 (énumérés 227, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1404.532098, 'cbBTC': 45210.35625, 'AERO': 0.333424}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,573,668 | 1,403.739887 | 71544905 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,008,921 | 0.031286 | 71544905 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,382,949 | 54.638049 | 71544905 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,884,977 | 0.031208 | 71544905 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,122,185 | 1,402.354536 | 71544905 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,912,304 | 0.000022 | 71544905 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,804,057 | 0.031299 | 71544905 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,449,380 | 1,402.079160 | 71544905 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,360,866 | 0.998532 | 71544905 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,306,839 | 3.009245 | 71544905 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,096,578 | 41,938.310820 | 71544905 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 208 | 1,717,201 | 1,401.938988 | 71544905 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,564,017 | 0.000022 | 71544905 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,311,482 | 1,160,155.173141 | 71544905 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2510 | 1,232,655 | 0.031223 | 71544905 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,207,929 | 0.038827 | 71544905 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,206,979 | 54.751538 | 71544905 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,117,582 | 0.873450 | 71544905 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | USDC/SEND | 3000 | 1,073,470 | 84.325578 | 71544905 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,055,286 | 16.435282 | 71544905 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,023,826 | 1,403.755732 | 71544905 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 991,481 | 0.000000 | 71544905 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 972,633 | 0.006284 | 71544905 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 568 | 962,642 | 0.000022 | 71544905 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 849,170 | 435.140464 | 71544905 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | USDC/SAPIEN | 4780 | 783,467 | 23.352279 | 71544905 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 782,351 | 13,919.468211 | 71544905 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 729,668 | 4,219.212213 | 71544905 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 729,176 | 32,041,616.654544 | 71544905 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 709,881 | 0.000000 | 71544905 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 664,659 | 0.000022 | 71544905 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 641,585 | 559,970.318416 | 71544905 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 641,446 | 0.106837 | 71544905 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 623,441 | 22,014,370.174477 | 71544905 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 611,380 | 93.250133 | 71544905 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | XDP/USDC | 100 | 604,146 | 0.010233 | 71544905 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 598,543 | 0.033244 | 71544905 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 587,381 | 0.001650 | 71544905 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 582,639 | 998.349530 | 71544905 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | CRV/cbBTC | 3000 | 561,874 | 0.000003 | 71544905 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 497,579 | 1.001010 | 71544905 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | TIG/USDC | 10000 | 480,580 | 0.283250 | 71544905 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 475,347 | 4,206,690.855985 | 71544905 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 474,901 | 0.799116 | 71544905 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | FLOCK/USDC | 3000 | 474,044 | 0.027049 | 71544905 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 407,669 | 4,200.248964 | 71544905 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 400,416 | 1,402.000228 | 71544905 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 399,122 | 556,647.035875 | 71544905 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 11 | 371,189 | 1.001010 | 71544905 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 357,701 | 1,406.134725 | 71544905 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 352,471 | 355.618418 | 71544905 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 334,431 | 2.124696 | 71544905 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 328,214 | 0.000007 | 71544905 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 323,185 | 0.043432 | 71544905 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71544905 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 273,858 | 5,995.256183 | 71544905 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 8415 | 270,789 | 54.645023 | 71544905 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 258,512 | 30.849865 | 71544905 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| uniswap_v3 | WETH/USDC | 100 | 257,248 | 1,402.196785 | 71544905 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| uniswap_v3 | WETH/DEGEN | 3000 | 251,694 | 3,024,523.061709 | 71544905 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |

## Recherche d'opportunités
- Cycles : 11688 ; routes examinées : 134014608 ; candidats optimisés : 99272 ; net attendu > 0 : 0 ; dernier cycle 2181.5 ms
- Rejets (moteur) : {'spread_below_threshold': 130487596, 'liquidity_below_min': 1867732, 'negative_expected_net': 99272, 'cycle_budget_exhausted': 28341, 'borrow_bound_too_small': 11877, 'unquotable': 11397}
- Enregistrements de la session : 24177 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 24177} ; motifs de rejet : {'negative_expected_net': 24177}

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
