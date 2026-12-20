# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-20T13:05:45+00:00 ; durée 106.97 min ; blocs 72875729 → 72907813 (7970 vus)

## Connexion
- Requêtes RPC : 71748 ; erreurs : 0 ; latence p50/p95 : 234.8/1,458.4 ms
- Rafraîchissements d'état : 7970 ; âge des données au dernier bloc : 7.49 s ; changements de frais LP observés (pools à frais dynamiques) : 2443
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 7163 ; cycles déclenchés par événement : 2285 ; avance médiane sur le rafraîchissement multicall : 202 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,553.01 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 225 jetons, 11992 routes
- Par DEX : uniswap_v3 116, aerodrome 150, aerodrome_slipstream 82, pancakeswap_v3 27, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 128 (rejetés 2) → 533 jetons ; pools candidats 3497 (énumérés 229, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1548.278399, 'cbBTC': 46394.886333, 'AERO': 0.420697}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,285,997 | 1,553.009243 | 72907815 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,212,446 | 0.033444 | 72907815 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,296,640 | 51.170914 | 72907816 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,576,659 | 0.033380 | 72907815 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,740,746 | 1,556.732548 | 72907816 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,394,139 | 0.000021 | 72907815 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,720,208 | 0.033437 | 72907815 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,713,639 | 1,556.169637 | 72907815 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,559,019 | 2.357143 | 72907815 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,442,045 | 1.000000 | 72907815 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,272,769 | 43,679.805826 | 72907815 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,840,808 | 1,556.182766 | 72907815 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,691,079 | 0.000022 | 72907815 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,386,397 | 1,270,691.234388 | 72907815 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,360,758 | 0.868893 | 72907815 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,342,766 | 51.134593 | 72907815 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,287,787 | 0.033394 | 72907815 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,277,094 | 0.032876 | 72907815 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,101,372 | 0.000000 | 72907815 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,076,309 | 1,553.225265 | 72907815 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,053,972 | 87.474437 | 72907815 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,016,545 | 18.202697 | 72907815 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | CLANKER/WETH | 10000 | 957,332 | 0.005458 | 72907815 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 460 | 949,475 | 0.000021 | 72907815 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 918,494 | 481.861216 | 72907815 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 882,390 | 3,669.066741 | 72907815 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 818,806 | 31,034,410.172195 | 72907815 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 809,699 | 0.000000 | 72907815 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 798,972 | 14,394.331903 | 72907815 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 754,100 | 24.690036 | 72907815 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/BRETT | 10000 | 696,265 | 592,901.736589 | 72907815 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 676,070 | 0.000021 | 72907815 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/TOSHI | 10000 | 647,071 | 24,521,021.706131 | 72907815 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 645,665 | 895.757506 | 72907815 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | ELSA/USDC | 100 | 629,826 | 0.103060 | 72907815 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | XDP/USDC | 100 | 622,716 | 0.010842 | 72907815 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 618,865 | 0.035019 | 72907815 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 616,854 | 0.001698 | 72907815 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 608,239 | 94.215871 | 72907815 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | CRV/cbBTC | 3000 | 591,870 | 0.000003 | 72907815 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 541,558 | 1.000638 | 72907815 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 525,603 | 0.798482 | 72907815 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 518,975 | 0.329355 | 72907815 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 518,463 | 4,330,410.598546 | 72907815 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 482,299 | 3,675.522277 | 72907815 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 466,836 | 0.026433 | 72907815 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 433,107 | 1,556.699633 | 72907815 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 428,854 | 594,227.715406 | 72907815 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 386,559 | 346.069130 | 72907815 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | WETH/USDC | 3000 | 375,390 | 1,560.618021 | 72907815 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/USDT | 8 | 372,618 | 1.000609 | 72907815 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 359,953 | 0.000009 | 72907815 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 344,386 | 2.321413 | 72907815 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/MORPHO | 10000 | 315,223 | 0.571173 | 72907815 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | AWE/USDC | 3000 | 313,062 | 0.040753 | 72907815 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 302,126 | 6,029.156720 | 72907815 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,493 | 1.357931 | 72907815 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/AERO | 10000 | 292,798 | 3,680.338028 | 72907815 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |
| uniswap_v3 | WETH/DEGEN | 3000 | 292,407 | 3,149,193.225181 | 72907815 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8409 | 286,623 | 51.185328 | 72907815 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 10252 ; routes examinées : 122941984 ; candidats optimisés : 151828 ; net attendu > 0 : 56 ; dernier cycle 1412.8 ms
- Rejets (moteur) : {'spread_below_threshold': 120055064, 'liquidity_below_min': 1804155, 'borrow_bound_too_small': 236244, 'negative_expected_net': 151772, 'cycle_budget_exhausted': 2965}
- Enregistrements de la session : 30533 ; net attendu > 0 : 12 ; simulés (eth_call de la vraie tx) : 2 (ok 0, échec 2) ; étiquettes ghost N+1 : 2/2 positives
- Décisions : {'REJECTED': 30533} ; motifs de rejet : {'below_safety_margin': 10, 'negative_expected_net': 30521, 'p_lower_below_threshold': 12, 'simulation_failed': 2}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 72881233 | USDC→[aerodrome_slipstream]→USDbC→[aerodrome]→AERO→[uniswap_v3]→USDC | 35.614359 USDC | 0.025066 USDC | 0.000000 USDC | 0.004443 USDC | 0.020623 USDC (0.0190 €) | — | 5.79 | 0.193 (n=360) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.19<0.75) |
| 72881233 | USDC→[aerodrome]→AERO→[uniswap_v3]→USDC | 45.009918 USDC | 0.013339 USDC | 0.000000 USDC | 0.003266 USDC | 0.010073 USDC (0.0093 €) | — | 2.24 | 0.241 (n=36) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.24<0.75) |
| 72881233 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→AERO→[uniswap_v3]→USDC | 26.169337 USDC | 0.006886 USDC | 0.000000 USDC | 0.004443 USDC | 0.002443 USDC (0.0022 €) | — | 0.93 | 0.360 (n=177) | REJECTED | below_safety_margin(2443<5233), p_lower_below_threshold(0.36<0.75) |
| 72881233 | WETH→[aerodrome]→AERO→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.017025 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0022 €) | — | 0.92 | 0.360 (n=177) | REJECTED | below_safety_margin(1567358440004<3404946653494), p_lower_below_threshold(0.36<0.75) |
| 72881233 | USDC→[uniswap_v3]→WETH→[aerodrome]→AERO→[uniswap_v3]→USDC | 25.269847 USDC | 0.006674 USDC | 0.000000 USDC | 0.004443 USDC | 0.002231 USDC (0.0021 €) | — | 0.88 | 0.288 (n=259) | REJECTED | below_safety_margin(2231<5053), p_lower_below_threshold(0.29<0.75) |
| 72881233 | WETH→[aerodrome]→AERO→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.016308 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0020 €) | — | 0.88 | 0.288 (n=259) | REJECTED | below_safety_margin(1430330684848<3261557641735), p_lower_below_threshold(0.29<0.75) |
| 72881233 | USDC→[aerodrome_slipstream]→WETH→[aerodrome]→AERO→[uniswap_v3]→USDC | 24.844649 USDC | 0.006305 USDC | 0.000000 USDC | 0.004443 USDC | 0.001862 USDC (0.0017 €) | — | 0.75 | 0.288 (n=259) | REJECTED | below_safety_margin(1862<4968), p_lower_below_threshold(0.29<0.75) |
| 72881233 | WETH→[aerodrome]→AERO→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.016170 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0017 €) | — | 0.74 | 0.288 (n=259) | REJECTED | below_safety_margin(1193338415699<3234008729989), p_lower_below_threshold(0.29<0.75) |
| 72881233 | USDC→[sushiswap_v3]→WETH→[aerodrome]→AERO→[uniswap_v3]→USDC | 19.717152 USDC | 0.005651 USDC | 0.000000 USDC | 0.004443 USDC | 0.001208 USDC (0.0011 €) | — | 0.61 | 0.288 (n=259) | REJECTED | below_safety_margin(1208<3943), p_lower_below_threshold(0.29<0.75) |
| 72881233 | WETH→[aerodrome]→AERO→[uniswap_v3]→USDC→[sushiswap_v3]→WETH | 0.012728 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0011 €) | — | 0.61 | 0.288 (n=259) | REJECTED | below_safety_margin(771237724977<2545549875393), p_lower_below_threshold(0.29<0.75) |
| 72881233 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→AERO→[uniswap_v3]→USDC | 21.867804 USDC | 0.005240 USDC | 0.000000 USDC | 0.004443 USDC | 0.000797 USDC (0.0007 €) | — | 0.36 | 0.360 (n=177) | REJECTED | below_safety_margin(797<4373), p_lower_below_threshold(0.36<0.75) |
| 72881233 | WETH→[aerodrome]→AERO→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.014122 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0007 €) | — | 0.36 | 0.360 (n=177) | REJECTED | below_safety_margin(506377960450<2824388838607), p_lower_below_threshold(0.36<0.75) |

## Fiabilité et décision
- Observations ghost : 9363 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
