# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-04T12:26:20+00:00 ; durée 18.29 min ; blocs 65978517 → 65984010 (1880 vus)

## Connexion
- Requêtes RPC : 14351 ; erreurs : 0 ; latence p50/p95 : 242.4/1,053.2 ms
- Rafraîchissements d'état : 1880 ; âge des données au dernier bloc : 0.17 s ; changements de frais LP observés (pools à frais dynamiques) : 1257
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 7313 ; cycles déclenchés par événement : 1338 ; avance médiane sur le rafraîchissement multicall : 221 ms
- Gaz : base fee 0.000000 gwei ; prix ETH (pool le plus profond) : 1,584.49 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 392 pools, 237 jetons, 11064 routes
- Par DEX : uniswap_v3 114, aerodrome 161, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 9, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 138 (rejetés 2) → 543 jetons ; pools candidats 3557 (énumérés 240, par paires 0), mesurés 394, sous le plancher de 10000.0 $ : 2 → gardés 392 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1564.700023, 'cbBTC': 51064.075234, 'AERO': 0.354851}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 99,650,442 | 1,584.486135 | 65984010 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 24,369,554 | 0.030499 | 65984010 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,804,534 | 0.030533 | 65984010 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,381,717 | 71.128980 | 65984010 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 5,426,167 | 1,580.679417 | 65984010 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,846,097 | 0.000019 | 65984010 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,690,290 | 0.030495 | 65984010 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,919,072 | 1,580.964226 | 65984010 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,738,149 | 0.997202 | 65984010 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,641,694 | 2.778912 | 65984010 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,243,088 | 46,685.199113 | 65984010 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| uniswap_v3 | USDC/cbBTC | 3000 | 2,075,603 | 0.000019 | 65984010 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/USDC | 107 | 2,027,324 | 1,580.974061 | 65984010 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2565 | 1,671,856 | 0.030526 | 65984010 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,465,180 | 0.849844 | 65984010 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,421,996 | 1,257,330.666617 | 65984010 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,205,991 | 11.778482 | 65984010 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,184,498 | 0.000000 | 65984010 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 448 | 1,173,851 | 0.000019 | 65984010 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | WETH/VVV | 10000 | 1,122,842 | 71.553374 | 65984010 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,048,363 | 88.413029 | 65984010 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 1,038,625 | 0.005817 | 65984010 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| uniswap_v3 | USDC/VVV | 3000 | 1,038,365 | 0.044858 | 65984010 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 965,096 | 0.000019 | 65984010 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 958,495 | 425.419259 | 65984010 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v2 | WETH/USDC | 3000 | 948,455 | 1,584.313565 | 65984010 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 898,013 | 13,965.897255 | 65984010 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 889,648 | 4,409.932892 | 65984010 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 832,938 | 30,900,178.409039 | 65984010 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 751,653 | 0.000000 | 65984010 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 738,826 | 528,416.694155 | 65984010 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 717,337 | 22,038,292.537861 | 65984010 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 694,708 | 996.795190 | 65984010 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 687,629 | 0.001687 | 65984010 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 684,663 | 91.411614 | 65984010 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | XDP/USDC | 100 | 647,662 | 0.011869 | 65984010 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 631,470 | 0.036218 | 65984010 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 628,398 | 1,584.114351 | 65984010 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/SAPIEN | 4760 | 587,711 | 32.411965 | 65984010 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 557,854 | 1,580.546280 | 65984010 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| pancakeswap_v3 | ELSA/USDC | 100 | 544,240 | 0.080547 | 65984010 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 536,426 | 0.802972 | 65984010 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 507,269 | 4,663,554.555960 | 65984010 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 472,483 | 4,387.123140 | 65984010 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4079 | 462,090 | 532,868.041449 | 65984010 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | FLOCK/USDC | 3000 | 458,630 | 0.025857 | 65984010 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/USDC | 10000 | 451,310 | 1,574.624772 | 65984010 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| uniswap_v2 | WETH/NPC | 3000 | 436,552 | 169,250.748547 | 65984010 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| uniswap_v3 | TIG/USDC | 10000 | 423,204 | 0.228666 | 65984010 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome_slipstream | WETH/MORPHO | 3169 | 379,128 | 996.703835 | 65984010 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| uniswap_v3 | WETH/cbZEC | 10000 | 378,744 | 1.705137 | 65984010 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 362,374 | 0.000007 | 65984010 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/UNI | 10000 | 350,982 | 367.065336 | 65984010 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/USDC | 100 | 346,459 | 1,580.978373 | 65984010 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/MAI (stable) | 3000 | 339,694 | 1.455542 | 65984010 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 327,722 | 0.044660 | 65984010 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 322,633 | 5,899.628374 | 65984010 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 318,258 | 2,608,481.913436 | 65984010 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 305,951 | 131.718339 | 65984010 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome_slipstream | WETH/VVV | 2940 | 283,919 | 71.125370 | 65984010 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 3217 ; routes examinées : 35592888 ; candidats optimisés : 13325 ; net attendu > 0 : 0 ; dernier cycle 1501.4 ms
- Rejets (moteur) : {'spread_below_threshold': 34713634, 'liquidity_below_min': 460635, 'negative_expected_net': 13325, 'borrow_bound_too_small': 3217, 'cycle_budget_exhausted': 459}
- Enregistrements de la session : 16 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 16} ; motifs de rejet : {'negative_expected_net': 16}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 65981255 | cbBTC→[aerodrome]→tBTC→[pancakeswap_v3]→cbBTC | 0.000020 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0038 | -40.98 |
| 65981255 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000020 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0038 | -40.98 |
| 65981255 | cbBTC→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC | 0.000020 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0038 | -40.98 |
| 65981529 | cbBTC→[aerodrome]→tBTC→[pancakeswap_v3]→cbBTC | 0.000020 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0038 | -40.98 |
| 65981529 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000020 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0038 | -40.98 |
| 65981529 | cbBTC→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC | 0.000020 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0038 | -40.98 |
| 65980176 | cbBTC→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC | 0.000020 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0038 | -41.00 |
| 65980176 | cbBTC→[aerodrome]→tBTC→[pancakeswap_v3]→cbBTC | 0.000020 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0038 | -41.00 |
| 65980176 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000020 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0038 | -41.00 |
| 65983208 | cbBTC→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC | 0.000019 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0043 | -46.85 |

## Fiabilité et décision
- Observations ghost : 8820 ; taux observé 0.234 ; borne inférieure crédible (0.9) 0.229 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 22.9% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
