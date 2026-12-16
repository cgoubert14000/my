# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-16T13:12:47+00:00 ; durée 286.21 min ; blocs 71096067 → 71181924 (13080 vus)

## Connexion
- Requêtes RPC : 168280 ; erreurs : 748 ; latence p50/p95 : 258.6/1,083.0 ms
- Rafraîchissements d'état : 13080 ; âge des données au dernier bloc : 7.23 s ; changements de frais LP observés (pools à frais dynamiques) : 9629
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 73943 ; cycles déclenchés par événement : 6597 ; avance médiane sur le rafraîchissement multicall : 219 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,375.69 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 375 pools, 223 jetons, 10746 routes
- Par DEX : uniswap_v3 112, aerodrome 148, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 124 (rejetés 2) → 529 jetons ; pools candidats 3477 (énumérés 226, par paires 0), mesurés 376, sous le plancher de 10000.0 $ : 1 → gardés 375 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1388.348262, 'cbBTC': 44483.530702, 'AERO': 0.321776}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,186,185 | 1,375.691808 | 71181942 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,598,764 | 0.031249 | 71181942 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,127,849 | 56.936491 | 71181942 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,770,617 | 0.031171 | 71181942 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,177,466 | 0.000023 | 71181942 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,924,568 | 1,373.190916 | 71181942 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,747,512 | 0.031262 | 71181942 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,318,094 | 1,373.063000 | 71181942 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,297,015 | 1.000024 | 71181942 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,275,420 | 3.098387 | 71181942 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,095,507 | 40,320.318924 | 71181942 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,687,466 | 1,373.011524 | 71181942 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,536,217 | 0.000023 | 71181942 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,362,275 | 0.868710 | 71181942 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,281,760 | 1,166,530.488918 | 71181942 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2535 | 1,208,235 | 0.031185 | 71181942 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,160,732 | 0.041685 | 71181942 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,159,424 | 56.857604 | 71181942 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,052,458 | 16.552770 | 71181942 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,043,641 | 89.214826 | 71181942 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,013,410 | 1,374.599505 | 71181942 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 964,966 | 0.000000 | 71181942 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 568 | 938,842 | 0.000023 | 71181942 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 931,833 | 0.006113 | 71181942 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 826,717 | 448.320141 | 71181942 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 777,628 | 4,264.512806 | 71181942 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 757,898 | 14,383.105293 | 71181942 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4505 | 728,423 | 25.765027 | 71181942 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 707,400 | 32,954,113.251988 | 71181942 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 669,319 | 0.000000 | 71181942 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 653,918 | 0.000023 | 71181942 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 633,080 | 548,931.727147 | 71181942 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 624,659 | 0.010860 | 71181942 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 609,290 | 22,116,417.891401 | 71181942 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 607,649 | 0.096433 | 71181942 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 599,030 | 0.033286 | 71181942 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | USDC/NOCK | 3000 | 596,356 | 98.007915 | 71181942 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 576,417 | 0.001650 | 71181942 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 545,887 | 1,021.243107 | 71181942 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 489,053 | 0.293328 | 71181942 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 467,923 | 4,168,821.933166 | 71181942 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 466,877 | 0.000003 | 71181942 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 465,308 | 0.799472 | 71181942 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | FLOCK/USDC | 3000 | 449,520 | 0.025056 | 71181942 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 397,869 | 4,297.264798 | 71181942 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4100 | 394,915 | 552,127.147973 | 71181942 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 394,714 | 1,372.985943 | 71181942 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/USDC | 3000 | 354,163 | 1,376.641619 | 71181942 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 341,929 | 361.827374 | 71181942 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 320,245 | 0.000007 | 71181942 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 318,200 | 0.042102 | 71181942 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | WETH/cbZEC | 10000 | 312,064 | 2.230689 | 71181942 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71181942 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 289,747 | 1.001912 | 71181942 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 272,258 | 5,825.955619 | 71181942 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 266,007 | 2,969,292.745980 | 71181942 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8451 | 263,084 | 56.942743 | 71181942 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 258,419 | 30.872111 | 71181942 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| uniswap_v3 | WETH/USDC | 100 | 252,275 | 1,373.045028 | 71181942 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | DOLA/USDC (stable) | 3000 | 250,919 | 0.691869 | 71181942 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 19676 ; routes examinées : 211438296 ; candidats optimisés : 138201 ; net attendu > 0 : 0 ; dernier cycle 1558.5 ms
- Rejets (moteur) : {'spread_below_threshold': 205027835, 'liquidity_below_min': 4118297, 'unquotable': 404972, 'negative_expected_net': 138201, 'borrow_bound_too_small': 19681, 'cycle_budget_exhausted': 5934}
- Enregistrements de la session : 1237 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 1237} ; motifs de rejet : {'negative_expected_net': 1237}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 71168936 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000081 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0020 | -6.18 |
| 71168936 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000081 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0020 | -6.18 |
| 71168937 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000081 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0020 | -6.18 |
| 71168954 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000081 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0020 | -6.18 |
| 71168955 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000081 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0020 | -6.18 |
| 71168936 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 4.965899 USDC | 0.001073 USDC | 0.000000 USDC | 0.003510 USDC | -0.0022 | -4.91 |
| 71168936 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 4.965899 USDC | 0.001073 USDC | 0.000000 USDC | 0.003510 USDC | -0.0022 | -4.91 |
| 71168937 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 4.965899 USDC | 0.001073 USDC | 0.000000 USDC | 0.003510 USDC | -0.0022 | -4.91 |
| 71168954 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 4.965899 USDC | 0.001073 USDC | 0.000000 USDC | 0.003514 USDC | -0.0022 | -4.92 |
| 71168955 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 4.965899 USDC | 0.001073 USDC | 0.000000 USDC | 0.003514 USDC | -0.0022 | -4.92 |

## Fiabilité et décision
- Observations ghost : 9311 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
