# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-19T11:07:03+00:00 ; durée 285.48 min ; blocs 72354577 → 72440223 (31385 vus)

## Connexion
- Requêtes RPC : 255384 ; erreurs : 90 ; latence p50/p95 : 104.9/799.4 ms
- Rafraîchissements d'état : 31385 ; âge des données au dernier bloc : 3.85 s ; changements de frais LP observés (pools à frais dynamiques) : 8227
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 28283 ; cycles déclenchés par événement : 10306 ; avance médiane sur le rafraîchissement multicall : 134 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,568.00 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 226 jetons, 11722 routes
- Par DEX : uniswap_v3 117, aerodrome 149, aerodrome_slipstream 82, pancakeswap_v3 27, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 129 (rejetés 2) → 534 jetons ; pools candidats 3508 (énumérés 229, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1565.519801, 'cbBTC': 46914.135621, 'AERO': 0.38266}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,529,278 | 1,567.996324 | 72440224 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,673,537 | 0.033263 | 72440224 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,050,002 | 55.876885 | 72440224 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,637,261 | 0.033338 | 72440224 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,736,743 | 1,566.205555 | 72440224 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,352,101 | 0.000021 | 72440224 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,974,795 | 0.033250 | 72440224 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,720,953 | 1,566.194041 | 72440224 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,500,201 | 2.529244 | 72440224 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,479,255 | 1.000000 | 72440224 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,303,711 | 43,340.497626 | 72440224 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 247 | 1,895,826 | 1,566.042517 | 72440224 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,698,000 | 0.000021 | 72440224 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,402,697 | 1,265,405.773830 | 72440224 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,362,346 | 0.868100 | 72440224 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2530 | 1,318,929 | 0.033320 | 72440224 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,318,297 | 55.972824 | 72440224 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,274,452 | 0.035474 | 72440224 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,115,441 | 0.000000 | 72440224 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,081,395 | 1,567.877145 | 72440224 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,054,208 | 87.435323 | 72440224 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,034,218 | 17.356205 | 72440224 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 484 | 1,003,096 | 0.000021 | 72440224 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 982,448 | 0.005567 | 72440224 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 930,747 | 474.672394 | 72440224 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 849,999 | 3,963.515376 | 72440224 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 814,725 | 32,023,977.670230 | 72440224 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 814,145 | 14,234.888560 | 72440224 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 803,398 | 22.582632 | 72440224 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | DRB/WETH | 10000 | 791,295 | 0.000000 | 72440224 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 710,421 | 574,572.867134 | 72440224 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 687,705 | 0.000021 | 72440224 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/TOSHI | 10000 | 662,218 | 23,893,286.258955 | 72440224 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 651,794 | 913.465014 | 72440224 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | ELSA/USDC | 100 | 634,633 | 0.104562 | 72440224 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 631,549 | 0.000003 | 72440224 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| pancakeswap_v3 | QUID/USDC | 100 | 622,962 | 0.035392 | 72440224 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 621,591 | 0.001674 | 72440224 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 603,965 | 0.010223 | 72440224 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | USDC/NOCK | 3000 | 591,326 | 99.682341 | 72440224 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | USDC/USDT | 100 | 539,696 | 1.000757 | 72440224 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 530,936 | 0.797715 | 72440224 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 522,150 | 4,351,380.584986 | 72440224 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 515,925 | 0.325646 | 72440224 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 484,716 | 0.027936 | 72440224 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 467,853 | 3,992.629743 | 72440224 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4052 | 440,082 | 574,702.445935 | 72440224 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 437,396 | 1,566.258266 | 72440224 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 387,778 | 352.681336 | 72440224 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | WETH/USDC | 3000 | 377,900 | 1,570.640352 | 72440224 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/USDT | 11 | 372,547 | 1.000745 | 72440224 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 363,067 | 0.000008 | 72440224 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 350,072 | 2.298510 | 72440224 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 319,902 | 0.042554 | 72440224 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/MORPHO | 10000 | 311,817 | 0.586070 | 72440224 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 305,309 | 0.313763 | 72440224 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | WETH/SPX | 10000 | 303,428 | 6,093.446732 | 72440224 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,493 | 1.357931 | 72440224 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 298,166 | 3,090,153.028534 | 72440224 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8409 | 284,687 | 55.872773 | 72440224 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 41690 ; routes examinées : 488690180 ; candidats optimisés : 110802 ; net attendu > 0 : 0 ; dernier cycle 1345.9 ms
- Rejets (moteur) : {'spread_below_threshold': 475730280, 'liquidity_below_min': 7584529, 'negative_expected_net': 110802, 'borrow_bound_too_small': 41690, 'cycle_budget_exhausted': 13214}
- Enregistrements de la session : 1556 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 1556} ; motifs de rejet : {'negative_expected_net': 1556}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 72430203 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000021 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0039 | -42.29 |
| 72430227 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000021 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0039 | -42.29 |
| 72430227 | cbBTC→[aerodrome]→tBTC→[pancakeswap_v3]→cbBTC | 0.000021 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0039 | -42.29 |
| 72430227 | cbBTC→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC | 0.000021 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0039 | -42.29 |
| 72430312 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000021 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0039 | -42.29 |
| 72430312 | cbBTC→[aerodrome]→tBTC→[pancakeswap_v3]→cbBTC | 0.000021 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0039 | -42.29 |
| 72430312 | cbBTC→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC | 0.000021 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0039 | -42.29 |
| 72430436 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000021 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0039 | -42.29 |
| 72430519 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000021 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0039 | -42.29 |
| 72430519 | cbBTC→[aerodrome]→tBTC→[pancakeswap_v3]→cbBTC | 0.000021 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0039 | -42.29 |

## Fiabilité et décision
- Observations ghost : 9350 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
