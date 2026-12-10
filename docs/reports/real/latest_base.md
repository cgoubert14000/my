# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-10T16:45:10+00:00 ; durée 262.69 min ; blocs 68574833 → 68653623 (12766 vus)

## Connexion
- Requêtes RPC : 132041 ; erreurs : 28 ; latence p50/p95 : 1,000.6/1,746.9 ms
- Rafraîchissements d'état : 12766 ; âge des données au dernier bloc : 9.91 s ; changements de frais LP observés (pools à frais dynamiques) : 12980
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 7701 ; cycles déclenchés par événement : 2351 ; avance médiane sur le rafraîchissement multicall : 243 ms
- Gaz : base fee 0.005002 gwei ; prix ETH (pool le plus profond) : 1,465.62 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 389 pools, 231 jetons, 11478 routes
- Par DEX : uniswap_v3 115, aerodrome 154, aerodrome_slipstream 82, pancakeswap_v3 29, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3551 (énumérés 235, par paires 0), mesurés 391, sous le plancher de 10000.0 $ : 2 → gardés 389 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1471.194469, 'cbBTC': 48220.241327, 'AERO': 0.331179}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,309,894 | 1,465.624232 | 68653657 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,806,046 | 0.030819 | 68653657 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,538,956 | 57.797113 | 68653657 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,974,065 | 0.030798 | 68653657 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,531,020 | 0.000021 | 68653657 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,265,807 | 1,464.903949 | 68653657 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,937,877 | 0.030810 | 68653657 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,502,874 | 0.997912 | 68653657 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,474,281 | 1,464.284688 | 68653657 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,360,162 | 3.059756 | 68653657 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,253,030 | 39,588.845979 | 68653657 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 169 | 1,779,544 | 1,464.408731 | 68653657 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,615,167 | 0.000021 | 68653657 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,363,192 | 1,170,577.892494 | 68653657 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,361,007 | 0.861680 | 68653657 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,347,493 | 0.030812 | 68653657 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,176,506 | 0.039491 | 68653657 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,150,003 | 57.447297 | 68653657 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,085,775 | 15.245504 | 68653657 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,064,282 | 0.000000 | 68653657 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,045,203 | 1,465.385338 | 68653657 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,042,559 | 89.400168 | 68653657 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 496 | 1,027,223 | 0.000021 | 68653657 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 883,898 | 0.005343 | 68653657 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 879,151 | 451.574385 | 68653657 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 810,690 | 14,643.659672 | 68653657 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 794,869 | 4,474.940064 | 68653657 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 759,700 | 32,370,671.071743 | 68653657 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 723,462 | 0.000000 | 68653657 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 697,339 | 0.000021 | 68653657 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 679,961 | 536,245.518028 | 68653657 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 677,051 | 0.012671 | 68653657 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 661,136 | 22,241,581.169024 | 68653657 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 638,342 | 0.106117 | 68653657 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 622,199 | 0.035342 | 68653657 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | USDC/NOCK | 3000 | 620,972 | 90.391570 | 68653657 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| aerodrome_slipstream | USDC/SAPIEN | 4605 | 619,632 | 31.202698 | 68653657 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 619,372 | 0.001633 | 68653657 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 517,279 | 1,128.165931 | 68653657 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 495,200 | 0.801173 | 68653657 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | CRV/cbBTC | 3000 | 491,440 | 0.000003 | 68653657 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 475,959 | 4,564,940.109034 | 68653657 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 474,561 | 0.277129 | 68653657 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 459,690 | 1,468.667546 | 68653657 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 451,299 | 0.025262 | 68653657 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 436,818 | 1.001292 | 68653657 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 436,091 | 1,464.761404 | 68653657 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4073 | 425,263 | 539,515.344181 | 68653657 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/AERO | 10000 | 421,633 | 4,443.330477 | 68653657 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 359,384 | 378.294013 | 68653657 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 350,144 | 1.915953 | 68653657 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 334,685 | 0.000007 | 68653657 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 311,617 | 0.040378 | 68653657 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 306,084 | 1.001364 | 68653657 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/MAI (stable) | 3000 | 303,803 | 1.377805 | 68653657 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 301,225 | 5,790.681390 | 68653657 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 287,839 | 2,878,379.386576 | 68653657 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2775 | 287,099 | 57.823042 | 68653657 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,173 | 31.415841 | 68653657 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,410 | 0.002835 | 68653657 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 15116 ; routes examinées : 173501448 ; candidats optimisés : 122168 ; net attendu > 0 : 9 ; dernier cycle 3123.3 ms
- Rejets (moteur) : {'spread_below_threshold': 168412734, 'liquidity_below_min': 2999155, 'negative_expected_net': 122159, 'borrow_bound_too_small': 18261, 'unquotable': 6118, 'cycle_budget_exhausted': 2601}
- Enregistrements de la session : 24254 ; net attendu > 0 : 9 ; simulés (eth_call de la vraie tx) : 1 (ok 1, échec 0) ; étiquettes ghost N+1 : 0/1 positives
- Décisions : {'REJECTED': 24254} ; motifs de rejet : {'below_safety_margin': 8, 'negative_expected_net': 24245, 'p_lower_below_threshold': 9, 'stale_data': 5}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 68647033 | WETH→[aerodrome]→BID→[aerodrome_slipstream]→WETH | 0.028589 WETH | 0.000124 WETH | 0.000000 WETH | 0.000002 WETH | 0.000121 WETH (0.1635 €) | 0.000121 WETH | 42.43 | 0.000 (n=36) | REJECTED | stale_data(4550ms>4000.0), p_lower_below_threshold(0.00<0.75) |
| 68595250 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.095175 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0057 €) | — | 0.44 | 0.126 (n=407) | REJECTED | below_safety_margin(4189285059135<19035034065384), p_lower_below_threshold(0.13<0.75) |
| 68595250 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 140.684928 USDC | 0.010266 USDC | 0.000000 USDC | 0.004075 USDC | 0.006191 USDC (0.0057 €) | — | 0.44 | 0.126 (n=407) | REJECTED | below_safety_margin(6191<28136), p_lower_below_threshold(0.13<0.75) |
| 68595250 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.024431 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0019 €) | — | 0.56 | 0.110 (n=33) | REJECTED | below_safety_margin(1378336467021<4886145851723), p_lower_below_threshold(0.11<0.75) |
| 68595250 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 35.656695 USDC | 0.005855 USDC | 0.000000 USDC | 0.003825 USDC | 0.002030 USDC (0.0019 €) | — | 0.57 | 0.110 (n=33) | REJECTED | below_safety_margin(2030<7131), p_lower_below_threshold(0.11<0.75) |
| 68601676 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.038906 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0017 €) | — | 0.33 | 0.106 (n=135) | REJECTED | below_safety_margin(1280232399978<7781270880989), stale_data(4571ms>4000.0), p_lower_below_threshold(0.11<0.75) |
| 68601676 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.038906 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0017 €) | — | 0.33 | 0.106 (n=135) | REJECTED | below_safety_margin(1280232399978<7781270880989), stale_data(4903ms>4000.0), p_lower_below_threshold(0.11<0.75) |
| 68601676 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 56.651864 USDC | 0.005185 USDC | 0.000000 USDC | 0.003309 USDC | 0.001876 USDC (0.0017 €) | — | 0.33 | 0.106 (n=135) | REJECTED | below_safety_margin(1876<11330), stale_data(4576ms>4000.0), p_lower_below_threshold(0.11<0.75) |
| 68601676 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 56.651864 USDC | 0.005185 USDC | 0.000000 USDC | 0.003309 USDC | 0.001876 USDC (0.0017 €) | — | 0.33 | 0.106 (n=135) | REJECTED | below_safety_margin(1876<11330), stale_data(4908ms>4000.0), p_lower_below_threshold(0.11<0.75) |

## Fiabilité et décision
- Observations ghost : 9227 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
