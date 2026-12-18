# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-18T10:46:43+00:00 ; durée 221.53 min ; blocs 71935657 → 72002120 (8541 vus)

## Connexion
- Requêtes RPC : 128889 ; erreurs : 170 ; latence p50/p95 : 757.9/1,448.8 ms
- Rafraîchissements d'état : 8542 ; âge des données au dernier bloc : 4.55 s ; changements de frais LP observés (pools à frais dynamiques) : 5408
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 6392 ; cycles déclenchés par événement : 2275 ; avance médiane sur le rafraîchissement multicall : 155 ms
- Gaz : base fee 0.005743 gwei ; prix ETH (pool le plus profond) : 1,439.37 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 223 jetons, 11460 routes
- Par DEX : uniswap_v3 117, aerodrome 147, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 126 (rejetés 2) → 531 jetons ; pools candidats 3494 (énumérés 227, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1426.890019, 'cbBTC': 44831.497271, 'AERO': 0.356453}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,765,072 | 1,439.369006 | 72002120 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,875,061 | 0.032311 | 72002120 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,580,366 | 54.051685 | 72002120 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,940,237 | 0.032232 | 72002120 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,338,294 | 1,442.828011 | 72002120 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,020,717 | 0.000022 | 72002120 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,801,243 | 0.032320 | 72002120 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,485,292 | 1,443.264867 | 72002120 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,375,482 | 2.818058 | 72002120 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,342,997 | 0.999950 | 72002120 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,169,905 | 41,164.475071 | 72002120 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 673 | 1,757,224 | 1,442.351670 | 72002120 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,572,499 | 0.000022 | 72002120 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,356,551 | 0.869117 | 72002120 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,335,955 | 1,175,515.281117 | 72002120 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,328,522 | 0.037836 | 72002120 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,244,112 | 53.976306 | 72002120 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2630 | 1,237,844 | 0.032244 | 72002120 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | USDC/SEND | 3000 | 1,072,931 | 84.410337 | 72002120 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,039,451 | 17.118548 | 72002120 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,036,964 | 1,439.010989 | 72002120 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,008,277 | 0.000000 | 72002120 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 969,949 | 0.006079 | 72002120 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 957,016 | 0.000022 | 72002120 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 866,722 | 445.523362 | 72002120 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | USDC/SAPIEN | 4990 | 798,315 | 22.771030 | 72002120 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 779,598 | 13,798.048060 | 72002120 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 768,438 | 4,048.511663 | 72002120 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 750,658 | 31,831,020.792459 | 72002120 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 720,287 | 0.000000 | 72002120 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 651,932 | 575,096.262408 | 72002120 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 651,784 | 0.000022 | 72002120 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | ELSA/USDC | 100 | 637,736 | 0.105580 | 72002120 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 629,191 | 22,630,566.128457 | 72002120 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 612,723 | 0.034472 | 72002120 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | USDC/NOCK | 3000 | 593,920 | 98.813305 | 72002120 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | CRV/cbBTC | 3000 | 592,752 | 0.000003 | 72002120 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | WETH/MORPHO | 3000 | 589,689 | 987.313252 | 72002120 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | XDP/USDC | 100 | 588,973 | 0.009740 | 72002120 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 580,333 | 0.001633 | 72002120 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | USDC/USDT | 100 | 519,664 | 1.000727 | 72002120 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | TIG/USDC | 10000 | 497,518 | 0.303256 | 72002120 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 487,343 | 0.797843 | 72002120 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 485,254 | 4,244,483.963454 | 72002120 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 467,830 | 0.026527 | 72002120 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 424,785 | 4,037.214240 | 72002120 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 405,762 | 1,443.081147 | 72002120 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4175 | 403,596 | 578,575.374701 | 72002120 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 8 | 372,643 | 1.000640 | 72002120 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 362,066 | 1,438.889363 | 72002120 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 355,951 | 358.741947 | 72002120 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 337,573 | 0.000008 | 72002120 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 333,520 | 2.229587 | 72002120 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 315,617 | 0.041421 | 72002120 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,896 | 1.354762 | 72002120 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 282,228 | 5,935.111301 | 72002120 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 277,211 | 2,906,700.274638 | 72002120 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | DOLA/USDC (stable) | 3000 | 271,101 | 0.791893 | 72002120 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | WETH/VVV | 8475 | 261,122 | 54.069958 | 72002120 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 259,399 | 30.639249 | 72002120 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 10816 ; routes examinées : 123951360 ; candidats optimisés : 81372 ; net attendu > 0 : 0 ; dernier cycle 831.8 ms
- Rejets (moteur) : {'spread_below_threshold': 121020135, 'liquidity_below_min': 1882239, 'negative_expected_net': 81372, 'borrow_bound_too_small': 10911, 'cycle_budget_exhausted': 8353}
- Enregistrements de la session : 12435 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 12435} ; motifs de rejet : {'negative_expected_net': 12435}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 71977984 | USDC→[uniswap_v3]→AERO→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 16.567522 USDC | 0.002442 USDC | 0.000000 USDC | 0.004305 USDC | -0.0017 | -1.12 |
| 71977984 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→AERO→[aerodrome_slipstream]→WETH | 0.011813 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0017 | -1.10 |
| 71982112 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 2.818041 USDC | 0.001318 USDC | 0.000000 USDC | 0.003217 USDC | -0.0017 | -6.74 |
| 71982112 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.002039 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0017 | -6.52 |
| 71982112 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 2.816269 USDC | 0.001314 USDC | 0.000000 USDC | 0.003217 USDC | -0.0018 | -6.76 |
| 71982112 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.001962 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0018 | -6.79 |
| 71978007 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 3.507389 USDC | 0.001007 USDC | 0.000000 USDC | 0.003217 USDC | -0.0020 | -6.30 |
| 71978030 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 3.507389 USDC | 0.001007 USDC | 0.000000 USDC | 0.003217 USDC | -0.0020 | -6.30 |
| 71978055 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 3.507389 USDC | 0.001007 USDC | 0.000000 USDC | 0.003217 USDC | -0.0020 | -6.30 |
| 71978079 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 3.507389 USDC | 0.001007 USDC | 0.000000 USDC | 0.003217 USDC | -0.0020 | -6.30 |

## Fiabilité et décision
- Observations ghost : 9337 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
