# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-20T10:55:53+00:00 ; durée 330.07 min ; blocs 72769852 → 72868865 (36604 vus)

## Connexion
- Requêtes RPC : 313128 ; erreurs : 65 ; latence p50/p95 : 104.8/735.3 ms
- Rafraîchissements d'état : 36604 ; âge des données au dernier bloc : 5.33 s ; changements de frais LP observés (pools à frais dynamiques) : 7310
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 31239 ; cycles déclenchés par événement : 10154 ; avance médiane sur le rafraîchissement multicall : 148 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,549.87 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 382 pools, 224 jetons, 11982 routes
- Par DEX : uniswap_v3 114, aerodrome 150, aerodrome_slipstream 81, pancakeswap_v3 27, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 128 (rejetés 2) → 533 jetons ; pools candidats 3497 (énumérés 228, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 3 → gardés 382 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1542.832238, 'cbBTC': 46287.754292, 'AERO': 0.41206}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,241,225 | 1,549.869192 | 72868866 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,271,141 | 0.033392 | 72868866 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,209,128 | 52.209020 | 72868866 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,582,731 | 0.033380 | 72868866 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,722,517 | 1,547.086166 | 72868866 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,395,090 | 0.000022 | 72868866 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,724,506 | 1,546.582488 | 72868866 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,718,358 | 0.033380 | 72868866 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,553,630 | 2.367101 | 72868866 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,440,894 | 1.000000 | 72868866 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,267,982 | 43,687.200393 | 72868866 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 200 | 1,837,446 | 1,546.629763 | 72868866 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,691,916 | 0.000022 | 72868866 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,383,988 | 1,269,967.642909 | 72868866 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,337,496 | 52.296228 | 72868866 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,286,862 | 0.033394 | 72868866 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,267,908 | 0.033623 | 72868866 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,099,711 | 0.000000 | 72868866 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,075,218 | 1,550.131216 | 72868866 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,053,995 | 87.470654 | 72868866 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,018,727 | 18.094016 | 72868866 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | CLANKER/WETH | 10000 | 956,313 | 0.005430 | 72868866 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 448 | 949,768 | 0.000022 | 72868866 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 918,030 | 478.970498 | 72868866 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 897,242 | 0.868923 | 72868866 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/AERO | 3000 | 880,105 | 3,665.097705 | 72868866 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 813,491 | 30,757,341.656684 | 72868866 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 811,077 | 0.000000 | 72868866 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 800,046 | 14,333.816694 | 72868866 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4535 | 760,872 | 24.384198 | 72868866 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/BRETT | 10000 | 699,859 | 580,302.744383 | 72868866 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 674,911 | 0.000022 | 72868866 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/TOSHI | 10000 | 650,207 | 24,233,502.548881 | 72868866 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 645,484 | 878.475413 | 72868866 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | XDP/USDC | 100 | 624,536 | 0.010904 | 72868866 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | ELSA/USDC | 100 | 624,433 | 0.101383 | 72868866 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 623,596 | 0.035449 | 72868866 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 615,938 | 0.001695 | 72868866 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 609,501 | 93.826208 | 72868866 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | CRV/cbBTC | 3000 | 606,174 | 0.000003 | 72868866 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 541,552 | 1.000699 | 72868866 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 524,541 | 0.798482 | 72868866 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 518,178 | 0.328359 | 72868866 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 517,477 | 4,329,365.609286 | 72868866 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 480,797 | 3,689.109042 | 72868866 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 467,920 | 0.026524 | 72868866 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 432,813 | 582,927.088978 | 72868866 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 432,360 | 1,547.151498 | 72868866 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 385,772 | 346.078671 | 72868866 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | WETH/USDC | 3000 | 375,132 | 1,551.123834 | 72868866 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/USDT | 8 | 372,602 | 1.000618 | 72868866 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 361,355 | 0.000009 | 72868866 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 344,139 | 2.321411 | 72868866 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/MORPHO | 10000 | 319,638 | 0.565975 | 72868866 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | AWE/USDC | 3000 | 314,241 | 0.041061 | 72868866 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 306,044 | 0.314428 | 72868866 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,493 | 1.357931 | 72868866 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 300,244 | 6,080.330893 | 72868866 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 291,647 | 3,152,662.671302 | 72868866 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/AERO | 10000 | 291,637 | 3,690.665670 | 72868866 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 46757 ; routes examinées : 560242374 ; candidats optimisés : 437956 ; net attendu > 0 : 0 ; dernier cycle 1292.8 ms
- Rejets (moteur) : {'spread_below_threshold': 546065622, 'liquidity_below_min': 8930245, 'negative_expected_net': 437956, 'borrow_bound_too_small': 413095, 'unquotable': 14410, 'cycle_budget_exhausted': 14161}
- Enregistrements de la session : 69656 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 69656} ; motifs de rejet : {'negative_expected_net': 69656}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 72817828 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 1.572857 USDC | 0.000389 USDC | 0.000000 USDC | 0.000587 USDC | -0.0002 | -1.26 |
| 72817828 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.001088 WETH | 0.000000 WETH | 0.000000 WETH | 0.000000 WETH | -0.0002 | -1.18 |
| 72817828 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 1.488120 USDC | 0.000303 USDC | 0.000000 USDC | 0.000587 USDC | -0.0003 | -1.91 |
| 72817828 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.000902 WETH | 0.000000 WETH | 0.000000 WETH | 0.000000 WETH | -0.0003 | -2.04 |
| 72817828 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 1.282379 USDC | 0.000251 USDC | 0.000000 USDC | 0.000587 USDC | -0.0003 | -2.62 |
| 72817828 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.000902 WETH | 0.000000 WETH | 0.000000 WETH | 0.000000 WETH | -0.0003 | -2.42 |
| 72817828 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→cbBTC | 0.000032 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0004 | -3.12 |
| 72817828 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.001431 WETH | -0.000000 WETH | 0.000000 WETH | 0.000001 WETH | -0.0007 | -3.65 |
| 72817828 | USDC→[aerodrome_slipstream]→USDT→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 0.999999 USDC | -0.000023 USDC | 0.000000 USDC | 0.000786 USDC | -0.0007 | -8.09 |
| 72817828 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→USDT→[aerodrome_slipstream]→WETH | 0.000646 WETH | -0.000000 WETH | 0.000000 WETH | 0.000001 WETH | -0.0007 | -8.10 |

## Fiabilité et décision
- Observations ghost : 9361 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
