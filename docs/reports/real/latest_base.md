# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-10T16:08:39+00:00 ; durée 226.18 min ; blocs 68574833 → 68642683 (11257 vus)

## Connexion
- Requêtes RPC : 114058 ; erreurs : 28 ; latence p50/p95 : 434.9/1,582.7 ms
- Rafraîchissements d'état : 11257 ; âge des données au dernier bloc : 7.45 s ; changements de frais LP observés (pools à frais dynamiques) : 11432
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 7701 ; cycles déclenchés par événement : 2351 ; avance médiane sur le rafraîchissement multicall : 243 ms
- Gaz : base fee 0.005007 gwei ; prix ETH (pool le plus profond) : 1,458.74 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 389 pools, 231 jetons, 11478 routes
- Par DEX : uniswap_v3 115, aerodrome 154, aerodrome_slipstream 82, pancakeswap_v3 29, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3551 (énumérés 235, par paires 0), mesurés 391, sous le plancher de 10000.0 $ : 2 → gardés 389 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1471.194469, 'cbBTC': 48220.241327, 'AERO': 0.331179}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,042,825 | 1,458.738442 | 68642702 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,697,765 | 0.030845 | 68642702 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,548,064 | 57.096202 | 68642702 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,944,422 | 0.030786 | 68642702 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,356,976 | 0.000021 | 68642702 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,240,854 | 1,461.414105 | 68642702 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,923,325 | 0.030833 | 68642702 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,489,079 | 0.997912 | 68642702 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,461,400 | 1,461.947698 | 68642702 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,357,800 | 3.065889 | 68642702 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,242,147 | 39,599.404776 | 68642702 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 239 | 1,771,352 | 1,461.807422 | 68642702 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,606,185 | 0.000021 | 68642702 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,361,489 | 0.861680 | 68642702 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,356,788 | 1,170,577.892494 | 68642702 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,340,588 | 0.030799 | 68642702 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,186,096 | 0.039088 | 68642702 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,146,662 | 56.696740 | 68642702 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,085,880 | 15.241675 | 68642702 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,059,304 | 0.000000 | 68642702 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,042,742 | 1,458.889710 | 68642702 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,042,559 | 89.400168 | 68642702 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,022,155 | 0.000021 | 68642702 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 882,324 | 0.005362 | 68642702 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 875,038 | 451.076578 | 68642702 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 806,530 | 14,639.676281 | 68642702 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 792,808 | 4,466.227311 | 68642702 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 756,083 | 32,376,424.167038 | 68642702 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 712,736 | 0.000000 | 68642702 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | XDP/USDC | 100 | 696,721 | 0.012824 | 68642702 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 693,748 | 0.000021 | 68642702 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 677,837 | 533,840.853719 | 68642702 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 659,522 | 22,154,871.203863 | 68642702 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 633,749 | 0.104699 | 68642702 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | USDC/NOCK | 3000 | 631,635 | 87.365524 | 68642702 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| aerodrome_slipstream | USDC/SAPIEN | 4510 | 624,395 | 30.877107 | 68642702 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | QUID/USDC | 100 | 623,999 | 0.035507 | 68642702 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 617,416 | 0.001641 | 68642702 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 514,854 | 1,127.876797 | 68642702 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | CRV/cbBTC | 3000 | 493,430 | 0.000003 | 68642702 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 492,874 | 0.801173 | 68642702 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 474,561 | 0.277129 | 68642702 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 473,870 | 4,562,110.782206 | 68642702 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 458,610 | 1,464.657450 | 68642702 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 451,206 | 0.025255 | 68642702 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 436,823 | 1.001393 | 68642702 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 434,254 | 1,461.383219 | 68642702 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 424,255 | 535,701.018176 | 68642702 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/AERO | 10000 | 420,219 | 4,435.173016 | 68642702 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 358,215 | 378.224673 | 68642702 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 349,801 | 1.903211 | 68642702 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 333,557 | 0.000007 | 68642702 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 311,145 | 0.040256 | 68642702 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 303,803 | 1.377805 | 68642702 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 301,619 | 1.001352 | 68642702 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 299,810 | 5,790.681390 | 68642702 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 287,559 | 2,857,832.997438 | 68642702 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2772 | 286,461 | 57.105257 | 68642702 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 273,751 | 0.030841 | 68642702 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/TALNT | 3000 | 256,121 | 31.428417 | 68642702 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 13607 ; routes examinées : 156181146 ; candidats optimisés : 108102 ; net attendu > 0 : 8 ; dernier cycle 526.2 ms
- Rejets (moteur) : {'spread_below_threshold': 151603859, 'liquidity_below_min': 2714427, 'negative_expected_net': 108094, 'borrow_bound_too_small': 16732, 'unquotable': 5678, 'cycle_budget_exhausted': 2212}
- Enregistrements de la session : 20937 ; net attendu > 0 : 8 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 20937} ; motifs de rejet : {'below_safety_margin': 8, 'negative_expected_net': 20929, 'p_lower_below_threshold': 8, 'stale_data': 4}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 68595250 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.095175 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0057 €) | — | 0.44 | 0.126 (n=407) | REJECTED | below_safety_margin(4189285059135<19035034065384), p_lower_below_threshold(0.13<0.75) |
| 68595250 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 140.684928 USDC | 0.010266 USDC | 0.000000 USDC | 0.004075 USDC | 0.006191 USDC (0.0057 €) | — | 0.44 | 0.126 (n=407) | REJECTED | below_safety_margin(6191<28136), p_lower_below_threshold(0.13<0.75) |
| 68595250 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.024431 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0019 €) | — | 0.56 | 0.110 (n=33) | REJECTED | below_safety_margin(1378336467021<4886145851723), p_lower_below_threshold(0.11<0.75) |
| 68595250 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 35.656695 USDC | 0.005855 USDC | 0.000000 USDC | 0.003825 USDC | 0.002030 USDC (0.0019 €) | — | 0.57 | 0.110 (n=33) | REJECTED | below_safety_margin(2030<7131), p_lower_below_threshold(0.11<0.75) |
| 68601676 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.038906 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0017 €) | — | 0.33 | 0.106 (n=135) | REJECTED | below_safety_margin(1280232399978<7781270880989), stale_data(4571ms>4000.0), p_lower_below_threshold(0.11<0.75) |
| 68601676 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.038906 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0017 €) | — | 0.33 | 0.106 (n=135) | REJECTED | below_safety_margin(1280232399978<7781270880989), stale_data(4903ms>4000.0), p_lower_below_threshold(0.11<0.75) |
| 68601676 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 56.651864 USDC | 0.005185 USDC | 0.000000 USDC | 0.003309 USDC | 0.001876 USDC (0.0017 €) | — | 0.33 | 0.106 (n=135) | REJECTED | below_safety_margin(1876<11330), stale_data(4576ms>4000.0), p_lower_below_threshold(0.11<0.75) |
| 68601676 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 56.651864 USDC | 0.005185 USDC | 0.000000 USDC | 0.003309 USDC | 0.001876 USDC (0.0017 €) | — | 0.33 | 0.106 (n=135) | REJECTED | below_safety_margin(1876<11330), stale_data(4908ms>4000.0), p_lower_below_threshold(0.11<0.75) |

## Fiabilité et décision
- Observations ghost : 9226 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
