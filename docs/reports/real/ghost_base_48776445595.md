# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-11T14:34:43+00:00 ; durée 151.73 min ; blocs 69000840 → 69046512 (12066 vus)

## Connexion
- Requêtes RPC : 105628 ; erreurs : 85 ; latence p50/p95 : 280.5/951.1 ms
- Rafraîchissements d'état : 12066 ; âge des données au dernier bloc : 5.99 s ; changements de frais LP observés (pools à frais dynamiques) : 5028
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 17726 ; cycles déclenchés par événement : 7060 ; avance médiane sur le rafraîchissement multicall : 292 ms
- Gaz : base fee 0.006538 gwei ; prix ETH (pool le plus profond) : 1,437.19 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 229 jetons, 10914 routes
- Par DEX : uniswap_v3 110, aerodrome 154, aerodrome_slipstream 81, pancakeswap_v3 29, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 132 (rejetés 2) → 537 jetons ; pools candidats 3543 (énumérés 234, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1460.860313, 'cbBTC': 46873.989955, 'AERO': 0.331066}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 70,727,668 | 1,437.188394 | 69046529 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,884,148 | 0.030897 | 69046529 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,013,107 | 65.719132 | 69046529 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,895,381 | 0.030972 | 69046529 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,474,112 | 0.000022 | 69046529 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,188,332 | 1,433.709590 | 69046529 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,966,458 | 0.030894 | 69046529 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,484,195 | 1,433.940746 | 69046529 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,447,879 | 0.997978 | 69046529 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,341,342 | 3.017815 | 69046529 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,151,066 | 41,762.015102 | 69046529 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 402 | 1,723,066 | 1,433.784226 | 69046529 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,608,804 | 0.000022 | 69046529 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,326,239 | 1,189,195.011909 | 69046529 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2595 | 1,317,307 | 0.030960 | 69046529 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,107,098 | 65.815708 | 69046529 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,093,855 | 14.959542 | 69046529 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | USDC/VVV | 3000 | 1,066,284 | 0.045667 | 69046529 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,042,451 | 0.000000 | 69046529 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome | USDC/SEND | 3000 | 1,041,790 | 89.532202 | 69046529 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,035,151 | 1,437.435904 | 69046529 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 994,009 | 0.859359 | 69046529 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | USDC/cbBTC | 556 | 946,277 | 0.000022 | 69046529 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 875,568 | 0.005409 | 69046529 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 860,078 | 456.084322 | 69046529 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 801,432 | 4,346.069706 | 69046529 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 790,271 | 14,743.574988 | 69046529 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 741,401 | 32,653,466.744437 | 69046529 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 690,359 | 0.000000 | 69046529 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 685,162 | 0.000022 | 69046529 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 661,272 | 548,468.639875 | 69046529 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| aerodrome_slipstream | USDC/SAPIEN | 4815 | 658,433 | 28.864892 | 69046529 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | ELSA/USDC | 100 | 650,813 | 0.110181 | 69046529 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | XDP/USDC | 100 | 649,792 | 0.011746 | 69046529 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 642,332 | 22,596,617.090599 | 69046529 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 637,173 | 85.853221 | 69046529 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 631,686 | 0.036217 | 69046529 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 600,735 | 0.001606 | 69046529 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 509,978 | 1,122.476066 | 69046529 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | CRV/cbBTC | 3000 | 493,567 | 0.000003 | 69046529 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 485,592 | 0.801173 | 69046529 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 483,487 | 4,257,425.693548 | 69046529 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 483,096 | 0.286588 | 69046529 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 453,928 | 0.025468 | 69046529 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/USDC | 3000 | 451,478 | 1,437.396295 | 69046529 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/USDT | 8 | 435,700 | 1.001647 | 69046529 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 426,419 | 1,433.738869 | 69046529 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 417,827 | 4,343.245183 | 69046529 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4106 | 412,440 | 547,090.795635 | 69046529 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 381,699 | 2.012276 | 69046529 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 338,856 | 386.444404 | 69046529 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 334,560 | 0.000007 | 69046529 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 310,697 | 0.040140 | 69046529 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 306,292 | 1.358419 | 69046529 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 288,893 | 6,053.655667 | 69046529 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 281,229 | 2,898,578.848193 | 69046529 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/USDT | 100 | 265,520 | 1.001656 | 69046529 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome_slipstream | WETH/VVV | 2742 | 257,920 | 65.678308 | 69046529 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,425 | 31.353942 | 69046529 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,892 | 0.701169 | 69046529 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 19125 ; routes examinées : 208730250 ; candidats optimisés : 57166 ; net attendu > 0 : 0 ; dernier cycle 1216.5 ms
- Rejets (moteur) : {'spread_below_threshold': 201590243, 'liquidity_below_min': 4616115, 'negative_expected_net': 57166, 'borrow_bound_too_small': 19199, 'cycle_budget_exhausted': 431}
- Enregistrements de la session : 220 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 220} ; motifs de rejet : {'negative_expected_net': 220}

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
