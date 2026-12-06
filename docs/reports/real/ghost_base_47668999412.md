# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-06T16:48:35+00:00 ; durée 45.82 min ; blocs 66912930 → 66926666 (4370 vus)

## Connexion
- Requêtes RPC : 30193 ; erreurs : 0 ; latence p50/p95 : 229.7/1,359.7 ms
- Rafraîchissements d'état : 4370 ; âge des données au dernier bloc : 7.62 s ; changements de frais LP observés (pools à frais dynamiques) : 2536
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 0 ; cycles déclenchés par événement : 0 ; avance médiane sur le rafraîchissement multicall : — ms
- Gaz : base fee 0.005055 gwei ; prix ETH (pool le plus profond) : 1,454.36 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 381 pools, 230 jetons, 11430 routes
- Par DEX : uniswap_v3 110, aerodrome 155, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3544 (énumérés 236, par paires 0), mesurés 383, sous le plancher de 10000.0 $ : 2 → gardés 381 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1436.805802, 'cbBTC': 46427.353484, 'AERO': 0.328047}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,980,914 | 1,454.363914 | 66926685 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 18,568,972 | 0.031141 | 66926685 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,709,335 | 0.031096 | 66926685 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,256,392 | 62.385317 | 66926685 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 4,250,975 | 1,450.905780 | 66926685 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,806,934 | 0.000021 | 66926685 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,926,354 | 0.031154 | 66926685 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,458,172 | 0.997899 | 66926685 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,420,586 | 1,450.661407 | 66926685 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,406,253 | 3.040398 | 66926685 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,140,892 | 43,175.512035 | 66926685 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 224 | 1,845,164 | 1,450.884128 | 66926685 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,463,250 | 0.856718 | 66926685 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,384,617 | 0.000021 | 66926685 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,344,370 | 1,185,162.441804 | 66926685 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,330,624 | 0.031103 | 66926685 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,120,140 | 0.000000 | 66926685 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,113,909 | 14.278161 | 66926685 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,072,315 | 61.931530 | 66926685 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v2 | WETH/USDC | 3000 | 1,044,718 | 1,454.515823 | 66926685 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,035,701 | 90.587959 | 66926685 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/VVV | 3000 | 1,034,118 | 0.042954 | 66926685 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,015,446 | 0.000021 | 66926685 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 939,366 | 0.005722 | 66926685 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 879,733 | 431.207386 | 66926685 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 812,788 | 13,865.045178 | 66926685 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 796,514 | 4,396.873952 | 66926685 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 773,312 | 29,928,154.458292 | 66926685 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 711,678 | 0.000000 | 66926685 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 700,911 | 0.000021 | 66926685 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 698,609 | 486,485.440398 | 66926685 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| aerodrome | USDC/NOCK | 3000 | 679,324 | 92.854079 | 66926685 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | XDP/USDC | 100 | 667,463 | 0.012551 | 66926685 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 658,596 | 22,086,952.317246 | 66926685 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 631,034 | 0.001758 | 66926685 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 597,071 | 0.033144 | 66926685 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 580,172 | 0.089177 | 66926685 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4530 | 521,017 | 37.773404 | 66926685 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 491,342 | 0.804946 | 66926685 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 477,011 | 4,458,570.692258 | 66926685 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 474,019 | 1,454.663988 | 66926685 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | TIG/USDC | 10000 | 462,065 | 0.268944 | 66926685 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 443,589 | 489,350.719205 | 66926685 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 433,527 | 1,450.818142 | 66926685 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 431,755 | 4,367.983808 | 66926685 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 421,504 | 0.022878 | 66926685 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 407,550 | 1,160.930285 | 66926685 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | WETH/UNI | 10000 | 373,692 | 356.883324 | 66926685 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 358,462 | 1.724588 | 66926685 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 338,033 | 1.355803 | 66926685 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 330,727 | 0.000007 | 66926685 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 308,069 | 1.002202 | 66926685 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 307,346 | 0.039279 | 66926685 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 301,567 | 5,689.100242 | 66926685 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 284,895 | 2,794,079.557821 | 66926685 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2700 | 281,709 | 62.378145 | 66926685 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | USDC/REPPO | 3000 | 279,830 | 147.372643 | 66926685 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome | USDC/TALNT | 3000 | 255,706 | 31.530597 | 66926685 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,727 | 0.700386 | 66926685 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,248 | 0.002809 | 66926685 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 4369 ; routes examinées : 49937670 ; candidats optimisés : 6046 ; net attendu > 0 : 0 ; dernier cycle 289.4 ms
- Rejets (moteur) : {'spread_below_threshold': 48578320, 'liquidity_below_min': 611519, 'negative_expected_net': 6046, 'borrow_bound_too_small': 4734}
- Enregistrements de la session : 1404 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 1404} ; motifs de rejet : {'negative_expected_net': 1404}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 66924195 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.009272 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0021 | -1.73 |
| 66924195 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 13.494166 USDC | 0.000829 USDC | 0.000000 USDC | 0.003162 USDC | -0.0021 | -1.73 |
| 66926441 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.009074 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0022 | -1.80 |
| 66926441 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 13.264674 USDC | 0.000761 USDC | 0.000000 USDC | 0.003140 USDC | -0.0022 | -1.79 |
| 66926442 | WETH→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.000687 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0025 | -27.12 |
| 66926443 | WETH→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.000687 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0025 | -27.23 |
| 66926444 | WETH→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.000687 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0025 | -27.34 |
| 66926527 | WETH→[uniswap_v3]→VIRTUAL→[uniswap_v2]→WETH | 0.002443 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0025 | -7.75 |
| 66926526 | WETH→[uniswap_v3]→VIRTUAL→[uniswap_v2]→WETH | 0.002443 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0025 | -7.76 |
| 66926529 | WETH→[uniswap_v3]→VIRTUAL→[uniswap_v2]→WETH | 0.002443 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0025 | -7.76 |

## Fiabilité et décision
- Observations ghost : 9084 ; taux observé 0.247 ; borne inférieure crédible (0.9) 0.241 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.1% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
