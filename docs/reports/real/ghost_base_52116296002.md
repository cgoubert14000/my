# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-27T14:18:29+00:00 ; durée 21.32 min ; blocs 75947250 → 75953638 (1771 vus)

## Connexion
- Requêtes RPC : 16531 ; erreurs : 0 ; latence p50/p95 : 123.7/1,341.5 ms
- Rafraîchissements d'état : 1771 ; âge des données au dernier bloc : 5.74 s ; changements de frais LP observés (pools à frais dynamiques) : 721
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 1966 ; cycles déclenchés par événement : 571 ; avance médiane sur le rafraîchissement multicall : 143 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,594.33 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 374 pools, 217 jetons, 11654 routes
- Par DEX : uniswap_v3 115, aerodrome 147, aerodrome_slipstream 77, pancakeswap_v3 25, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 123 (rejetés 2) → 528 jetons ; pools candidats 3464 (énumérés 222, par paires 0), mesurés 376, sous le plancher de 10000.0 $ : 2 → gardés 374 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1584.126665, 'cbBTC': 49599.996884, 'AERO': 0.412475}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,874,606 | 1,594.326254 | 75953645 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,801,746 | 0.031982 | 75953645 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,629,554 | 49.324120 | 75953645 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,682,023 | 0.031935 | 75953645 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,994,680 | 1,590.346542 | 75953645 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,585,588 | 0.000020 | 75953645 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,776,940 | 1,589.797637 | 75953645 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,697,501 | 0.031975 | 75953645 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,627,457 | 0.997187 | 75953645 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,482,401 | 2.410080 | 75953645 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,152,166 | 51,323.680935 | 75953645 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 216 | 1,885,513 | 1,589.877173 | 75953645 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,773,043 | 0.000020 | 75953645 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,532,602 | 1,095,880.030663 | 75953645 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,039 | 0.863662 | 75953645 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,354,348 | 0.031952 | 75953645 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,351,680 | 0.030962 | 75953645 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,277,205 | 49.310661 | 75953645 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,154,260 | 0.000000 | 75953645 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,091,608 | 1,594.333972 | 75953645 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,057,530 | 16.354472 | 75953645 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,048,764 | 88.345373 | 75953645 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 496 | 1,007,611 | 0.000020 | 75953645 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 969,644 | 0.005369 | 75953645 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 938,382 | 483.971459 | 75953645 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 883,210 | 3,834.691495 | 75953645 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 851,437 | 29,746,451.274895 | 75953645 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 841,239 | 15,139.940145 | 75953645 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | DRB/WETH | 10000 | 835,544 | 0.000000 | 75953645 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 804,649 | 22.734340 | 75953645 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 732,332 | 0.000020 | 75953645 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 709,848 | 605,465.990590 | 75953645 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 683,728 | 23,466,954.983347 | 75953645 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 675,126 | 1,012.730371 | 75953645 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 646,056 | 0.037525 | 75953645 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 642,350 | 0.001598 | 75953645 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 615,564 | 0.010659 | 75953645 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | ELSA/USDC | 100 | 569,133 | 0.085443 | 75953645 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | USDC/NOCK | 3000 | 566,730 | 108.522397 | 75953645 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 563,217 | 0.393116 | 75953645 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 541,346 | 4,193,908.058950 | 75953645 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 539,631 | 0.798259 | 75953645 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | CRV/cbBTC | 3000 | 527,072 | 0.000003 | 75953645 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 510,628 | 1.000780 | 75953645 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 474,508 | 0.027107 | 75953645 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 472,643 | 3,843.424931 | 75953645 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 456,502 | 1,590.403193 | 75953645 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4040 | 435,609 | 608,577.708593 | 75953645 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 419,607 | 343.422533 | 75953645 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 400,563 | 1.963120 | 75953645 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 11 | 383,460 | 1.000760 | 75953645 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 377,081 | 0.000008 | 75953645 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | WETH/USDC | 3000 | 374,792 | 1,594.437851 | 75953645 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome | AWE/USDC | 3000 | 323,157 | 0.043424 | 75953645 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 317,649 | 0.320747 | 75953645 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,384 | 1.351532 | 75953645 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/MORPHO | 10000 | 291,855 | 0.638510 | 75953645 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 291,420 | 0.031981 | 75953645 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | WETH/USDC | 100 | 290,960 | 1,589.783871 | 75953645 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| uniswap_v3 | WETH/AERO | 10000 | 287,604 | 3,842.527397 | 75953645 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 2335 ; routes examinées : 27212090 ; candidats optimisés : 17924 ; net attendu > 0 : 0 ; dernier cycle 1980.1 ms
- Rejets (moteur) : {'spread_below_threshold': 26550670, 'liquidity_below_min': 425843, 'negative_expected_net': 17924, 'cycle_budget_exhausted': 7961, 'unquotable': 330, 'borrow_bound_too_small': 30}
- Enregistrements de la session : 1420 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 1420} ; motifs de rejet : {'negative_expected_net': 1420}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 75953301 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 0.999999 USDC | -0.000058 USDC | 0.000000 USDC | 0.003584 USDC | -0.0034 | -36.42 |
| 75953301 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 0.999999 USDC | -0.000058 USDC | 0.000000 USDC | 0.003584 USDC | -0.0034 | -36.42 |
| 75953302 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 0.999999 USDC | -0.000058 USDC | 0.000000 USDC | 0.003584 USDC | -0.0034 | -36.42 |
| 75953303 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 0.999999 USDC | -0.000058 USDC | 0.000000 USDC | 0.003584 USDC | -0.0034 | -36.42 |
| 75953304 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 0.999999 USDC | -0.000058 USDC | 0.000000 USDC | 0.003584 USDC | -0.0034 | -36.42 |
| 75953304 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 0.999999 USDC | -0.000058 USDC | 0.000000 USDC | 0.003584 USDC | -0.0034 | -36.42 |
| 75953305 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 0.999999 USDC | -0.000058 USDC | 0.000000 USDC | 0.003584 USDC | -0.0034 | -36.42 |
| 75953306 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 0.999999 USDC | -0.000058 USDC | 0.000000 USDC | 0.003584 USDC | -0.0034 | -36.42 |
| 75953301 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 0.999999 USDC | -0.000149 USDC | 0.000000 USDC | 0.003584 USDC | -0.0034 | -37.33 |
| 75953301 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 0.999999 USDC | -0.000149 USDC | 0.000000 USDC | 0.003584 USDC | -0.0034 | -37.33 |

## Fiabilité et décision
- Observations ghost : 9434 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
