# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-13T07:40:09+00:00 ; durée 191.87 min ; blocs 69728591 → 69786156 (21376 vus)

## Connexion
- Requêtes RPC : 184212 ; erreurs : 65 ; latence p50/p95 : 65.6/769.5 ms
- Rafraîchissements d'état : 21376 ; âge des données au dernier bloc : 2.58 s ; changements de frais LP observés (pools à frais dynamiques) : 5387
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 3206 ; cycles déclenchés par événement : 926 ; avance médiane sur le rafraîchissement multicall : 125 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,489.80 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 377 pools, 226 jetons, 10814 routes
- Par DEX : uniswap_v3 111, aerodrome 153, aerodrome_slipstream 78, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 130 (rejetés 2) → 535 jetons ; pools candidats 3495 (énumérés 230, par paires 0), mesurés 379, sous le plancher de 10000.0 $ : 2 → gardés 377 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1471.40447, 'cbBTC': 47913.092801, 'AERO': 0.345131}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,998,102 | 1,489.796535 | 69786159 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,079,858 | 0.030751 | 69786159 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,371,791 | 62.893510 | 69786159 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,145,981 | 0.030676 | 69786159 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,663,529 | 0.000021 | 69786159 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,324,379 | 1,493.344306 | 69786159 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,043,864 | 0.030748 | 69786159 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,566,710 | 1,493.554058 | 69786159 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,549,021 | 0.998793 | 69786159 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,397,501 | 2.872695 | 69786159 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,284,969 | 39,769.929796 | 69786159 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 146 | 1,794,024 | 1,493.505266 | 69786159 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,688,067 | 0.000021 | 69786159 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,373,222 | 1,191,905.181906 | 69786159 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,366,363 | 0.030690 | 69786159 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,149,167 | 63.100113 | 69786159 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,143,008 | 0.042103 | 69786159 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,085,956 | 15.242411 | 69786159 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,057,186 | 0.000000 | 69786159 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,054,058 | 1,489.614921 | 69786159 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,041,273 | 89.621058 | 69786159 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 993,623 | 0.861997 | 69786159 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | USDC/cbBTC | 520 | 976,171 | 0.000021 | 69786159 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 901,863 | 0.005324 | 69786159 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 890,673 | 457.440956 | 69786159 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 820,651 | 14,884.173501 | 69786159 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 815,340 | 4,276.798372 | 69786159 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 768,360 | 32,637,379.374424 | 69786159 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 746,137 | 0.000000 | 69786159 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 712,054 | 0.000021 | 69786159 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 678,260 | 566,263.903009 | 69786159 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 670,014 | 22,501,981.284971 | 69786159 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 655,283 | 81.173360 | 69786159 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 645,069 | 29.693875 | 69786159 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | ELSA/USDC | 100 | 642,960 | 0.107593 | 69786159 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 635,871 | 0.036612 | 69786159 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 620,033 | 0.001577 | 69786159 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 600,804 | 0.010165 | 69786159 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 541,179 | 1,112.430672 | 69786159 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 503,894 | 0.799500 | 69786159 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 498,187 | 4,311,197.727884 | 69786159 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 493,448 | 0.298734 | 69786159 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 484,877 | 0.000003 | 69786159 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome_slipstream | USDC/USDT | 8 | 465,389 | 1.001292 | 69786159 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 451,606 | 1,490.376759 | 69786159 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 449,869 | 0.025128 | 69786159 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 442,179 | 1,493.200992 | 69786159 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 435,908 | 4,259.424716 | 69786159 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 420,549 | 564,488.534182 | 69786159 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 367,074 | 2.032388 | 69786159 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 362,642 | 368.359252 | 69786159 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 349,671 | 0.000007 | 69786159 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 315,185 | 0.041308 | 69786159 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 301,559 | 1.354265 | 69786159 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 297,728 | 1.001283 | 69786159 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 297,374 | 6,139.211485 | 69786159 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 288,990 | 2,948,662.843342 | 69786159 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2778 | 275,541 | 62.858757 | 69786159 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/USDC | 100 | 265,369 | 1,493.558207 | 69786159 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/TALNT | 3000 | 257,026 | 31.207464 | 69786159 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 22298 ; routes examinées : 241130572 ; candidats optimisés : 108474 ; net attendu > 0 : 0 ; dernier cycle 1502.8 ms
- Rejets (moteur) : {'spread_below_threshold': 234861832, 'liquidity_below_min': 3771577, 'negative_expected_net': 108474, 'cycle_budget_exhausted': 23651, 'borrow_bound_too_small': 22451, 'unquotable': 198}
- Enregistrements de la session : 2292 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 2292} ; motifs de rejet : {'negative_expected_net': 2292}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 69735625 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000032 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0026 | -18.79 |
| 69735625 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000032 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0026 | -18.79 |
| 69735625 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 2.623956 USDC | 0.000239 USDC | 0.000000 USDC | 0.003305 USDC | -0.0028 | -11.68 |
| 69735625 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 2.623956 USDC | 0.000239 USDC | 0.000000 USDC | 0.003305 USDC | -0.0028 | -11.68 |
| 69735620 | WETH→[aerodrome]→TEVA→[uniswap_v3]→WETH | 0.000680 WETH | -0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0030 | -32.76 |
| 69735621 | WETH→[aerodrome]→TEVA→[uniswap_v3]→WETH | 0.000680 WETH | -0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0030 | -32.76 |
| 69735621 | WETH→[aerodrome]→TEVA→[uniswap_v3]→WETH | 0.000680 WETH | -0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0030 | -32.76 |
| 69735622 | WETH→[aerodrome]→TEVA→[uniswap_v3]→WETH | 0.000680 WETH | -0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0030 | -32.76 |
| 69735622 | WETH→[aerodrome]→TEVA→[uniswap_v3]→WETH | 0.000680 WETH | -0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0030 | -32.76 |
| 69735623 | WETH→[aerodrome]→TEVA→[uniswap_v3]→WETH | 0.000680 WETH | -0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0030 | -32.76 |

## Fiabilité et décision
- Observations ghost : 9252 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
