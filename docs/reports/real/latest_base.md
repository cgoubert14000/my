# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-25T02:19:59+00:00 ; durée 308.3 min ; blocs 74781610 → 74874103 (16033 vus)

## Connexion
- Requêtes RPC : 223077 ; erreurs : 200 ; latence p50/p95 : 203.0/1,016.6 ms
- Rafraîchissements d'état : 16034 ; âge des données au dernier bloc : 3.83 s ; changements de frais LP observés (pools à frais dynamiques) : 7525
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 17238 ; cycles déclenchés par événement : 4810 ; avance médiane sur le rafraîchissement multicall : 132 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,567.75 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 379 pools, 220 jetons, 11470 routes
- Par DEX : uniswap_v3 119, aerodrome 146, aerodrome_slipstream 78, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 123 (rejetés 2) → 528 jetons ; pools candidats 3463 (énumérés 223, par paires 0), mesurés 381, sous le plancher de 10000.0 $ : 2 → gardés 379 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1542.293012, 'cbBTC': 48462.813775, 'AERO': 0.395049}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,118,430 | 1,567.747162 | 74874103 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 26,313,684 | 0.031708 | 74874103 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,679,912 | 47.069812 | 74874103 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,645,220 | 0.031690 | 74874103 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,911,516 | 1,568.961834 | 74874103 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,472,156 | 0.000020 | 74874103 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,748,165 | 1,568.431618 | 74874103 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,665,502 | 0.031716 | 74874103 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,600,987 | 0.999528 | 74874103 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,475,986 | 2.440824 | 74874103 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,206,582 | 47,219.400581 | 74874103 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 123 | 1,866,510 | 1,568.395598 | 74874103 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,825,976 | 0.000020 | 74874103 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,341,640 | 47.007447 | 74874103 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,338,666 | 0.031673 | 74874103 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,311,772 | 1,446,447.951763 | 74874103 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,308,147 | 0.030189 | 74874103 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,097,675 | 0.864917 | 74874103 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v2 | WETH/USDC | 3000 | 1,082,267 | 1,567.385375 | 74874103 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,068,188 | 15.924271 | 74874103 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,057,869 | 86.831112 | 74874103 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,056,404 | 0.000000 | 74874103 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 412 | 1,002,542 | 0.000020 | 74874103 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 1,000,615 | 0.005626 | 74874103 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 930,748 | 466.802314 | 74874103 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 875,592 | 3,830.608367 | 74874103 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 873,334 | 0.000000 | 74874103 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 844,153 | 14,717.682271 | 74874103 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 823,835 | 31,258,547.660060 | 74874103 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4520 | 807,854 | 22.556026 | 74874103 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 726,347 | 0.000020 | 74874103 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 711,760 | 571,058.393837 | 74874103 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 686,634 | 22,579,464.003205 | 74874103 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 685,753 | 0.013105 | 74874103 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 660,877 | 1,010.798826 | 74874103 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 656,993 | 0.038627 | 74874103 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 645,113 | 0.001638 | 74874103 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 591,502 | 99.623020 | 74874103 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 587,730 | 0.422087 | 74874103 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | ELSA/USDC | 100 | 580,826 | 0.088494 | 74874103 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 530,762 | 0.797874 | 74874103 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 528,649 | 4,250,953.365782 | 74874103 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 501,028 | 0.000003 | 74874103 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 500,510 | 1.000734 | 74874103 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 493,200 | 0.028592 | 74874103 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 474,306 | 3,853.537288 | 74874103 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4040 | 441,671 | 569,511.674109 | 74874103 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 427,308 | 1,569.054497 | 74874103 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 407,392 | 350.894891 | 74874103 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 392,243 | 1.936693 | 74874103 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | USDC/USDT | 8 | 385,623 | 1.000663 | 74874103 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 372,847 | 1,573.234311 | 74874103 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 372,734 | 0.000008 | 74874103 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 323,105 | 0.328860 | 74874103 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | AWE/USDC | 3000 | 319,748 | 0.042513 | 74874103 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 294,385 | 1.351522 | 74874103 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 293,178 | 5,909.682620 | 74874103 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 288,414 | 0.031714 | 74874103 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| uniswap_v3 | WETH/DEGEN | 3000 | 285,846 | 3,366,805.639363 | 74874103 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | EURC/USDC | 500 | 285,587 | 1.070506 | 74874103 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |

## Recherche d'opportunités
- Cycles : 20843 ; routes examinées : 239069210 ; candidats optimisés : 122204 ; net attendu > 0 : 2 ; dernier cycle 376.9 ms
- Rejets (moteur) : {'spread_below_threshold': 232844380, 'liquidity_below_min': 3701625, 'negative_expected_net': 122202, 'borrow_bound_too_small': 27072, 'cycle_budget_exhausted': 13811}
- Enregistrements de la session : 16791 ; net attendu > 0 : 2 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 16791} ; motifs de rejet : {'below_safety_margin': 2, 'negative_expected_net': 16789, 'p_lower_below_threshold': 2}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 74803381 | USDC→[aerodrome_slipstream]→USDbC→[aerodrome]→AERO→[uniswap_v3]→USDC | 17.739922 USDC | 0.006578 USDC | 0.000000 USDC | 0.004503 USDC | 0.002075 USDC (0.0019 €) | — | 1.17 | 0.288 (n=259) | REJECTED | below_safety_margin(2075<3547), p_lower_below_threshold(0.29<0.75) |
| 74803381 | USDC→[aerodrome_slipstream]→USDbC→[aerodrome]→AERO→[uniswap_v3]→USDC | 17.739922 USDC | 0.006578 USDC | 0.000000 USDC | 0.004503 USDC | 0.002075 USDC (0.0019 €) | — | 1.17 | 0.288 (n=259) | REJECTED | below_safety_margin(2075<3547), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9430 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
