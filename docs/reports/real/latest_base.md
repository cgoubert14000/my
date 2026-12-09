# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-09T17:29:43+00:00 ; durée 259.84 min ; blocs 68157050 → 68234989 (14052 vus)

## Connexion
- Requêtes RPC : 135893 ; erreurs : 0 ; latence p50/p95 : 447.3/1,701.4 ms
- Rafraîchissements d'état : 14052 ; âge des données au dernier bloc : 9.93 s ; changements de frais LP observés (pools à frais dynamiques) : 13001
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 26976 ; cycles déclenchés par événement : 6839 ; avance médiane sur le rafraîchissement multicall : 313 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,504.08 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 231 jetons, 10720 routes
- Par DEX : uniswap_v3 111, aerodrome 155, aerodrome_slipstream 80, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3523 (énumérés 234, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1475.577547, 'cbBTC': 49792.997894, 'AERO': 0.325767}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 75,238,407 | 1,504.026016 | 68235020 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,572,968 | 0.029595 | 68235020 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,482,729 | 61.935213 | 68235020 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,352,404 | 0.029673 | 68235020 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,570,937 | 0.000020 | 68235020 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,318,999 | 1,500.030112 | 68235020 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,071,678 | 0.029588 | 68235020 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 218 | 2,673,324 | 0.999650 | 68235020 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,649,066 | 1,500.274288 | 68235020 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,431,474 | 2.889066 | 68235020 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,303,505 | 39,886.633014 | 68235020 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 278 | 1,900,517 | 1,500.065259 | 68235020 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,613,428 | 0.000020 | 68235020 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/cbBTC | 2540 | 1,404,735 | 0.029660 | 68235020 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,402,432 | 1,164,796.846976 | 68235020 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,651 | 0.855387 | 68235020 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,151,091 | 61.510895 | 68235020 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,122,199 | 14.019239 | 68235020 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,110,219 | 0.000000 | 68235020 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 556 | 1,094,427 | 0.000020 | 68235020 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/VVV | 3000 | 1,088,446 | 0.041271 | 68235020 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,058,607 | 1,504.076780 | 68235020 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,042,474 | 89.414783 | 68235020 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 911,275 | 0.005373 | 68235020 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 899,743 | 456.148400 | 68235020 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 846,853 | 15,392.612659 | 68235020 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 834,358 | 4,358.703561 | 68235020 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 778,273 | 32,440,974.538650 | 68235020 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 742,088 | 0.000020 | 68235020 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | DRB/WETH | 10000 | 727,658 | 0.000000 | 68235020 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 692,864 | 546,654.666130 | 68235020 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 684,222 | 21,921,097.923953 | 68235020 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 681,244 | 0.012967 | 68235020 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 655,708 | 0.001601 | 68235020 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 653,386 | 81.645377 | 68235020 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 643,892 | 0.108075 | 68235020 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 638,937 | 0.036916 | 68235020 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4535 | 589,175 | 33.010548 | 68235020 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | CRV/cbBTC | 3000 | 508,233 | 0.000003 | 68235020 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 508,195 | 0.801173 | 68235020 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | WETH/MORPHO | 3000 | 503,189 | 1,208.759710 | 68235020 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 497,587 | 4,400,867.158385 | 68235020 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 467,788 | 0.269456 | 68235020 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 465,683 | 1,505.025835 | 68235020 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 454,101 | 0.025498 | 68235020 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 446,887 | 1,500.273440 | 68235020 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 439,598 | 4,340.379944 | 68235020 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | USDC/USDT | 11 | 435,120 | 1.001317 | 68235020 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | WETH/BRETT | 4046 | 431,884 | 549,991.969035 | 68235020 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 364,567 | 382.224977 | 68235020 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 357,560 | 1.966755 | 68235020 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 356,050 | 0.000007 | 68235020 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 313,116 | 0.040767 | 68235020 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 307,339 | 5,858.331503 | 68235020 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/MAI (stable) | 3000 | 304,106 | 1.381712 | 68235020 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 295,401 | 1.001233 | 68235020 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/DEGEN | 3000 | 294,132 | 2,900,843.604308 | 68235020 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2964 | 290,252 | 61.934467 | 68235020 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 286,992 | 0.029599 | 68235020 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/TALNT | 3000 | 256,079 | 31.438743 | 68235020 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 20890 ; routes examinées : 223940800 ; candidats optimisés : 110962 ; net attendu > 0 : 17 ; dernier cycle 2098.8 ms
- Rejets (moteur) : {'spread_below_threshold': 216804908, 'liquidity_below_min': 4123191, 'negative_expected_net': 110945, 'borrow_bound_too_small': 22234, 'unquotable': 18935, 'cycle_budget_exhausted': 2354}
- Enregistrements de la session : 22757 ; net attendu > 0 : 16 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 22757} ; motifs de rejet : {'below_safety_margin': 16, 'negative_expected_net': 22741, 'p_lower_below_threshold': 16}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 68166105 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 62.286138 USDC | 0.006620 USDC | 0.000000 USDC | 0.003382 USDC | 0.003238 USDC (0.0030 €) | — | 0.52 | 0.126 (n=406) | REJECTED | below_safety_margin(3238<12457), p_lower_below_threshold(0.13<0.75) |
| 68166105 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 62.286138 USDC | 0.006620 USDC | 0.000000 USDC | 0.003382 USDC | 0.003238 USDC (0.0030 €) | — | 0.52 | 0.126 (n=406) | REJECTED | below_safety_margin(3238<12457), p_lower_below_threshold(0.13<0.75) |
| 68166105 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.042144 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000002 WETH (0.0030 €) | — | 0.52 | 0.126 (n=406) | REJECTED | below_safety_margin(2190190582547<8428768954908), p_lower_below_threshold(0.13<0.75) |
| 68166105 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.042144 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000002 WETH (0.0030 €) | — | 0.52 | 0.126 (n=406) | REJECTED | below_safety_margin(2190190582547<8428768954908), p_lower_below_threshold(0.13<0.75) |
| 68216410 | USDC→[pancakeswap_v3]→ELSA→[uniswap_v3]→USDC | 23.017679 USDC | 0.007351 USDC | 0.000000 USDC | 0.005472 USDC | 0.001879 USDC (0.0017 €) | — | 0.82 | 0.126 (n=406) | REJECTED | below_safety_margin(1879<4603), p_lower_below_threshold(0.13<0.75) |
| 68216410 | USDC→[pancakeswap_v3]→ELSA→[uniswap_v3]→USDC | 23.017679 USDC | 0.007351 USDC | 0.000000 USDC | 0.005472 USDC | 0.001879 USDC (0.0017 €) | — | 0.82 | 0.126 (n=406) | REJECTED | below_safety_margin(1879<4603), p_lower_below_threshold(0.13<0.75) |
| 68216322 | USDC→[pancakeswap_v3]→ELSA→[uniswap_v3]→USDC | 23.027896 USDC | 0.007267 USDC | 0.000000 USDC | 0.005408 USDC | 0.001859 USDC (0.0017 €) | — | 0.81 | 0.126 (n=406) | REJECTED | below_safety_margin(1859<4605), p_lower_below_threshold(0.13<0.75) |
| 68216322 | USDC→[pancakeswap_v3]→ELSA→[uniswap_v3]→USDC | 23.027896 USDC | 0.007267 USDC | 0.000000 USDC | 0.005408 USDC | 0.001859 USDC (0.0017 €) | — | 0.81 | 0.126 (n=406) | REJECTED | below_safety_margin(1859<4605), p_lower_below_threshold(0.13<0.75) |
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
