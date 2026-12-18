# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-18T23:49:33+00:00 ; durée 305.12 min ; blocs 72145432 → 72236974 (29210 vus)

## Connexion
- Requêtes RPC : 240418 ; erreurs : 15 ; latence p50/p95 : 126.5/1,229.8 ms
- Rafraîchissements d'état : 29210 ; âge des données au dernier bloc : 3.85 s ; changements de frais LP observés (pools à frais dynamiques) : 9796
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 49795 ; cycles déclenchés par événement : 13441 ; avance médiane sur le rafraîchissement multicall : 138 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,517.17 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 223 jetons, 11848 routes
- Par DEX : uniswap_v3 116, aerodrome 148, aerodrome_slipstream 82, pancakeswap_v3 27, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3496 (énumérés 228, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1503.517875, 'cbBTC': 45864.408548, 'AERO': 0.362596}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,887,156 | 1,517.165631 | 72236974 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,401,053 | 0.033127 | 72236974 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,956,810 | 53.729285 | 72236974 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,496,795 | 0.033206 | 72236974 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,618,603 | 1,515.746589 | 72236974 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,394,227 | 0.000022 | 72236974 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,894,264 | 0.033113 | 72236974 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,584,371 | 1,515.458485 | 72236974 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,434,530 | 2.681955 | 72236974 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,408,794 | 0.999969 | 72236974 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,277,993 | 41,497.422786 | 72236974 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 185 | 1,843,595 | 1,515.438637 | 72236974 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,648,775 | 0.000022 | 72236974 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,373,498 | 1,235,599.183306 | 72236974 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,716 | 0.868578 | 72236974 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,309,558 | 53.651700 | 72236974 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,284,580 | 0.035571 | 72236974 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2510 | 1,281,629 | 0.033194 | 72236974 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v2 | WETH/USDC | 3000 | 1,064,753 | 1,517.399198 | 72236974 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,061,283 | 0.000000 | 72236974 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,055,200 | 87.270912 | 72236974 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,038,256 | 17.172588 | 72236974 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 484 | 979,515 | 0.000022 | 72236974 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 976,657 | 0.005715 | 72236974 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 904,171 | 466.728189 | 72236974 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 808,867 | 22.363143 | 72236974 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/AERO | 3000 | 808,673 | 4,067.196061 | 72236974 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 794,944 | 14,072.521410 | 72236974 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 786,077 | 32,323,530.794649 | 72236974 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 766,253 | 0.000000 | 72236974 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 684,509 | 581,732.971653 | 72236974 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 671,971 | 0.000022 | 72236974 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/TOSHI | 10000 | 647,933 | 23,552,465.668273 | 72236974 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 641,868 | 0.106896 | 72236974 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/MORPHO | 3000 | 626,049 | 993.937304 | 72236974 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 618,461 | 0.034984 | 72236974 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 601,438 | 0.001660 | 72236974 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 598,136 | 0.000003 | 72236974 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | USDC/NOCK | 3000 | 596,670 | 97.904853 | 72236974 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | XDP/USDC | 100 | 581,249 | 0.009496 | 72236974 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | USDC/USDT | 100 | 523,251 | 1.000685 | 72236974 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | TIG/USDC | 10000 | 518,049 | 0.328423 | 72236974 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 513,683 | 0.797843 | 72236974 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 509,933 | 4,270,844.407536 | 72236974 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 484,353 | 0.027908 | 72236974 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 446,966 | 4,092.294952 | 72236974 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 424,400 | 1,515.679295 | 72236974 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4082 | 422,974 | 579,851.759105 | 72236974 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 379,766 | 346.621517 | 72236974 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 11 | 372,615 | 1.000721 | 72236974 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 371,722 | 1,519.850660 | 72236974 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 349,601 | 0.000008 | 72236974 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 344,919 | 2.254988 | 72236974 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 316,706 | 0.041708 | 72236974 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,887 | 1.354837 | 72236974 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 294,710 | 6,047.323338 | 72236974 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 287,591 | 3,104,633.202273 | 72236974 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8409 | 276,227 | 53.735675 | 72236974 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | DOLA/USDC (stable) | 3000 | 264,115 | 0.755998 | 72236974 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/AERO | 10000 | 260,011 | 4,090.552515 | 72236974 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 42650 ; routes examinées : 304019680 ; candidats optimisés : 216863 ; net attendu > 0 : 34 ; dernier cycle 1874.1 ms
- Rejets (moteur) : {'spread_below_threshold': 294829107, 'liquidity_below_min': 5281299, 'negative_expected_net': 216829, 'cycle_budget_exhausted': 28850, 'borrow_bound_too_small': 26659}
- Enregistrements de la session : 2488 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 2488} ; motifs de rejet : {'negative_expected_net': 2488}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 72228931 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000078 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0017 | -5.10 |
| 72228932 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000078 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0017 | -5.10 |
| 72228932 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000078 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0017 | -5.10 |
| 72228933 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000078 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0017 | -5.10 |
| 72228935 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000078 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0017 | -5.10 |
| 72228934 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000078 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0017 | -5.10 |
| 72228935 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000078 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0017 | -5.10 |
| 72228937 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000078 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0017 | -5.10 |
| 72228936 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000078 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0017 | -5.10 |
| 72228956 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000078 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0017 | -5.10 |

## Fiabilité et décision
- Observations ghost : 9345 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
