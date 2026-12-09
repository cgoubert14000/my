# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-09T15:15:11+00:00 ; durée 125.31 min ; blocs 68157050 → 68194639 (6972 vus)

## Connexion
- Requêtes RPC : 66287 ; erreurs : 0 ; latence p50/p95 : 384.5/1,636.8 ms
- Rafraîchissements d'état : 6972 ; âge des données au dernier bloc : 8.19 s ; changements de frais LP observés (pools à frais dynamiques) : 6617
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 16940 ; cycles déclenchés par événement : 4189 ; avance médiane sur le rafraîchissement multicall : 298 ms
- Gaz : base fee 0.007897 gwei ; prix ETH (pool le plus profond) : 1,527.24 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 231 jetons, 10720 routes
- Par DEX : uniswap_v3 111, aerodrome 155, aerodrome_slipstream 80, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3523 (énumérés 234, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1475.577547, 'cbBTC': 49792.997894, 'AERO': 0.325767}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 75,910,787 | 1,527.239168 | 68194665 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,699,950 | 0.030196 | 68194665 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,460,503 | 64.297109 | 68194665 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,388,416 | 0.030163 | 68194665 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,594,681 | 0.000020 | 68194665 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,265,933 | 1,526.528813 | 68194665 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,093,518 | 0.030197 | 68194665 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 210 | 2,660,232 | 0.999808 | 68194665 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,640,718 | 1,526.272885 | 68194665 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,446,682 | 2.855210 | 68194665 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,321,391 | 40,492.914363 | 68194665 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 200 | 1,921,590 | 1,526.145960 | 68194665 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,617,448 | 0.000020 | 68194665 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,423,391 | 1,165,829.730773 | 68194665 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,415,104 | 0.030173 | 68194665 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,199 | 0.855302 | 68194665 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,146,625 | 63.860960 | 68194665 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,128,617 | 0.000000 | 68194665 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,128,428 | 13.818309 | 68194665 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 508 | 1,089,956 | 0.000020 | 68194665 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/VVV | 3000 | 1,072,537 | 0.042149 | 68194665 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,066,697 | 1,527.344484 | 68194665 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,033,421 | 90.988199 | 68194665 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 927,135 | 0.005386 | 68194665 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 915,869 | 451.046766 | 68194665 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 854,462 | 14,926.390694 | 68194665 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 845,386 | 4,352.590820 | 68194665 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 790,142 | 32,453,966.337841 | 68194665 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 741,129 | 0.000000 | 68194665 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 738,887 | 0.000020 | 68194665 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 705,135 | 543,085.176935 | 68194665 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 696,744 | 21,812,746.891490 | 68194665 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 690,122 | 0.013300 | 68194665 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 658,283 | 0.001630 | 68194665 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 655,921 | 81.015715 | 68194665 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 640,636 | 0.037080 | 68194665 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 635,676 | 0.105329 | 68194665 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 593,772 | 32.680493 | 68194665 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 518,072 | 1,182.283952 | 68194665 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 516,018 | 0.801173 | 68194665 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 513,618 | 4,255,529.820674 | 68194665 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 505,775 | 0.000003 | 68194665 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/USDC | 3000 | 469,666 | 1,528.112273 | 68194665 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | TIG/USDC | 10000 | 464,437 | 0.265642 | 68194665 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 459,245 | 0.025922 | 68194665 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 452,818 | 1,525.653926 | 68194665 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 448,645 | 4,321.886177 | 68194665 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 440,025 | 545,667.533444 | 68194665 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome_slipstream | USDC/USDT | 11 | 433,280 | 1.001453 | 68194665 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| uniswap_v3 | WETH/UNI | 10000 | 372,307 | 380.287197 | 68194665 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 369,431 | 1.914231 | 68194665 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 357,926 | 0.000007 | 68194665 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 315,417 | 1.001487 | 68194665 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 314,301 | 5,779.121977 | 68194665 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | AWE/USDC | 3000 | 313,351 | 0.040829 | 68194665 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,208 | 1.420855 | 68194665 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 294,733 | 2,974,340.715622 | 68194665 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2709 | 290,415 | 64.327625 | 68194665 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,079 | 31.438788 | 68194665 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,817 | 0.002821 | 68194665 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 11160 ; routes examinées : 119635200 ; candidats optimisés : 62802 ; net attendu > 0 : 13 ; dernier cycle 918.9 ms
- Rejets (moteur) : {'spread_below_threshold': 115661652, 'liquidity_below_min': 2274065, 'negative_expected_net': 62789, 'unquotable': 18415, 'borrow_bound_too_small': 11787, 'cycle_budget_exhausted': 1727}
- Enregistrements de la session : 18778 ; net attendu > 0 : 12 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 18778} ; motifs de rejet : {'below_safety_margin': 12, 'negative_expected_net': 18766, 'p_lower_below_threshold': 12}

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
