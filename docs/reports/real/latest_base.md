# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-17T14:13:28+00:00 ; durée 39.37 min ; blocs 71620327 → 71632147 (3065 vus)

## Connexion
- Requêtes RPC : 27269 ; erreurs : 0 ; latence p50/p95 : 348.9/1,158.2 ms
- Rafraîchissements d'état : 3065 ; âge des données au dernier bloc : 3.89 s ; changements de frais LP observés (pools à frais dynamiques) : 1330
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 4679 ; cycles déclenchés par événement : 1622 ; avance médiane sur le rafraîchissement multicall : 196 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,444.02 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 223 jetons, 11460 routes
- Par DEX : uniswap_v3 116, aerodrome 148 (quarantaine 2), aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3498 (énumérés 228, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1438.526518, 'cbBTC': 45471.041111, 'AERO': 0.3339}
- Pools en quarantaine : 2 — aerodrome:WETH/fBOMB@0x4F9Dc2: simulation failed ×5 (model/chain mismatch) — until block 71628760; aerodrome:fBOMB/cbBTC@0x3d36Cf: simulation failed ×5 (model/chain mismatch) — until block 71628760

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,713,179 | 1,444.020747 | 71632147 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,759,179 | 0.031882 | 71632147 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 6,561,296 | 54.718272 | 71632147 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,968,440 | 0.031802 | 71632147 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,315,431 | 0.000022 | 71632147 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,226,478 | 1,446.455418 | 71632147 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,844,812 | 0.031893 | 71632147 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,471,522 | 1,445.978182 | 71632147 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,382,772 | 0.999326 | 71632147 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,313,049 | 2.989342 | 71632147 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,153,663 | 42,058.256711 | 71632147 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 200 | 1,759,112 | 1,445.833670 | 71632147 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,577,255 | 0.000022 | 71632147 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,983 | 0.869784 | 71632147 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,344,310 | 1,168,464.958053 | 71632147 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2580 | 1,253,013 | 0.031816 | 71632147 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,241,608 | 54.638374 | 71632147 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,224,416 | 0.038076 | 71632147 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,073,329 | 84.347737 | 71632147 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,046,244 | 16.818926 | 71632147 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v2 | WETH/USDC | 3000 | 1,038,446 | 1,443.554559 | 71632147 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,018,832 | 0.000000 | 71632147 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 980,586 | 0.006133 | 71632147 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 970,581 | 0.000022 | 71632147 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 868,482 | 447.468689 | 71632147 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 787,018 | 14,057.723558 | 71632147 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4550 | 771,379 | 23.879760 | 71632147 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 748,649 | 32,223,877.824677 | 71632147 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | WETH/AERO | 3000 | 739,402 | 4,310.531655 | 71632147 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 718,072 | 0.000000 | 71632147 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 673,349 | 0.000022 | 71632147 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | ELSA/USDC | 100 | 657,100 | 0.112014 | 71632147 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/BRETT | 10000 | 656,495 | 568,762.837683 | 71632147 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 635,419 | 22,370,116.081067 | 71632147 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 617,940 | 91.280843 | 71632147 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 604,509 | 0.033755 | 71632147 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/MORPHO | 3000 | 601,129 | 1,000.856384 | 71632147 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | XDP/USDC | 100 | 600,865 | 0.010130 | 71632147 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 592,721 | 0.001648 | 71632147 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 555,086 | 0.000003 | 71632147 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 497,616 | 1.000890 | 71632147 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 490,752 | 4,176,534.100898 | 71632147 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 488,528 | 0.799116 | 71632147 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 483,149 | 0.286251 | 71632147 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 471,821 | 0.026863 | 71632147 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 414,853 | 4,280.267400 | 71632147 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4061 | 407,260 | 572,072.522230 | 71632147 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 406,973 | 1,445.386044 | 71632147 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | USDC/USDT | 8 | 371,236 | 1.000880 | 71632147 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 362,716 | 1,447.610099 | 71632147 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 361,225 | 358.866017 | 71632147 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 340,011 | 2.158786 | 71632147 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 330,939 | 0.000007 | 71632147 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 322,465 | 0.043238 | 71632147 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,728 | 1.356080 | 71632147 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | WETH/VVV | 8415 | 281,446 | 54.730301 | 71632147 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | WETH/SPX | 10000 | 281,216 | 6,016.610578 | 71632147 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/TALNT | 3000 | 258,561 | 30.838094 | 71632147 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| uniswap_v3 | WETH/DEGEN | 3000 | 258,003 | 3,046,043.956734 | 71632147 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/USDC | 100 | 256,621 | 1,445.976414 | 71632147 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |

## Recherche d'opportunités
- Cycles : 4686 ; routes examinées : 53701560 ; candidats optimisés : 25737 ; net attendu > 0 : 5 ; dernier cycle 126.0 ms
- Rejets (moteur) : {'spread_below_threshold': 52189368, 'liquidity_below_min': 751135, 'pool_quarantined': 185094, 'negative_expected_net': 25732, 'borrow_bound_too_small': 4704, 'cycle_budget_exhausted': 665, 'unquotable': 396}
- Enregistrements de la session : 1013 ; net attendu > 0 : 5 ; simulés (eth_call de la vraie tx) : 5 (ok 0, échec 5) ; étiquettes ghost N+1 : 0/3 positives
- Décisions : {'REJECTED': 1013} ; motifs de rejet : {'negative_expected_net': 1008, 'p_lower_below_threshold': 5, 'price_impact': 5, 'simulation_failed': 5}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 71628256 | cbBTC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome_slipstream]→cbBTC | 0.000022 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 4.55 | 0.192 (n=357) | REJECTED | price_impact(200bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.19<0.75) |
| 71628256 | cbBTC→[aerodrome]→fBOMB→[aerodrome]→WETH→[pancakeswap_v3]→cbBTC | 0.000022 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 4.55 | 0.221 (n=151) | REJECTED | price_impact(200bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.22<0.75) |
| 71628256 | cbBTC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome_slipstream]→cbBTC | 0.000022 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 4.55 | 0.192 (n=357) | REJECTED | price_impact(200bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.19<0.75) |
| 71628256 | cbBTC→[aerodrome]→fBOMB→[aerodrome]→WETH→[pancakeswap_v3]→cbBTC | 0.000022 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 4.55 | 0.221 (n=151) | REJECTED | price_impact(200bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.22<0.75) |
| 71628460 | cbBTC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome_slipstream]→cbBTC | 0.000022 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 4.55 | 0.191 (n=358) | REJECTED | price_impact(198bps>150.0), simulation_failed:revert 0xa932492f, p_lower_below_threshold(0.19<0.75) |

## Fiabilité et décision
- Observations ghost : 9334 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
