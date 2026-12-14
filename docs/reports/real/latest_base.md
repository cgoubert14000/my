# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-14T15:25:39+00:00 ; durée 305.39 min ; blocs 70266178 → 70357792 (16152 vus)

## Connexion
- Requêtes RPC : 187819 ; erreurs : 135 ; latence p50/p95 : 779.2/1,877.2 ms
- Rafraîchissements d'état : 16152 ; âge des données au dernier bloc : 6.28 s ; changements de frais LP observés (pools à frais dynamiques) : 11178
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 13250 ; cycles déclenchés par événement : 4953 ; avance médiane sur le rafraîchissement multicall : 553 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,469.69 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 226 jetons, 10964 routes
- Par DEX : uniswap_v3 113, aerodrome 153, aerodrome_slipstream 79, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 130 (rejetés 2) → 535 jetons ; pools candidats 3504 (énumérés 231, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1461.530699, 'cbBTC': 46864.934838, 'AERO': 0.338193}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,536,200 | 1,469.685367 | 70357791 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,391,565 | 0.031150 | 70357791 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,266,157 | 63.287955 | 70357791 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,156,180 | 0.031143 | 70357791 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,659,034 | 0.000021 | 70357791 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,330,060 | 1,467.882920 | 70357791 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,937,359 | 0.031136 | 70357791 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,538,033 | 1,467.831683 | 70357792 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,482,421 | 0.998782 | 70357791 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,356,870 | 2.957520 | 70357791 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,231,594 | 40,576.983119 | 70357791 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,764,766 | 1,467.981387 | 70357792 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,661,824 | 0.000021 | 70357791 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,361,836 | 0.863967 | 70357791 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,354,785 | 1,191,727.801420 | 70357791 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,289,164 | 0.031160 | 70357791 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,163,461 | 62.898987 | 70357791 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,136,717 | 0.043174 | 70357791 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,082,750 | 15.359802 | 70357791 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,047,057 | 1,469.663988 | 70357791 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,040,509 | 89.752797 | 70357791 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,039,307 | 0.000000 | 70357791 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 988,014 | 0.006066 | 70357791 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 508 | 956,688 | 0.000021 | 70357791 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 877,683 | 459.957670 | 70357791 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 801,907 | 14,769.464386 | 70357791 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 796,133 | 4,332.313888 | 70357791 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 755,303 | 32,985,526.032701 | 70357791 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4625 | 736,789 | 25.222580 | 70357791 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | DRB/WETH | 10000 | 719,288 | 0.000000 | 70357791 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 698,212 | 0.000021 | 70357791 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 672,236 | 558,602.593459 | 70357791 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| aerodrome | USDC/NOCK | 3000 | 660,824 | 79.817931 | 70357791 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/TOSHI | 10000 | 652,153 | 22,533,260.942964 | 70357791 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 638,503 | 0.106064 | 70357791 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 629,443 | 0.036003 | 70357791 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 610,649 | 0.001613 | 70357791 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 572,512 | 0.009243 | 70357791 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 564,612 | 1,073.161971 | 70357791 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 497,090 | 0.799504 | 70357791 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 491,251 | 0.296037 | 70357791 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 487,268 | 4,385,952.432955 | 70357791 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 472,207 | 0.000003 | 70357791 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | FLOCK/USDC | 3000 | 460,180 | 0.025947 | 70357791 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 436,041 | 1.001485 | 70357791 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 428,235 | 1,467.744849 | 70357791 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 426,326 | 4,302.610369 | 70357791 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 417,869 | 561,605.487154 | 70357791 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/USDC | 3000 | 367,241 | 1,471.664927 | 70357791 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 366,671 | 363.927947 | 70357791 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 356,797 | 2.076233 | 70357791 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 337,143 | 0.000007 | 70357791 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | cbBTC/EDGE | 7000 | 314,957 | 710,722.616249 | 70357791 | `0x594b83709464A83F37aC77E69DDD447a8A33c0EE` |
| aerodrome | AWE/USDC | 3000 | 310,983 | 0.040214 | 70357791 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 301,167 | 1.355657 | 70357791 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 296,976 | 1.001566 | 70357791 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 296,344 | 0.031149 | 70357791 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | WETH/SPX | 10000 | 294,024 | 6,111.513143 | 70357791 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 283,136 | 2,987,029.777631 | 70357791 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2751 | 272,420 | 63.312039 | 70357791 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 21104 ; routes examinées : 231384256 ; candidats optimisés : 64205 ; net attendu > 0 : 2 ; dernier cycle 1156.4 ms
- Rejets (moteur) : {'spread_below_threshold': 222876199, 'liquidity_below_min': 5287464, 'negative_expected_net': 64203, 'borrow_bound_too_small': 21167, 'cycle_budget_exhausted': 10165, 'unquotable': 66}
- Enregistrements de la session : 937 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 937} ; motifs de rejet : {'negative_expected_net': 937}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 70355323 | USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 6.690837 USDC | 0.003782 USDC | 0.000000 USDC | 0.004504 USDC | -0.0007 | -1.08 |
| 70355323 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH | 0.004481 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | -0.0007 | -1.11 |
| 70355321 | USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 6.069441 USDC | 0.003260 USDC | 0.000000 USDC | 0.004501 USDC | -0.0011 | -2.04 |
| 70355321 | WETH→[uniswap_v3]→USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH | 0.004188 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0011 | -2.03 |
| 70355322 | USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 6.015773 USDC | 0.003170 USDC | 0.000000 USDC | 0.004501 USDC | -0.0012 | -2.21 |
| 70355322 | WETH→[uniswap_v3]→USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH | 0.004059 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0012 | -2.25 |
| 70355321 | USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 5.908872 USDC | 0.003092 USDC | 0.000000 USDC | 0.004501 USDC | -0.0013 | -2.38 |
| 70355321 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH | 0.004106 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0013 | -2.35 |
| 70355323 | USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 5.788866 USDC | 0.003003 USDC | 0.000000 USDC | 0.004504 USDC | -0.0014 | -2.59 |
| 70355323 | WETH→[uniswap_v3]→USDC→[aerodrome]→AUKI→[pancakeswap_v3]→WETH | 0.003986 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0014 | -2.58 |

## Fiabilité et décision
- Observations ghost : 9252 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
