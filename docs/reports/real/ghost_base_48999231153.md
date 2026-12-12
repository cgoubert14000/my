# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-12T21:32:51+00:00 ; durée 276.49 min ; blocs 69521010 → 69603952 (24681 vus)

## Connexion
- Requêtes RPC : 200792 ; erreurs : 0 ; latence p50/p95 : 235.9/884.1 ms
- Rafraîchissements d'état : 24681 ; âge des données au dernier bloc : 5.64 s ; changements de frais LP observés (pools à frais dynamiques) : 4123
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 16267 ; cycles déclenchés par événement : 8442 ; avance médiane sur le rafraîchissement multicall : 283 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,463.01 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 377 pools, 228 jetons, 10614 routes
- Par DEX : uniswap_v3 110, aerodrome 154, aerodrome_slipstream 78, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3504 (énumérés 231, par paires 0), mesurés 379, sous le plancher de 10000.0 $ : 2 → gardés 377 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1468.3003, 'cbBTC': 47965.506494, 'AERO': 0.342922}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,115,312 | 1,463.012595 | 69603968 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,768,884 | 0.030575 | 69603968 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,122,826 | 65.685140 | 69603968 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,033,815 | 0.030596 | 69603968 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,636,026 | 0.000021 | 69603968 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,266,351 | 1,465.040190 | 69603968 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,997,888 | 0.030576 | 69603968 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,524,118 | 1,464.498493 | 69603968 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,517,667 | 0.998721 | 69603968 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,377,859 | 2.923983 | 69603968 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,179,744 | 42,145.041621 | 69603968 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 115 | 1,749,213 | 1,464.434476 | 69603968 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,674,984 | 0.000021 | 69603968 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,352,366 | 1,185,159.484357 | 69603968 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,345,573 | 0.030578 | 69603968 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,105,875 | 14.549469 | 69603968 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,105,028 | 65.576557 | 69603968 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,098,650 | 0.861072 | 69603968 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | USDC/VVV | 3000 | 1,087,335 | 0.044887 | 69603968 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,049,955 | 0.000000 | 69603968 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,044,506 | 1,462.909376 | 69603968 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,041,506 | 89.580977 | 69603968 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 496 | 965,450 | 0.000021 | 69603968 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 899,640 | 0.005457 | 69603968 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 874,096 | 458.604726 | 69603968 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 824,282 | 4,283.973491 | 69603968 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 807,576 | 14,985.686255 | 69603968 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 757,057 | 32,320,538.905656 | 69603968 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 731,349 | 0.000000 | 69603968 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 706,424 | 0.000021 | 69603968 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 676,218 | 76.225197 | 69603968 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 669,943 | 556,739.900041 | 69603968 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 667,899 | 21,927,848.708475 | 69603968 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 660,154 | 0.113375 | 69603968 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 644,668 | 29.713992 | 69603968 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | QUID/USDC | 100 | 632,173 | 0.036263 | 69603968 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 612,934 | 0.001580 | 69603968 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 580,190 | 0.009509 | 69603968 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 525,733 | 1,130.271287 | 69603968 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 494,167 | 0.801661 | 69603968 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 494,131 | 0.299548 | 69603968 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 490,948 | 4,279,660.365527 | 69603968 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 478,905 | 0.000003 | 69603968 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome_slipstream | USDC/USDT | 8 | 464,304 | 1.001352 | 69603968 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 447,529 | 1,468.736780 | 69603968 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 443,060 | 0.024589 | 69603968 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 434,895 | 1,465.168856 | 69603968 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 428,167 | 4,301.409830 | 69603968 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 416,647 | 559,793.875787 | 69603968 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 367,395 | 2.004939 | 69603968 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 344,334 | 0.000007 | 69603968 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/UNI | 10000 | 344,213 | 385.060706 | 69603968 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | AWE/USDC | 3000 | 313,034 | 0.040746 | 69603968 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 301,591 | 1.354016 | 69603968 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 297,768 | 1.001309 | 69603968 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 291,412 | 6,165.177247 | 69603968 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 283,852 | 2,945,964.742833 | 69603968 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2700 | 265,087 | 65.683833 | 69603968 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,856 | 31.248777 | 69603968 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,976 | 0.701569 | 69603968 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 33122 ; routes examinées : 351556908 ; candidats optimisés : 183885 ; net attendu > 0 : 0 ; dernier cycle 533.2 ms
- Rejets (moteur) : {'spread_below_threshold': 344251052, 'liquidity_below_min': 3811462, 'negative_expected_net': 183885, 'borrow_bound_too_small': 33124, 'cycle_budget_exhausted': 255, 'unquotable': 44}
- Enregistrements de la session : 352 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 352} ; motifs de rejet : {'negative_expected_net': 352}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 69603285 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000049 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0022 | -10.19 |
| 69603286 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000049 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0022 | -10.19 |
| 69603285 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 3.365820 USDC | 0.000644 USDC | 0.000000 USDC | 0.003316 USDC | -0.0025 | -7.94 |
| 69603286 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 3.365820 USDC | 0.000644 USDC | 0.000000 USDC | 0.003325 USDC | -0.0025 | -7.97 |
| 69603286 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→USDC | 5.285163 USDC | 0.000256 USDC | 0.000000 USDC | 0.003325 USDC | -0.0028 | -5.81 |
| 69603286 | WETH→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH | 0.003694 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0028 | -5.68 |
| 69603285 | USDC→[sushiswap_v3]→WETH→[uniswap_v3]→USDC | 5.035848 USDC | 0.000241 USDC | 0.000000 USDC | 0.003316 USDC | -0.0028 | -6.11 |
| 69603285 | WETH→[uniswap_v3]→USDC→[sushiswap_v3]→WETH | 0.003403 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0028 | -6.18 |
| 69603286 | USDC→[sushiswap_v3]→WETH→[uniswap_v3]→USDC | 5.035848 USDC | 0.000241 USDC | 0.000000 USDC | 0.003325 USDC | -0.0028 | -6.12 |
| 69603286 | WETH→[uniswap_v3]→USDC→[sushiswap_v3]→WETH | 0.003403 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0028 | -6.20 |

## Fiabilité et décision
- Observations ghost : 9250 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
