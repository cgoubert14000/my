# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-24T02:08:32+00:00 ; durée 256.25 min ; blocs 74361786 → 74438657 (25024 vus)

## Connexion
- Requêtes RPC : 208339 ; erreurs : 15 ; latence p50/p95 : 121.8/1,126.6 ms
- Rafraîchissements d'état : 25024 ; âge des données au dernier bloc : 6.21 s ; changements de frais LP observés (pools à frais dynamiques) : 6242
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 27346 ; cycles déclenchés par événement : 9871 ; avance médiane sur le rafraîchissement multicall : 115 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,530.39 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 377 pools, 220 jetons, 11364 routes
- Par DEX : uniswap_v3 117, aerodrome 146, aerodrome_slipstream 78, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 123 (rejetés 2) → 528 jetons ; pools candidats 3462 (énumérés 223, par paires 0), mesurés 379, sous le plancher de 10000.0 $ : 2 → gardés 377 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1515.334123, 'cbBTC': 46936.027261, 'AERO': 0.37649}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,973,534 | 1,530.389407 | 74438670 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 23,322,250 | 0.032503 | 74438670 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,495,847 | 47.083115 | 74438670 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,399,143 | 0.032443 | 74438670 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,877,131 | 0.000021 | 74438670 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,822,664 | 1,532.526346 | 74438670 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,720,210 | 1,532.841726 | 74438670 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,578,661 | 0.032508 | 74438670 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,459,168 | 1.000021 | 74438670 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,382,707 | 2.639033 | 74438670 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,197,150 | 45,382.988293 | 74438670 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 138 | 1,822,938 | 1,532.806467 | 74438670 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,717,466 | 0.000021 | 74438670 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | USDC/VVV | 3000 | 1,343,669 | 0.030780 | 74438670 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | WETH/VVV | 10000 | 1,339,342 | 47.160217 | 74438670 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,291,891 | 0.032457 | 74438670 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,286,020 | 1,434,088.367668 | 74438670 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,094,084 | 0.866394 | 74438670 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v2 | WETH/USDC | 3000 | 1,069,107 | 1,530.283087 | 74438670 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,061,011 | 86.317718 | 74438670 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,047,575 | 16.768062 | 74438670 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,025,101 | 0.000000 | 74438670 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 973,708 | 0.005610 | 74438670 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 962,195 | 0.000021 | 74438670 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 905,126 | 473.879643 | 74438670 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | DRB/WETH | 10000 | 847,726 | 0.000000 | 74438670 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 822,892 | 29,372,886.694369 | 74438670 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | WETH/AERO | 3000 | 822,706 | 4,036.493117 | 74438670 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 807,017 | 14,560.561976 | 74438670 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 791,576 | 23.204398 | 74438670 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 698,119 | 0.000021 | 74438670 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 688,928 | 585,597.137213 | 74438670 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 658,061 | 23,166,230.184555 | 74438670 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 656,263 | 0.012045 | 74438670 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 650,402 | 973.571796 | 74438670 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 633,155 | 0.036298 | 74438670 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 616,852 | 0.001652 | 74438670 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 594,408 | 98.651402 | 74438670 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 581,354 | 0.413510 | 74438670 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | ELSA/USDC | 100 | 577,043 | 0.087533 | 74438670 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 529,194 | 0.000003 | 74438670 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 518,115 | 0.797874 | 74438670 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | USDC/USDT | 100 | 515,348 | 1.001182 | 74438670 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 514,019 | 4,283,160.741229 | 74438670 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 465,253 | 0.026265 | 74438670 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 451,307 | 4,005.667592 | 74438670 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 425,462 | 589,124.203795 | 74438670 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 418,511 | 1,532.450974 | 74438670 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 400,887 | 347.562107 | 74438670 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 8 | 386,495 | 1.001187 | 74438670 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 368,378 | 1,536.815264 | 74438670 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/cbZEC | 10000 | 358,501 | 2.153172 | 74438670 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 351,331 | 0.000008 | 74438670 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 317,553 | 0.041931 | 74438670 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | EURC/USDC | 500 | 295,146 | 1.068386 | 74438670 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | USDC/MAI (stable) | 3000 | 291,937 | 1.371302 | 74438670 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/MORPHO | 10000 | 290,705 | 0.640641 | 74438670 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| uniswap_v3 | WETH/DEGEN | 3000 | 288,294 | 3,163,606.515769 | 74438670 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | WETH/SPX | 10000 | 282,663 | 6,058.171743 | 74438670 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/REPPO | 3000 | 280,818 | 57.891660 | 74438670 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |

## Recherche d'opportunités
- Cycles : 34894 ; routes examinées : 396535416 ; candidats optimisés : 95306 ; net attendu > 0 : 4 ; dernier cycle 1230.6 ms
- Rejets (moteur) : {'spread_below_threshold': 386306176, 'liquidity_below_min': 6272712, 'negative_expected_net': 95302, 'borrow_bound_too_small': 36229, 'cycle_budget_exhausted': 16865}
- Enregistrements de la session : 9520 ; net attendu > 0 : 4 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 9520} ; motifs de rejet : {'below_safety_margin': 4, 'negative_expected_net': 9516, 'p_lower_below_threshold': 4}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 74373812 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.043260 WETH | 0.000003 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0015 €) | — | 0.25 | 0.103 (n=139) | REJECTED | below_safety_margin(1063494376018<8651919944243), p_lower_below_threshold(0.10<0.75) |
| 74373813 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.043260 WETH | 0.000003 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0015 €) | — | 0.25 | 0.103 (n=139) | REJECTED | below_safety_margin(1063494376018<8651919944243), p_lower_below_threshold(0.10<0.75) |
| 74373812 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 65.408747 USDC | 0.005055 USDC | 0.000000 USDC | 0.003441 USDC | 0.001614 USDC (0.0015 €) | — | 0.25 | 0.103 (n=139) | REJECTED | below_safety_margin(1614<13081), p_lower_below_threshold(0.10<0.75) |
| 74373813 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 65.408747 USDC | 0.005055 USDC | 0.000000 USDC | 0.003441 USDC | 0.001614 USDC (0.0015 €) | — | 0.25 | 0.103 (n=139) | REJECTED | below_safety_margin(1614<13081), p_lower_below_threshold(0.10<0.75) |

## Fiabilité et décision
- Observations ghost : 9424 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
