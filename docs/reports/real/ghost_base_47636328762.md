# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-06T12:08:12+00:00 ; durée 112.19 min ; blocs 66808891 → 66842558 (8771 vus)

## Connexion
- Requêtes RPC : 72610 ; erreurs : 0 ; latence p50/p95 : 361.8/1,185.6 ms
- Rafraîchissements d'état : 8771 ; âge des données au dernier bloc : 4.98 s ; changements de frais LP observés (pools à frais dynamiques) : 4993
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 0 ; cycles déclenchés par événement : 0 ; avance médiane sur le rafraîchissement multicall : — ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,405.20 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 376 pools, 225 jetons, 11284 routes
- Par DEX : uniswap_v3 110, aerodrome 154, aerodrome_slipstream 77, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3523 (énumérés 231, par paires 0), mesurés 378, sous le plancher de 10000.0 $ : 2 → gardés 376 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1409.083986, 'cbBTC': 44771.45731, 'AERO': 0.319741}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 70,958,858 | 1,405.202109 | 66842558 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,075,497 | 0.031200 | 66842558 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,197,981 | 59.342154 | 66842558 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,163,027 | 0.031242 | 66842558 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,212,250 | 0.000022 | 66842558 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,107,246 | 1,403.365093 | 66842558 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,822,876 | 0.031188 | 66842558 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,383,890 | 3.099914 | 66842558 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,370,610 | 0.997897 | 66842558 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,366,052 | 1,403.580714 | 66842558 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | WETH/KTA | 3000 | 2,072,500 | 43,009.965230 | 66842558 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 100 | 1,768,825 | 1,403.595335 | 66842558 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,468,586 | 0.852409 | 66842558 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,345,197 | 0.000022 | 66842558 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,296,468 | 1,189,661.806140 | 66842558 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,293,938 | 0.031229 | 66842558 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,115,262 | 14.234262 | 66842558 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,084,561 | 0.000000 | 66842558 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,058,047 | 59.196076 | 66842558 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,043,259 | 0.042351 | 66842558 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,035,645 | 90.597715 | 66842558 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,026,847 | 1,405.400367 | 66842558 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 568 | 967,737 | 0.000022 | 66842558 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 897,360 | 0.005723 | 66842558 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 851,096 | 428.172932 | 66842558 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 786,391 | 13,730.853918 | 66842558 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 752,638 | 4,344.263781 | 66842558 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 747,910 | 29,979,992.179420 | 66842558 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 684,329 | 0.012812 | 66842558 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | DRB/WETH | 10000 | 680,928 | 0.000000 | 66842558 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 677,918 | 0.000022 | 66842558 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 671,939 | 492,521.009549 | 66842558 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 633,151 | 22,291,149.695059 | 66842558 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 631,799 | 107.348699 | 66842558 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 607,919 | 0.001754 | 66842558 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 589,301 | 0.032495 | 66842558 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 579,438 | 0.088985 | 66842558 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/USDC | 3000 | 526,318 | 1,406.282031 | 66842558 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 506,068 | 39.131321 | 66842558 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 474,733 | 0.804946 | 66842558 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 463,090 | 4,415,598.702845 | 66842558 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 456,517 | 0.262659 | 66842558 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome_slipstream | WETH/BRETT | 4058 | 425,805 | 489,579.575895 | 66842558 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/AERO | 10000 | 420,869 | 4,371.528597 | 66842558 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 420,364 | 1,403.203413 | 66842558 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | FLOCK/USDC | 3000 | 409,568 | 0.021974 | 66842558 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 403,564 | 1,127.583613 | 66842558 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | WETH/UNI | 10000 | 356,811 | 362.016540 | 66842558 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 345,616 | 1.729805 | 66842558 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 338,033 | 1.355803 | 66842558 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 321,795 | 0.000007 | 66842558 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 308,309 | 1.002225 | 66842558 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 302,735 | 0.038109 | 66842558 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 285,576 | 5,922.422681 | 66842558 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 279,971 | 2,806,442.847281 | 66842558 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2730 | 276,803 | 59.389739 | 66842558 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | USDC/REPPO | 3000 | 273,001 | 152.627269 | 66842558 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome | USDC/TALNT | 3000 | 257,304 | 31.140184 | 66842558 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,792 | 0.700301 | 66842558 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 249,802 | 0.002755 | 66842558 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 8770 ; routes examinées : 98960680 ; candidats optimisés : 62439 ; net attendu > 0 : 12 ; dernier cycle 1249.6 ms
- Rejets (moteur) : {'spread_below_threshold': 95500520, 'liquidity_below_min': 2077204, 'borrow_bound_too_small': 78595, 'negative_expected_net': 62427, 'cycle_budget_exhausted': 2915}
- Enregistrements de la session : 21105 ; net attendu > 0 : 12 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 21105} ; motifs de rejet : {'below_safety_margin': 12, 'negative_expected_net': 21093, 'p_lower_below_threshold': 12}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66840906 | WETH→[uniswap_v3]→TIG→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.008013 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0020 €) | — | 1.93 | 0.290 (n=1746) | REJECTED | below_safety_margin(1546361769350<1602610852359), p_lower_below_threshold(0.29<0.75) |
| 66840905 | WETH→[uniswap_v3]→TIG→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.008013 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0020 €) | — | 1.93 | 0.290 (n=1746) | REJECTED | below_safety_margin(1544708446405<1602610852359), p_lower_below_threshold(0.29<0.75) |
| 66840906 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→TIG→[aerodrome_slipstream]→USDC | 11.178801 USDC | 0.006430 USDC | 0.000000 USDC | 0.004274 USDC | 0.002156 USDC (0.0020 €) | — | 1.93 | 0.290 (n=1746) | REJECTED | below_safety_margin(2156<2235), p_lower_below_threshold(0.29<0.75) |
| 66840905 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→TIG→[aerodrome_slipstream]→USDC | 11.178801 USDC | 0.006430 USDC | 0.000000 USDC | 0.004277 USDC | 0.002153 USDC (0.0020 €) | — | 1.93 | 0.290 (n=1746) | REJECTED | below_safety_margin(2153<2235), p_lower_below_threshold(0.29<0.75) |
| 66840907 | WETH→[uniswap_v3]→TIG→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.008013 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0019 €) | — | 1.87 | 0.290 (n=1746) | REJECTED | below_safety_margin(1499629674673<1602610852359), p_lower_below_threshold(0.29<0.75) |
| 66840908 | WETH→[uniswap_v3]→TIG→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.008013 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0019 €) | — | 1.87 | 0.290 (n=1746) | REJECTED | below_safety_margin(1499629674673<1602610852359), p_lower_below_threshold(0.29<0.75) |
| 66840907 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→TIG→[aerodrome_slipstream]→USDC | 11.162721 USDC | 0.006373 USDC | 0.000000 USDC | 0.004283 USDC | 0.002090 USDC (0.0019 €) | — | 1.87 | 0.290 (n=1746) | REJECTED | below_safety_margin(2090<2232), p_lower_below_threshold(0.29<0.75) |
| 66840908 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→TIG→[aerodrome_slipstream]→USDC | 11.162721 USDC | 0.006373 USDC | 0.000000 USDC | 0.004283 USDC | 0.002090 USDC (0.0019 €) | — | 1.87 | 0.290 (n=1746) | REJECTED | below_safety_margin(2090<2232), p_lower_below_threshold(0.29<0.75) |
| 66840906 | WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.006887 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0000 €) | — | 0.02 | 0.290 (n=1746) | REJECTED | below_safety_margin(12873201625<1377432034955), p_lower_below_threshold(0.29<0.75) |
| 66840905 | WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.006887 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0000 €) | — | 0.02 | 0.290 (n=1746) | REJECTED | below_safety_margin(11219878680<1377432034955), p_lower_below_threshold(0.29<0.75) |
| 66840906 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC | 9.646439 USDC | 0.004281 USDC | 0.000000 USDC | 0.004274 USDC | 0.000007 USDC (0.0000 €) | — | 0.01 | 0.290 (n=1746) | REJECTED | below_safety_margin(7<1929), p_lower_below_threshold(0.29<0.75) |
| 66840905 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→TIG→[aerodrome_slipstream]→USDC | 9.646439 USDC | 0.004281 USDC | 0.000000 USDC | 0.004277 USDC | 0.000004 USDC (0.0000 €) | — | 0.00 | 0.290 (n=1746) | REJECTED | below_safety_margin(4<1929), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9070 ; taux observé 0.246 ; borne inférieure crédible (0.9) 0.241 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.1% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
