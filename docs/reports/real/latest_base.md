# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-18T09:12:42+00:00 ; durée 127.51 min ; blocs 71935657 → 71973912 (7360 vus)

## Connexion
- Requêtes RPC : 83285 ; erreurs : 45 ; latence p50/p95 : 784.3/1,457.1 ms
- Rafraîchissements d'état : 7361 ; âge des données au dernier bloc : 4.23 s ; changements de frais LP observés (pools à frais dynamiques) : 2462
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 6392 ; cycles déclenchés par événement : 2275 ; avance médiane sur le rafraîchissement multicall : 155 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,430.50 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 223 jetons, 11460 routes
- Par DEX : uniswap_v3 117, aerodrome 147, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 126 (rejetés 2) → 531 jetons ; pools candidats 3494 (énumérés 227, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1426.890019, 'cbBTC': 44831.497271, 'AERO': 0.356453}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,783,966 | 1,430.503274 | 71973912 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,876,781 | 0.032068 | 71973912 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,532,610 | 54.171307 | 71973912 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,831,910 | 0.032006 | 71973912 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,314,595 | 1,428.488819 | 71973912 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,034,309 | 0.000022 | 71973912 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,725,219 | 0.032082 | 71973912 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,481,830 | 1,428.778520 | 71973912 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,372,821 | 2.830128 | 71973912 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,346,236 | 0.999950 | 71973912 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,157,334 | 41,134.177023 | 71973912 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 193 | 1,748,036 | 1,428.608705 | 71973912 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,574,161 | 0.000022 | 71973912 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,356,541 | 0.869119 | 71973912 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,327,726 | 1,175,515.281117 | 71973912 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,322,599 | 0.037741 | 71973912 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,236,661 | 0.032022 | 71973912 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,236,131 | 54.299402 | 71973912 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,072,945 | 84.408107 | 71973912 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,045,594 | 16.847804 | 71973912 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,033,755 | 1,430.415854 | 71973912 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,003,360 | 0.000000 | 71973912 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 958,240 | 0.006036 | 71973912 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 484 | 958,155 | 0.000022 | 71973912 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 861,976 | 444.067664 | 71973912 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 779,387 | 13,856.277422 | 71973912 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 764,647 | 4,044.905152 | 71973912 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | USDC/SAPIEN | 4580 | 760,922 | 24.349176 | 71973912 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 746,410 | 31,785,756.307311 | 71973912 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 715,754 | 0.000000 | 71973912 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 652,618 | 0.000022 | 71973912 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 648,552 | 573,431.749528 | 71973912 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 635,941 | 0.105008 | 71973912 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 627,270 | 22,508,964.448176 | 71973912 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 611,965 | 0.034405 | 71973912 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | CRV/cbBTC | 3000 | 599,795 | 0.000003 | 71973912 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | USDC/NOCK | 3000 | 596,750 | 97.878278 | 71973912 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | XDP/USDC | 100 | 588,724 | 0.009732 | 71973912 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 585,403 | 993.812285 | 71973912 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 580,801 | 0.001632 | 71973912 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | USDC/USDT | 100 | 498,148 | 1.001023 | 71973912 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | TIG/USDC | 10000 | 495,772 | 0.301162 | 71973912 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 484,341 | 0.797843 | 71973912 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 482,360 | 4,242,818.131782 | 71973912 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 468,964 | 0.026621 | 71973912 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 424,333 | 4,033.125560 | 71973912 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 403,514 | 1,428.482945 | 71973912 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 401,713 | 574,249.732288 | 71973912 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 11 | 371,247 | 1.001082 | 71973912 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 360,949 | 1,432.005967 | 71973912 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 353,759 | 358.741947 | 71973912 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 337,310 | 0.000008 | 71973912 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 332,156 | 2.224219 | 71973912 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 316,252 | 0.041588 | 71973912 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356081 | 71973912 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 281,098 | 5,909.475910 | 71973912 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 277,114 | 2,874,049.931946 | 71973912 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8424 | 259,490 | 54.216093 | 71973912 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 259,338 | 30.653486 | 71973912 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 250,803 | 0.691327 | 71973912 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 9635 ; routes examinées : 110417100 ; candidats optimisés : 62695 ; net attendu > 0 : 0 ; dernier cycle 403.9 ms
- Rejets (moteur) : {'spread_below_threshold': 107848930, 'liquidity_below_min': 1685502, 'negative_expected_net': 62695, 'borrow_bound_too_small': 9637, 'cycle_budget_exhausted': 8353}
- Enregistrements de la session : 685 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 685} ; motifs de rejet : {'negative_expected_net': 685}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 71962995 | USDC→[aerodrome]→OWB→[uniswap_v3]→USDC | 2.243971 USDC | 0.000584 USDC | 0.000000 USDC | 0.003020 USDC | -0.0022 | -10.86 |
| 71963019 | USDC→[aerodrome]→OWB→[uniswap_v3]→USDC | 2.243971 USDC | 0.000584 USDC | 0.000000 USDC | 0.003020 USDC | -0.0022 | -10.86 |
| 71962995 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.000820 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0028 | -25.68 |
| 71963019 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.000820 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0028 | -25.68 |
| 71962995 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.000785 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0028 | -26.80 |
| 71963019 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.000785 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0028 | -26.80 |
| 71962995 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 1.114143 USDC | 0.000209 USDC | 0.000000 USDC | 0.003218 USDC | -0.0028 | -27.01 |
| 71963019 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 1.114143 USDC | 0.000209 USDC | 0.000000 USDC | 0.003218 USDC | -0.0028 | -27.01 |
| 71962995 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 1.059195 USDC | 0.000208 USDC | 0.000000 USDC | 0.003218 USDC | -0.0028 | -28.42 |
| 71963019 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 1.059195 USDC | 0.000208 USDC | 0.000000 USDC | 0.003218 USDC | -0.0028 | -28.42 |

## Fiabilité et décision
- Observations ghost : 9337 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
