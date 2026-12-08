# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-08T10:34:40+00:00 ; durée 140.23 min ; blocs 67636437 → 67678499 (4663 vus)

## Connexion
- Requêtes RPC : 93841 ; erreurs : 27 ; latence p50/p95 : 178.7/874.0 ms
- Rafraîchissements d'état : 4663 ; âge des données au dernier bloc : 5.53 s ; changements de frais LP observés (pools à frais dynamiques) : 4787
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 5691 ; cycles déclenchés par événement : 1492 ; avance médiane sur le rafraîchissement multicall : 130 ms
- Gaz : base fee 0.005002 gwei ; prix ETH (pool le plus profond) : 1,441.95 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 228 jetons, 11724 routes
- Par DEX : uniswap_v3 112, aerodrome 153, aerodrome_slipstream 81, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 132 (rejetés 2) → 537 jetons ; pools candidats 3517 (énumérés 233, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1439.170083, 'cbBTC': 47566.694799, 'AERO': 0.314484}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,506,118 | 1,441.945824 | 67678517 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,286,016 | 0.030395 | 67678517 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,707,988 | 0.030321 | 67678517 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,169,701 | 62.846265 | 67678517 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,354,841 | 0.000021 | 67678517 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,108,389 | 1,443.965167 | 67678517 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,948,284 | 0.030390 | 67678517 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,495,180 | 0.999931 | 67678517 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,477,865 | 1,443.714844 | 67678517 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,335,023 | 3.197335 | 67678517 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,169,207 | 41,338.731862 | 67678517 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 146 | 1,827,077 | 1,443.758450 | 67678517 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,529,550 | 0.000021 | 67678517 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,315 | 0.854543 | 67678517 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,348,056 | 1,158,647.254118 | 67678517 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,335,236 | 0.030337 | 67678517 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,134,964 | 13.629589 | 67678517 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,090,000 | 0.000000 | 67678517 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,084,638 | 62.409772 | 67678517 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,050,024 | 0.043510 | 67678517 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,036,210 | 1,442.464596 | 67678517 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,033,745 | 90.931111 | 67678517 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 400 | 1,029,532 | 0.000021 | 67678517 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 913,580 | 0.005633 | 67678517 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 874,780 | 425.568989 | 67678517 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 822,550 | 14,021.689726 | 67678517 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 765,037 | 4,616.248187 | 67678517 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 751,215 | 31,944,761.395486 | 67678517 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 721,100 | 0.014245 | 67678517 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 704,906 | 0.000021 | 67678517 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 688,832 | 493,820.935567 | 67678517 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 681,875 | 0.000000 | 67678517 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 650,644 | 22,218,054.178038 | 67678517 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 642,656 | 84.394583 | 67678517 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 634,317 | 0.105086 | 67678517 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 622,066 | 0.001655 | 67678517 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 619,810 | 0.035131 | 67678517 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4505 | 549,666 | 35.790427 | 67678517 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 520,475 | 1,072.416467 | 67678517 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 487,201 | 0.801168 | 67678517 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 477,523 | 0.280664 | 67678517 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 466,895 | 4,588,136.657642 | 67678517 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 459,224 | 1,448.062744 | 67678517 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 441,045 | 0.024383 | 67678517 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4046 | 436,443 | 492,090.019914 | 67678517 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 427,474 | 1,444.198053 | 67678517 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 411,950 | 4,597.185832 | 67678517 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 360,892 | 367.358310 | 67678517 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 351,417 | 1.888043 | 67678517 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,686 | 1.349301 | 67678517 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 324,398 | 0.000007 | 67678517 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 320,435 | 1.002050 | 67678517 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 319,663 | 0.042490 | 67678517 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 300,700 | 5,624.659553 | 67678517 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 288,793 | 2,766,863.688202 | 67678517 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2841 | 278,437 | 62.869292 | 67678517 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,605 | 31.310120 | 67678517 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,583 | 0.002839 | 67678517 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67678517 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/ADS | 3000 | 234,343 | 5,212.211061 | 67678517 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |

## Recherche d'opportunités
- Cycles : 6154 ; routes examinées : 72149496 ; candidats optimisés : 50515 ; net attendu > 0 : 12 ; dernier cycle 111.7 ms
- Rejets (moteur) : {'spread_below_threshold': 70429696, 'liquidity_below_min': 978510, 'negative_expected_net': 50503, 'cycle_budget_exhausted': 6730, 'borrow_bound_too_small': 6309, 'unquotable': 2992}
- Enregistrements de la session : 12382 ; net attendu > 0 : 12 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 12382} ; motifs de rejet : {'below_safety_margin': 12, 'negative_expected_net': 12370, 'p_lower_below_threshold': 10, 'reliability_not_demonstrated': 2}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67669860 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.152182 WETH | 0.000007 WETH | 0.000000 WETH | 0.000002 WETH | 0.000005 WETH (0.0066 €) | — | 0.33 | 0.121 (n=402) | REJECTED | below_safety_margin(5002210556033<30436331492190), p_lower_below_threshold(0.12<0.75) |
| 67669860 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 216.325572 USDC | 0.010436 USDC | 0.000000 USDC | 0.003252 USDC | 0.007184 USDC (0.0066 €) | — | 0.33 | 0.121 (n=402) | REJECTED | below_safety_margin(7184<43265), p_lower_below_threshold(0.12<0.75) |
| 67669860 | WETH→[uniswap_v2]→USDC→[pancakeswap_v3]→WETH | 0.037149 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000002 WETH (0.0031 €) | — | 0.64 | 0.156 (n=2) | REJECTED | below_safety_margin(2365864159880<7429729419190), reliability_not_demonstrated |
| 67669860 | USDC→[pancakeswap_v3]→WETH→[uniswap_v2]→USDC | 53.492585 USDC | 0.006198 USDC | 0.000000 USDC | 0.002804 USDC | 0.003394 USDC (0.0031 €) | — | 0.63 | 0.156 (n=2) | REJECTED | below_safety_margin(3394<10698), reliability_not_demonstrated |
| 67669860 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.062058 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0017 €) | — | 0.21 | 0.121 (n=402) | REJECTED | below_safety_margin(1314917252309<12411644591375), p_lower_below_threshold(0.12<0.75) |
| 67669860 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 88.461839 USDC | 0.005133 USDC | 0.000000 USDC | 0.003252 USDC | 0.001881 USDC (0.0017 €) | — | 0.21 | 0.121 (n=402) | REJECTED | below_safety_margin(1881<17692), p_lower_below_threshold(0.12<0.75) |
| 67644903 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.042877 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0014 €) | — | 0.24 | 0.150 (n=62) | REJECTED | below_safety_margin(1047915939403<8575492353336), p_lower_below_threshold(0.15<0.75) |
| 67644903 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.001273 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0013 €) | — | 0.24 | 0.150 (n=62) | REJECTED | below_safety_margin(3<25), p_lower_below_threshold(0.15<0.75) |
| 67669860 | WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.013285 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0012 €) | — | 0.69 | 0.366 (n=172) | REJECTED | below_safety_margin(911198213150<2657053470598), p_lower_below_threshold(0.37<0.75) |
| 67644903 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 68.878867 USDC | 0.005645 USDC | 0.000000 USDC | 0.004338 USDC | 0.001307 USDC (0.0012 €) | — | 0.19 | 0.150 (n=62) | REJECTED | below_safety_margin(1307<13775), p_lower_below_threshold(0.15<0.75) |
| 67669860 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→LCAP→[aerodrome]→USDC | 18.744374 USDC | 0.005449 USDC | 0.000000 USDC | 0.004152 USDC | 0.001297 USDC (0.0012 €) | — | 0.69 | 0.366 (n=172) | REJECTED | below_safety_margin(1297<3748), p_lower_below_threshold(0.37<0.75) |
| 67669860 | WETH→[aerodrome]→LCAP→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.007436 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0000 €) | — | 0.01 | 0.253 (n=104) | REJECTED | below_safety_margin(3758735985<1487246592262), p_lower_below_threshold(0.25<0.75) |

## Fiabilité et décision
- Observations ghost : 9175 ; taux observé 0.249 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
