# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-04T17:56:25+00:00 ; durée 3.03 min ; blocs 66082095 → 66083010 (186 vus)

## Connexion
- Requêtes RPC : 1915 ; erreurs : 0 ; latence p50/p95 : 499.0/1,291.3 ms
- Rafraîchissements d'état : 186 ; âge des données au dernier bloc : 3.91 s ; changements de frais LP observés (pools à frais dynamiques) : 144
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 302 ; cycles déclenchés par événement : 102 ; avance médiane sur le rafraîchissement multicall : 384 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,550.23 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 389 pools, 235 jetons, 11206 routes
- Par DEX : uniswap_v3 114, aerodrome 160, aerodrome_slipstream 79, pancakeswap_v3 25, uniswap_v2 9, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 137 (rejetés 2) → 542 jetons ; pools candidats 3549 (énumérés 238, par paires 0), mesurés 391, sous le plancher de 10000.0 $ : 2 → gardés 389 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1550.225142, 'cbBTC': 50327.750798, 'AERO': 0.350954}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 98,385,441 | 1,550.225135 | 66083032 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 23,833,773 | 0.030901 | 66083032 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,567,644 | 0.030823 | 66083032 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,274,776 | 70.426794 | 66083032 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 5,404,382 | 1,551.258801 | 66083032 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,713,198 | 0.000020 | 66083032 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,545,909 | 0.030909 | 66083032 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,854,107 | 1,551.818420 | 66083032 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,643,980 | 0.997223 | 66083032 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,608,643 | 2.849375 | 66083032 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,192,753 | 46,763.288674 | 66083032 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| uniswap_v3 | USDC/cbBTC | 3000 | 2,066,567 | 0.000020 | 66083032 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/USDC | 146 | 1,985,703 | 1,551.918201 | 66083032 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2560 | 1,624,416 | 0.030835 | 66083032 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,459,186 | 0.851581 | 66083032 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,394,994 | 1,250,587.117982 | 66083032 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,200,271 | 11.910347 | 66083032 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 496 | 1,137,475 | 0.000020 | 66083032 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,134,410 | 0.000000 | 66083032 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,107,361 | 70.161171 | 66083032 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,047,197 | 88.610011 | 66083032 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/VVV | 3000 | 1,025,676 | 0.045459 | 66083032 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | CLANKER/WETH | 10000 | 1,008,186 | 0.005772 | 66083032 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 947,176 | 402.830917 | 66083032 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v2 | WETH/USDC | 3000 | 938,230 | 1,550.505522 | 66083032 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 933,375 | 0.000020 | 66083032 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 889,434 | 13,030.914320 | 66083032 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 870,749 | 4,417.475262 | 66083032 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 813,944 | 31,005,989.918760 | 66083032 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 719,379 | 0.000000 | 66083032 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 718,108 | 537,955.800634 | 66083032 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 694,630 | 22,428,026.198095 | 66083032 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 686,234 | 90.993519 | 66083032 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/MORPHO | 3000 | 683,973 | 980.948799 | 66083032 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 660,856 | 0.001671 | 66083032 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 634,891 | 0.036542 | 66083032 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 634,153 | 0.011448 | 66083032 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | WETH/USDC | 3000 | 621,541 | 1,553.863632 | 66083032 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/SAPIEN | 4510 | 567,275 | 33.909816 | 66083032 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 555,794 | 1,551.377974 | 66083032 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| pancakeswap_v3 | ELSA/USDC | 100 | 551,469 | 0.082162 | 66083032 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 524,776 | 0.803128 | 66083032 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 503,816 | 4,525,722.231770 | 66083032 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 461,534 | 4,389.654313 | 66083032 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 447,904 | 541,120.586171 | 66083032 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | FLOCK/USDC | 3000 | 445,670 | 0.024810 | 66083032 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/USDC | 10000 | 444,769 | 1,560.240214 | 66083032 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| uniswap_v3 | TIG/USDC | 10000 | 429,750 | 0.235767 | 66083032 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/NPC | 3000 | 421,702 | 173,652.889152 | 66083032 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| uniswap_v3 | WETH/cbZEC | 10000 | 389,639 | 1.716470 | 66083032 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | WETH/MORPHO | 3238 | 371,249 | 980.641763 | 66083032 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 352,141 | 0.000007 | 66083032 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | USDC/MAI (stable) | 3000 | 341,504 | 1.412286 | 66083032 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/USDC | 100 | 339,941 | 1,551.883791 | 66083032 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| uniswap_v3 | WETH/UNI | 10000 | 337,014 | 376.399160 | 66083032 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | AWE/USDC | 3000 | 320,546 | 0.042725 | 66083032 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 314,030 | 5,960.913689 | 66083032 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 305,822 | 2,701,825.101475 | 66083032 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 305,607 | 131.927741 | 66083032 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome_slipstream | WETH/VVV | 2700 | 279,601 | 70.441146 | 66083032 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 286 ; routes examinées : 3204916 ; candidats optimisés : 4863 ; net attendu > 0 : 0 ; dernier cycle 0.0 ms
- Rejets (moteur) : {'spread_below_threshold': 3132930, 'liquidity_below_min': 33566, 'negative_expected_net': 4863, 'borrow_bound_too_small': 286}
- Enregistrements de la session : 0 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {} ; motifs de rejet : {}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

## Fiabilité et décision
- Observations ghost : 8866 ; taux observé 0.236 ; borne inférieure crédible (0.9) 0.231 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.1% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
