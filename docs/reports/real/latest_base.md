# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-21T13:12:10+00:00 ; durée 124.25 min ; blocs 73304477 → 73341757 (11424 vus)

## Connexion
- Requêtes RPC : 92471 ; erreurs : 0 ; latence p50/p95 : 234.5/994.8 ms
- Rafraîchissements d'état : 11424 ; âge des données au dernier bloc : 4.53 s ; changements de frais LP observés (pools à frais dynamiques) : 3681
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 12859 ; cycles déclenchés par événement : 5333 ; avance médiane sur le rafraîchissement multicall : 279 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,490.28 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 220 jetons, 11762 routes
- Par DEX : uniswap_v3 117, aerodrome 146, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3476 (énumérés 225, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1487.459317, 'cbBTC': 45127.548934, 'AERO': 0.395591}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,346,278 | 1,490.278022 | 73341756 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,804,569 | 0.033007 | 73341756 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,118,405 | 49.509725 | 73341756 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,309,996 | 0.033077 | 73341756 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,621,093 | 1,488.445336 | 73341756 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,454,228 | 0.000022 | 73341756 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,608,440 | 1,489.233343 | 73341756 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,549,966 | 0.033014 | 73341756 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,475,341 | 2.508536 | 73341756 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,372,277 | 1.000003 | 73341756 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,158,345 | 44,600.147152 | 73341756 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 100 | 1,766,357 | 1,488.940371 | 73341756 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,609,381 | 0.000022 | 73341756 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,669 | 0.867625 | 73341756 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,325,720 | 1,279,671.162473 | 73341756 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,270,455 | 49.585656 | 73341756 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2515 | 1,252,919 | 0.033074 | 73341756 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,249,946 | 0.033121 | 73341756 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,054,492 | 1,490.383468 | 73341756 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,053,571 | 87.540986 | 73341756 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,008,968 | 18.590024 | 73341756 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 994,160 | 0.000000 | 73341756 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 412 | 920,078 | 0.000022 | 73341756 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 913,860 | 0.005407 | 73341756 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 881,790 | 481.440168 | 73341756 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 836,714 | 3,734.855115 | 73341756 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 795,251 | 0.000000 | 73341756 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 774,778 | 32,018,580.530351 | 73341756 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 773,104 | 14,576.653083 | 73341756 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4580 | 766,147 | 24.236574 | 73341756 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | XDP/USDC | 100 | 673,939 | 0.012664 | 73341756 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 669,400 | 589,423.845187 | 73341756 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 659,514 | 0.000022 | 73341756 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | QUID/USDC | 100 | 640,828 | 0.037069 | 73341756 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/TOSHI | 10000 | 622,445 | 24,384,087.181248 | 73341756 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 617,335 | 0.099178 | 73341756 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/MORPHO | 3000 | 615,764 | 905.063844 | 73341756 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 613,353 | 92.651202 | 73341756 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 597,501 | 0.001685 | 73341756 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 568,156 | 0.000003 | 73341756 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 554,088 | 0.376687 | 73341756 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 543,132 | 1.001229 | 73341756 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 504,372 | 0.798482 | 73341756 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 493,736 | 4,397,463.814264 | 73341756 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 457,991 | 3,757.429803 | 73341756 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 456,380 | 0.025569 | 73341756 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 415,210 | 1,488.462471 | 73341756 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 412,788 | 586,028.462196 | 73341756 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 374,236 | 339.646973 | 73341756 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 8 | 370,491 | 1.001265 | 73341756 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 367,616 | 1,492.829635 | 73341756 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 347,401 | 0.000009 | 73341756 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 319,858 | 0.033006 | 73341756 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | AWE/USDC | 3000 | 313,396 | 0.040840 | 73341756 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/MORPHO | 10000 | 302,093 | 0.610679 | 73341756 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,489 | 1.357960 | 73341756 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/cbZEC | 10000 | 294,458 | 2.314692 | 73341756 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | WETH/SPX | 10000 | 288,031 | 6,108.600238 | 73341756 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 284,633 | 3,076,500.493313 | 73341756 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/AERO | 10000 | 275,640 | 3,763.279937 | 73341756 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 16756 ; routes examinées : 197084072 ; candidats optimisés : 106971 ; net attendu > 0 : 0 ; dernier cycle 203.5 ms
- Rejets (moteur) : {'spread_below_threshold': 192207929, 'liquidity_below_min': 2258507, 'borrow_bound_too_small': 208290, 'unquotable': 177408, 'negative_expected_net': 106971, 'cycle_budget_exhausted': 92}
- Enregistrements de la session : 42153 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 42153} ; motifs de rejet : {'negative_expected_net': 42153}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 73341359 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341360 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341360 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341356 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341357 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341359 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341358 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341325 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341326 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |
| 73341327 | WETH→[aerodrome]→USDC→[aerodrome_slipstream]→WETH | 0.002443 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -6.48 |

## Fiabilité et décision
- Observations ghost : 9369 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
