# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-20T23:36:20+00:00 ; durée 30.58 min ; blocs 73087821 → 73096986 (2353 vus)

## Connexion
- Requêtes RPC : 20695 ; erreurs : 0 ; latence p50/p95 : 322.0/1,558.4 ms
- Rafraîchissements d'état : 2353 ; âge des données au dernier bloc : 8.04 s ; changements de frais LP observés (pools à frais dynamiques) : 1083
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 2992 ; cycles déclenchés par événement : 1188 ; avance médiane sur le rafraîchissement multicall : 242 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,534.31 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 224 jetons, 12064 routes
- Par DEX : uniswap_v3 116, aerodrome 150, aerodrome_slipstream 83, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3479 (énumérés 230, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1527.910853, 'cbBTC': 46122.955867, 'AERO': 0.406696}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 70,221,347 | 1,534.313996 | 73097009 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,266,379 | 0.033178 | 73097009 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,324,357 | 49.569062 | 73097009 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,512,038 | 0.033132 | 73097009 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,722,475 | 1,536.474057 | 73097009 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,457,850 | 0.000022 | 73097009 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,710,656 | 0.033193 | 73097009 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,659,995 | 1,536.982082 | 73097009 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,507,337 | 2.445060 | 73097009 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,429,843 | 1.000003 | 73097009 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,212,697 | 44,980.857987 | 73097009 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 138 | 1,812,426 | 1,537.030251 | 73097009 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,704,853 | 0.000022 | 73097009 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,363,223 | 1,282,808.931286 | 73097009 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,316,360 | 49.518700 | 73097009 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,284,887 | 0.033155 | 73097009 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,262,747 | 0.032214 | 73097009 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,090,435 | 0.869398 | 73097009 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v2 | WETH/USDC | 3000 | 1,069,932 | 1,533.716820 | 73097009 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,053,618 | 87.533276 | 73097009 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,018,033 | 18.128670 | 73097009 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,010,485 | 0.000000 | 73097009 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 957,622 | 0.005499 | 73097009 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 940,128 | 0.000022 | 73097009 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 909,673 | 477.469260 | 73097009 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 860,437 | 3,754.904623 | 73097009 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 822,098 | 0.000000 | 73097009 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 802,763 | 31,435,557.783915 | 73097009 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 796,231 | 14,398.957288 | 73097009 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 693,251 | 27.735843 | 73097009 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/BRETT | 10000 | 687,341 | 594,199.947025 | 73097009 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 674,905 | 0.000022 | 73097009 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 661,059 | 0.012199 | 73097009 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 640,741 | 24,390,716.499639 | 73097009 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 638,556 | 0.105819 | 73097009 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/MORPHO | 3000 | 634,354 | 898.901507 | 73097009 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 623,369 | 0.035428 | 73097009 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | USDC/NOCK | 3000 | 621,189 | 90.328598 | 73097009 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 611,955 | 0.001685 | 73097009 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 579,000 | 0.000003 | 73097009 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 558,742 | 0.379954 | 73097009 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 541,857 | 1.000866 | 73097009 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 519,276 | 0.798482 | 73097009 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 508,628 | 4,392,142.687434 | 73097009 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 470,690 | 3,730.872391 | 73097009 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 458,248 | 0.025726 | 73097009 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 425,980 | 1,536.407619 | 73097009 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 423,170 | 597,302.313984 | 73097009 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 381,328 | 347.223357 | 73097009 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | WETH/USDC | 3000 | 373,037 | 1,539.859235 | 73097009 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/USDT | 8 | 372,688 | 1.000790 | 73097009 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 355,830 | 0.000009 | 73097009 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 312,557 | 2.310930 | 73097009 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 312,522 | 0.040613 | 73097009 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/MORPHO | 10000 | 311,280 | 0.584376 | 73097009 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,493 | 1.357931 | 73097009 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 294,605 | 6,189.201603 | 73097009 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 289,629 | 3,133,958.793329 | 73097009 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/AERO | 10000 | 282,883 | 3,733.862510 | 73097009 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |
| uniswap_v3 | EURC/USDC | 500 | 267,652 | 1.067145 | 73097009 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |

## Recherche d'opportunités
- Cycles : 3540 ; routes examinées : 42706560 ; candidats optimisés : 20647 ; net attendu > 0 : 0 ; dernier cycle 808.2 ms
- Rejets (moteur) : {'spread_below_threshold': 41597025, 'liquidity_below_min': 528846, 'borrow_bound_too_small': 81461, 'negative_expected_net': 20647}
- Enregistrements de la session : 4523 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 4523} ; motifs de rejet : {'negative_expected_net': 4523}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 73096249 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096249 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096269 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096270 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096270 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096271 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096272 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096273 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096297 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |
| 73096298 | USDC→[aerodrome]→fBOMB→[aerodrome]→WETH→[aerodrome]→USDC | 0.999999 USDC | 0.003963 USDC | 0.000000 USDC | 0.003976 USDC | -0.0000 | -0.13 |

## Fiabilité et décision
- Observations ghost : 9369 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
