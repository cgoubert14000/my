# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-11T14:52:58+00:00 ; durée 169.99 min ; blocs 69000840 → 69051984 (13548 vus)

## Connexion
- Requêtes RPC : 118170 ; erreurs : 85 ; latence p50/p95 : 238.8/974.1 ms
- Rafraîchissements d'état : 13548 ; âge des données au dernier bloc : 6.25 s ; changements de frais LP observés (pools à frais dynamiques) : 6416
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 17762 ; cycles déclenchés par événement : 7072 ; avance médiane sur le rafraîchissement multicall : 292 ms
- Gaz : base fee 0.008648 gwei ; prix ETH (pool le plus profond) : 1,422.16 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 229 jetons, 10914 routes
- Par DEX : uniswap_v3 110, aerodrome 154, aerodrome_slipstream 81, pancakeswap_v3 29, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 132 (rejetés 2) → 537 jetons ; pools candidats 3543 (énumérés 234, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1460.860313, 'cbBTC': 46873.989955, 'AERO': 0.331066}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,656,727 | 1,422.164226 | 69052001 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,644,536 | 0.030964 | 69052001 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 5,961,953 | 65.463674 | 69052001 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,825,384 | 0.030921 | 69052001 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,457,094 | 0.000022 | 69052001 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,151,279 | 1,422.245272 | 69052001 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,931,536 | 0.030972 | 69052001 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,461,082 | 1,422.476073 | 69052001 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,417,120 | 0.997977 | 69052001 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,332,111 | 3.041754 | 69052001 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,134,093 | 41,546.487955 | 69052001 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 162 | 1,708,265 | 1,422.343790 | 69052001 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,585,171 | 0.000022 | 69052001 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,313,786 | 1,186,641.590138 | 69052001 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2510 | 1,302,062 | 0.030924 | 69052001 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,097,882 | 65.815708 | 69052001 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,089,839 | 15.101541 | 69052001 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | USDC/VVV | 3000 | 1,060,989 | 0.046004 | 69052001 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,041,774 | 89.534839 | 69052001 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,032,057 | 0.000000 | 69052001 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,029,734 | 1,422.678690 | 69052001 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 993,856 | 0.859527 | 69052001 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | USDC/cbBTC | 460 | 935,403 | 0.000022 | 69052001 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 866,413 | 0.005409 | 69052001 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 851,539 | 455.022299 | 69052001 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 794,569 | 4,321.845339 | 69052001 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 781,822 | 14,712.361501 | 69052001 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 734,635 | 32,529,289.296163 | 69052001 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 681,196 | 0.000000 | 69052001 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 677,021 | 0.000022 | 69052001 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 654,870 | 547,239.765819 | 69052001 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| aerodrome_slipstream | USDC/SAPIEN | 4505 | 648,228 | 29.471476 | 69052001 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | XDP/USDC | 100 | 647,678 | 0.011682 | 69052001 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | ELSA/USDC | 100 | 646,025 | 0.108590 | 69052001 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | USDC/NOCK | 3000 | 636,872 | 85.934550 | 69052001 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/TOSHI | 10000 | 635,611 | 22,596,617.090599 | 69052001 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 630,185 | 0.036076 | 69052001 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 594,150 | 0.001611 | 69052001 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 504,178 | 1,124.033189 | 69052001 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | CRV/cbBTC | 3000 | 487,072 | 0.000003 | 69052001 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 482,790 | 0.286228 | 69052001 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/wstETH | 3000 | 480,516 | 0.801173 | 69052001 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 479,086 | 4,245,989.134661 | 69052001 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 450,464 | 0.025187 | 69052001 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/USDC | 3000 | 449,113 | 1,418.650651 | 69052001 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/USDT | 8 | 435,699 | 1.001705 | 69052001 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 422,350 | 1,422.350265 | 69052001 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 413,999 | 4,343.245183 | 69052001 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4049 | 408,614 | 544,117.378589 | 69052001 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 377,706 | 2.012276 | 69052001 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 336,147 | 385.323625 | 69052001 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 331,206 | 0.000007 | 69052001 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 309,629 | 0.039865 | 69052001 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 306,292 | 1.358419 | 69052001 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 285,873 | 6,053.655667 | 69052001 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 279,109 | 2,882,401.958627 | 69052001 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/USDT | 100 | 265,519 | 1.001657 | 69052001 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/TALNT | 3000 | 256,425 | 31.353942 | 69052001 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | WETH/VVV | 2754 | 255,746 | 65.438576 | 69052001 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,892 | 0.701169 | 69052001 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 20619 ; routes examinées : 225035766 ; candidats optimisés : 65292 ; net attendu > 0 : 0 ; dernier cycle 1479.8 ms
- Rejets (moteur) : {'spread_below_threshold': 217356193, 'liquidity_below_min': 4900041, 'negative_expected_net': 65292, 'borrow_bound_too_small': 20693, 'cycle_budget_exhausted': 613}
- Enregistrements de la session : 221 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 221} ; motifs de rejet : {'negative_expected_net': 221}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 69013025 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000021 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0026 | -28.09 |
| 69013025 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000021 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0026 | -28.09 |
| 69013025 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 1.218796 USDC | 0.000237 USDC | 0.000000 USDC | 0.003275 USDC | -0.0028 | -24.93 |
| 69013025 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 1.218796 USDC | 0.000237 USDC | 0.000000 USDC | 0.003275 USDC | -0.0028 | -24.93 |
| 69013025 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 0.999999 USDC | -0.000092 USDC | 0.000000 USDC | 0.003275 USDC | -0.0031 | -33.67 |
| 69013025 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.000689 WETH | -0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0031 | -33.68 |
| 69013025 | cbBTC→[aerodrome]→tBTC→[pancakeswap_v3]→cbBTC | 0.000021 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0034 | -37.45 |
| 69013025 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000021 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0034 | -37.45 |
| 69013025 | cbBTC→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC | 0.000021 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0034 | -37.45 |
| 69013025 | cbBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000021 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0034 | -37.45 |

## Fiabilité et décision
- Observations ghost : 9230 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
