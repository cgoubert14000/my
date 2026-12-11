# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-11T18:02:57+00:00 ; durée 15.26 min ; blocs 69104414 → 69108976 (1673 vus)

## Connexion
- Requêtes RPC : 14516 ; erreurs : 0 ; latence p50/p95 : 85.8/762.0 ms
- Rafraîchissements d'état : 1673 ; âge des données au dernier bloc : 6.3 s ; changements de frais LP observés (pools à frais dynamiques) : 841
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 2212 ; cycles déclenchés par événement : 591 ; avance médiane sur le rafraîchissement multicall : 128 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,444.54 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 382 pools, 229 jetons, 10816 routes
- Par DEX : uniswap_v3 112, aerodrome 154, aerodrome_slipstream 78, pancakeswap_v3 29, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 132 (rejetés 2) → 537 jetons ; pools candidats 3552 (énumérés 231, par paires 0), mesurés 384, sous le plancher de 10000.0 $ : 2 → gardés 382 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1441.417078, 'cbBTC': 46880.872097, 'AERO': 0.336016}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,270,730 | 1,444.540623 | 69108980 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,055,477 | 0.030773 | 69108980 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,066,091 | 65.240344 | 69108980 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,941,620 | 0.030837 | 69108980 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,252,594 | 0.000021 | 69108980 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,206,774 | 1,445.551171 | 69108980 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,989,312 | 0.030760 | 69108980 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,496,636 | 1,445.472808 | 69108980 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,470,196 | 0.998137 | 69108980 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,369,715 | 2.944996 | 69108980 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,146,176 | 42,382.855231 | 69108980 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 115 | 1,734,572 | 1,445.606462 | 69108980 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,626,166 | 0.000021 | 69108980 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,333,644 | 1,188,089.804649 | 69108980 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,326,936 | 0.030822 | 69108980 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,119,943 | 65.495050 | 69108980 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,097,456 | 0.861269 | 69108980 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,096,135 | 14.880131 | 69108980 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | USDC/VVV | 3000 | 1,076,462 | 0.045168 | 69108980 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,041,574 | 89.569350 | 69108980 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,037,811 | 1,445.328149 | 69108980 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,037,544 | 0.000000 | 69108980 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 484 | 954,205 | 0.000021 | 69108980 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 880,323 | 0.005411 | 69108980 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 864,967 | 455.023018 | 69108980 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 817,044 | 4,260.039381 | 69108980 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 796,995 | 14,786.899788 | 69108980 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 746,005 | 32,513,694.320644 | 69108980 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 695,316 | 0.000000 | 69108980 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 690,984 | 0.000021 | 69108980 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 665,948 | 545,411.663420 | 69108980 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 645,612 | 22,596,622.891907 | 69108980 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 644,875 | 0.108201 | 69108980 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | USDC/NOCK | 3000 | 639,328 | 85.275400 | 69108980 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | XDP/USDC | 100 | 634,102 | 0.011225 | 69108980 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| aerodrome_slipstream | USDC/SAPIEN | 4535 | 632,575 | 30.445176 | 69108980 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | QUID/USDC | 100 | 631,162 | 0.036167 | 69108980 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 604,144 | 0.001594 | 69108980 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 520,622 | 1,094.855422 | 69108980 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | CRV/cbBTC | 3000 | 499,864 | 0.000003 | 69108980 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/wstETH | 3000 | 488,076 | 0.801173 | 69108980 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 485,578 | 4,264,381.858594 | 69108980 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 475,230 | 0.277357 | 69108980 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 452,727 | 0.025369 | 69108980 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/USDC | 3000 | 452,573 | 1,449.825821 | 69108980 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/USDT | 8 | 440,111 | 1.001436 | 69108980 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 428,440 | 1,445.498796 | 69108980 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 423,937 | 4,291.057300 | 69108980 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 415,780 | 543,265.007498 | 69108980 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 357,523 | 2.041835 | 69108980 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 341,632 | 385.065679 | 69108980 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 340,460 | 0.000007 | 69108980 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 310,326 | 0.040044 | 69108980 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 306,292 | 1.358419 | 69108980 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 300,841 | 1.001384 | 69108980 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 288,749 | 6,121.857645 | 69108980 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 282,127 | 2,909,371.309082 | 69108980 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2763 | 262,972 | 65.254113 | 69108980 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,507 | 31.334016 | 69108980 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,892 | 0.701169 | 69108980 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 2255 ; routes examinées : 24390080 ; candidats optimisés : 16689 ; net attendu > 0 : 0 ; dernier cycle 1349.7 ms
- Rejets (moteur) : {'spread_below_threshold': 23718480, 'liquidity_below_min': 400051, 'negative_expected_net': 16689, 'borrow_bound_too_small': 2319, 'cycle_budget_exhausted': 1785}
- Enregistrements de la session : 6525 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 6525} ; motifs de rejet : {'negative_expected_net': 6525}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 69108398 | USDC→[aerodrome_slipstream]→AERO→[uniswap_v3]→USDC | 4.670000 USDC | 0.000424 USDC | 0.000000 USDC | 0.003255 USDC | -0.0026 | -6.06 |
| 69108398 | USDC→[aerodrome_slipstream]→AERO→[uniswap_v3]→USDC | 4.670000 USDC | 0.000424 USDC | 0.000000 USDC | 0.003255 USDC | -0.0026 | -6.06 |
| 69108280 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 1.607820 USDC | 0.000413 USDC | 0.000000 USDC | 0.003256 USDC | -0.0026 | -17.68 |
| 69108281 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 1.607820 USDC | 0.000413 USDC | 0.000000 USDC | 0.003256 USDC | -0.0026 | -17.68 |
| 69108280 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.001123 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0026 | -17.53 |
| 69108281 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.001123 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0026 | -17.53 |
| 69108280 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 1.606059 USDC | 0.000401 USDC | 0.000000 USDC | 0.003256 USDC | -0.0026 | -17.78 |
| 69108281 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 1.606059 USDC | 0.000401 USDC | 0.000000 USDC | 0.003256 USDC | -0.0026 | -17.78 |
| 69108282 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 1.606059 USDC | 0.000401 USDC | 0.000000 USDC | 0.003256 USDC | -0.0026 | -17.78 |
| 69108282 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 1.606059 USDC | 0.000401 USDC | 0.000000 USDC | 0.003256 USDC | -0.0026 | -17.78 |

## Fiabilité et décision
- Observations ghost : 9233 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
