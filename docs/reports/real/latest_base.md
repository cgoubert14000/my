# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T06:13:33+00:00 ; durée 45.78 min ; blocs 66290424 → 66304159 (2347 vus)

## Connexion
- Requêtes RPC : 21566 ; erreurs : 0 ; latence p50/p95 : 503.7/1,470.0 ms
- Rafraîchissements d'état : 2347 ; âge des données au dernier bloc : 6.45 s ; changements de frais LP observés (pools à frais dynamiques) : 2444
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 7288 ; cycles déclenchés par événement : 1850 ; avance médiane sur le rafraîchissement multicall : 356 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,404.23 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 370 pools, 228 jetons, 11366 routes
- Par DEX : uniswap_v3 105, aerodrome 155, aerodrome_slipstream 76, pancakeswap_v3 24, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3538 (énumérés 230, par paires 0), mesurés 373, sous le plancher de 10000.0 $ : 3 → gardés 370 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1412.148764, 'cbBTC': 45035.840348, 'AERO': 0.31355}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 70,851,390 | 1,404.228373 | 66304159 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,118,289 | 0.031485 | 66304159 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,084,395 | 61.462758 | 66304159 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,804,937 | 0.031522 | 66304159 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,462,531 | 1,402.967150 | 66304159 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,642,444 | 0.000022 | 66304159 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,871,542 | 0.031482 | 66304159 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,576,120 | 1,403.429406 | 66304159 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,390,947 | 3.212892 | 66304159 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,037,233 | 44,451.746744 | 66304159 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 1,877,516 | 1.000597 | 66304159 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome_slipstream | WETH/USDC | 100 | 1,803,533 | 1,403.585601 | 66304159 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,419,483 | 0.031534 | 66304159 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,294,386 | 1,191,837.466890 | 66304159 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,087,473 | 15.175867 | 66304159 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,083,427 | 61.415122 | 66304159 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,070,937 | 0.000000 | 66304159 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,040,974 | 89.672574 | 66304159 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/VVV | 3000 | 1,005,768 | 0.043784 | 66304159 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,000,930 | 1,403.739424 | 66304159 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 472 | 965,224 | 0.000022 | 66304159 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 890,856 | 0.005586 | 66304159 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| uniswap_v3 | USDC/cbBTC | 3000 | 864,423 | 0.000022 | 66304159 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 844,588 | 441.340461 | 66304159 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 827,624 | 0.000022 | 66304159 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/AERO | 3000 | 784,812 | 4,511.841380 | 66304159 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 771,225 | 14,001.836871 | 66304159 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 732,815 | 31,564,513.082008 | 66304159 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 680,503 | 92.532528 | 66304159 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 670,720 | 0.000000 | 66304159 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 646,965 | 546,313.258738 | 66304159 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 622,348 | 22,899,980.216026 | 66304159 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 617,404 | 0.010877 | 66304159 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 591,352 | 0.001693 | 66304159 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | WETH/USDC | 3000 | 590,730 | 1,403.861774 | 66304159 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| pancakeswap_v3 | QUID/USDC | 100 | 584,370 | 0.032090 | 66304159 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 550,447 | 0.081828 | 66304159 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4535 | 510,890 | 38.648799 | 66304159 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 487,183 | 1,403.046754 | 66304159 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/wstETH | 3000 | 475,652 | 0.802136 | 66304159 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 460,054 | 4,459,615.535051 | 66304159 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 413,305 | 4,509.932835 | 66304159 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/USDC | 10000 | 411,516 | 1,401.543711 | 66304159 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| uniswap_v3 | WETH/MORPHO | 3000 | 403,520 | 1,026.775394 | 66304159 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 402,883 | 546,236.702659 | 66304159 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | FLOCK/USDC | 3000 | 399,586 | 0.021246 | 66304159 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | TIG/USDC | 10000 | 395,642 | 0.197806 | 66304159 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/NPC | 3000 | 393,867 | 163,447.696501 | 66304159 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 361,162 | 0.031493 | 66304159 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/MAI (stable) | 3000 | 348,859 | 1.361247 | 66304159 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/cbZEC | 10000 | 330,502 | 1.677526 | 66304159 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 314,541 | 0.000007 | 66304159 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/UNI | 10000 | 314,429 | 371.973861 | 66304159 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | AWE/USDC | 3000 | 300,079 | 0.037443 | 66304159 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 280,821 | 6,116.223303 | 66304159 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 277,362 | 2,698,968.366285 | 66304159 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 272,612 | 152.936060 | 66304159 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome_slipstream | WETH/VVV | 2868 | 270,721 | 61.462688 | 66304159 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | USDC/USDT | 100 | 264,801 | 1.002417 | 66304159 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | DOLA/USDC (stable) | 3000 | 257,755 | 0.719107 | 66304159 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 4196 ; routes examinées : 43452218 ; candidats optimisés : 11354 ; net attendu > 0 : 0 ; dernier cycle 488.4 ms
- Rejets (moteur) : {'spread_below_threshold': 41719070, 'liquidity_below_min': 1152036, 'negative_expected_net': 11354, 'borrow_bound_too_small': 4110}
- Enregistrements de la session : 750 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 750} ; motifs de rejet : {'negative_expected_net': 750}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 66300212 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.000831 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0028 | -25.75 |
| 66300212 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.000831 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0028 | -25.75 |
| 66300212 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 1.132623 USDC | 0.000199 USDC | 0.000000 USDC | 0.003189 USDC | -0.0028 | -26.40 |
| 66300212 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 1.132623 USDC | 0.000199 USDC | 0.000000 USDC | 0.003189 USDC | -0.0028 | -26.40 |
| 66300318 | USDC→[aerodrome]→OWB→[uniswap_v3]→USDC | 0.999999 USDC | -0.000057 USDC | 0.000000 USDC | 0.002988 USDC | -0.0028 | -30.45 |
| 66300318 | USDC→[aerodrome]→OWB→[uniswap_v3]→USDC | 0.999999 USDC | -0.000057 USDC | 0.000000 USDC | 0.002988 USDC | -0.0028 | -30.45 |
| 66300319 | USDC→[aerodrome]→OWB→[uniswap_v3]→USDC | 0.999999 USDC | -0.000057 USDC | 0.000000 USDC | 0.002990 USDC | -0.0028 | -30.47 |
| 66300319 | USDC→[aerodrome]→OWB→[uniswap_v3]→USDC | 0.999999 USDC | -0.000057 USDC | 0.000000 USDC | 0.002990 USDC | -0.0028 | -30.47 |
| 66300320 | USDC→[aerodrome]→OWB→[uniswap_v3]→USDC | 0.999999 USDC | -0.000057 USDC | 0.000000 USDC | 0.002991 USDC | -0.0028 | -30.48 |
| 66300212 | USDC→[aerodrome]→OWB→[uniswap_v3]→USDC | 0.999999 USDC | -0.000057 USDC | 0.000000 USDC | 0.002996 USDC | -0.0028 | -30.53 |

## Fiabilité et décision
- Observations ghost : 8998 ; taux observé 0.243 ; borne inférieure crédible (0.9) 0.237 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.7% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
