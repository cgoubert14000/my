# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-09T15:02:53+00:00 ; durée 113.01 min ; blocs 68157050 → 68190940 (6389 vus)

## Connexion
- Requêtes RPC : 59673 ; erreurs : 0 ; latence p50/p95 : 496.5/1,732.4 ms
- Rafraîchissements d'état : 6389 ; âge des données au dernier bloc : 10.38 s ; changements de frais LP observés (pools à frais dynamiques) : 5944
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 14407 ; cycles déclenchés par événement : 3807 ; avance médiane sur le rafraîchissement multicall : 296 ms
- Gaz : base fee 0.011909 gwei ; prix ETH (pool le plus profond) : 1,526.51 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 231 jetons, 10720 routes
- Par DEX : uniswap_v3 111, aerodrome 155, aerodrome_slipstream 80, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3523 (énumérés 234, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1475.577547, 'cbBTC': 49792.997894, 'AERO': 0.325767}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 75,915,697 | 1,526.511768 | 68190975 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,670,962 | 0.030200 | 68190975 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,458,283 | 64.280056 | 68190975 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,383,355 | 0.030163 | 68190975 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,596,826 | 0.000020 | 68190975 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,271,315 | 1,524.541432 | 68190975 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,091,788 | 0.030200 | 68190975 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,659,301 | 0.999102 | 68190975 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,584,404 | 1,523.891602 | 68190975 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,446,014 | 2.856770 | 68190975 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,308,032 | 40,924.003009 | 68190975 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 193 | 1,914,573 | 1,524.165886 | 68190975 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,629,858 | 0.000020 | 68190975 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,423,691 | 1,164,227.345658 | 68190975 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2630 | 1,414,360 | 0.030173 | 68190975 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,165 | 0.855302 | 68190975 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,145,401 | 63.830301 | 68190975 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,131,773 | 13.726218 | 68190975 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,127,385 | 0.000000 | 68190975 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,089,411 | 0.000020 | 68190975 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/VVV | 3000 | 1,072,423 | 0.042147 | 68190975 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,066,439 | 1,526.665534 | 68190975 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,033,412 | 90.989672 | 68190975 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 929,958 | 0.005409 | 68190975 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 916,070 | 449.621656 | 68190975 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 855,160 | 14,902.376501 | 68190975 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 844,939 | 4,351.348781 | 68190975 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 789,554 | 32,478,603.691594 | 68190975 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 738,493 | 0.000020 | 68190975 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | DRB/WETH | 10000 | 726,827 | 0.000000 | 68190975 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 706,384 | 539,610.046872 | 68190975 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 697,798 | 21,737,554.645705 | 68190975 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 689,307 | 0.013289 | 68190975 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome | USDC/NOCK | 3000 | 661,405 | 79.677649 | 68190975 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 658,688 | 0.001635 | 68190975 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 638,611 | 0.036884 | 68190975 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 631,886 | 0.104176 | 68190975 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4580 | 593,772 | 32.680493 | 68190975 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 518,797 | 1,178.475136 | 68190975 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 515,772 | 0.801173 | 68190975 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 506,640 | 4,369,165.939827 | 68190975 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 505,472 | 0.000003 | 68190975 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/USDC | 3000 | 469,638 | 1,527.190257 | 68190975 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | TIG/USDC | 10000 | 463,329 | 0.264391 | 68190975 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 460,242 | 0.026004 | 68190975 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 452,657 | 1,524.334357 | 68190975 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 448,416 | 4,320.523260 | 68190975 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4124 | 441,298 | 542,768.326583 | 68190975 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 8 | 433,287 | 1.001467 | 68190975 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| uniswap_v3 | WETH/UNI | 10000 | 372,500 | 379.853165 | 68190975 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 369,267 | 1.914231 | 68190975 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 357,722 | 0.000007 | 68190975 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 315,419 | 1.001466 | 68190975 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 315,018 | 5,743.761976 | 68190975 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | AWE/USDC | 3000 | 313,146 | 0.040775 | 68190975 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,208 | 1.420855 | 68190975 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 294,692 | 2,972,440.211256 | 68190975 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2712 | 290,310 | 64.294204 | 68190975 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,079 | 31.438788 | 68190975 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,817 | 0.002821 | 68190975 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 10195 ; routes examinées : 109290400 ; candidats optimisés : 58843 ; net attendu > 0 : 12 ; dernier cycle 2391.6 ms
- Rejets (moteur) : {'spread_below_threshold': 105671550, 'liquidity_below_min': 2091418, 'negative_expected_net': 58831, 'unquotable': 18349, 'borrow_bound_too_small': 10819, 'cycle_budget_exhausted': 1573}
- Enregistrements de la session : 18222 ; net attendu > 0 : 12 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 18222} ; motifs de rejet : {'below_safety_margin': 12, 'negative_expected_net': 18210, 'p_lower_below_threshold': 12}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 68166105 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 62.286138 USDC | 0.006620 USDC | 0.000000 USDC | 0.003382 USDC | 0.003238 USDC (0.0030 €) | — | 0.52 | 0.126 (n=406) | REJECTED | below_safety_margin(3238<12457), p_lower_below_threshold(0.13<0.75) |
| 68166105 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 62.286138 USDC | 0.006620 USDC | 0.000000 USDC | 0.003382 USDC | 0.003238 USDC (0.0030 €) | — | 0.52 | 0.126 (n=406) | REJECTED | below_safety_margin(3238<12457), p_lower_below_threshold(0.13<0.75) |
| 68166105 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.042144 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000002 WETH (0.0030 €) | — | 0.52 | 0.126 (n=406) | REJECTED | below_safety_margin(2190190582547<8428768954908), p_lower_below_threshold(0.13<0.75) |
| 68166105 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.042144 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000002 WETH (0.0030 €) | — | 0.52 | 0.126 (n=406) | REJECTED | below_safety_margin(2190190582547<8428768954908), p_lower_below_threshold(0.13<0.75) |
| 68167389 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 52.844144 USDC | 0.004824 USDC | 0.000000 USDC | 0.003386 USDC | 0.001438 USDC (0.0013 €) | — | 0.27 | 0.126 (n=406) | REJECTED | below_safety_margin(1438<10568), p_lower_below_threshold(0.13<0.75) |
| 68167389 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 52.844144 USDC | 0.004824 USDC | 0.000000 USDC | 0.003386 USDC | 0.001438 USDC (0.0013 €) | — | 0.27 | 0.126 (n=406) | REJECTED | below_safety_margin(1438<10568), p_lower_below_threshold(0.13<0.75) |
| 68167389 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.035968 WETH | 0.000003 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0013 €) | — | 0.27 | 0.126 (n=406) | REJECTED | below_safety_margin(972263033682<7193624521871), p_lower_below_threshold(0.13<0.75) |
| 68167389 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.035968 WETH | 0.000003 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0013 €) | — | 0.27 | 0.126 (n=406) | REJECTED | below_safety_margin(972263033682<7193624521871), p_lower_below_threshold(0.13<0.75) |
| 68166105 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 47.447363 USDC | 0.004455 USDC | 0.000000 USDC | 0.003382 USDC | 0.001073 USDC (0.0010 €) | — | 0.23 | 0.108 (n=133) | REJECTED | below_safety_margin(1073<9489), p_lower_below_threshold(0.11<0.75) |
| 68166105 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 47.447363 USDC | 0.004455 USDC | 0.000000 USDC | 0.003382 USDC | 0.001073 USDC (0.0010 €) | — | 0.23 | 0.108 (n=133) | REJECTED | below_safety_margin(1073<9489), p_lower_below_threshold(0.11<0.75) |
| 68166105 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.032606 WETH | 0.000003 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0010 €) | — | 0.22 | 0.108 (n=133) | REJECTED | below_safety_margin(725229093151<6521261205025), p_lower_below_threshold(0.11<0.75) |
| 68166105 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.032606 WETH | 0.000003 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0010 €) | — | 0.22 | 0.108 (n=133) | REJECTED | below_safety_margin(725229093151<6521261205025), p_lower_below_threshold(0.11<0.75) |

## Fiabilité et décision
- Observations ghost : 9219 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
