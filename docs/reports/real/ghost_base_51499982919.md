# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-24T08:55:19+00:00 ; durée 313.5 min ; blocs 74466639 → 74560701 (25461 vus)

## Connexion
- Requêtes RPC : 204848 ; erreurs : 35 ; latence p50/p95 : 215.1/1,086.5 ms
- Rafraîchissements d'état : 25461 ; âge des données au dernier bloc : 3.46 s ; changements de frais LP observés (pools à frais dynamiques) : 7817
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 24646 ; cycles déclenchés par événement : 9662 ; avance médiane sur le rafraîchissement multicall : 265 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,566.54 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 376 pools, 219 jetons, 11316 routes
- Par DEX : uniswap_v3 116, aerodrome 146, aerodrome_slipstream 78, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 123 (rejetés 2) → 528 jetons ; pools candidats 3462 (énumérés 223, par paires 0), mesurés 378, sous le plancher de 10000.0 $ : 2 → gardés 376 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1529.005059, 'cbBTC': 46972.914434, 'AERO': 0.380206}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,135,178 | 1,566.540152 | 74560702 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 23,934,252 | 0.032613 | 74560702 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,716,437 | 46.553486 | 74560702 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,535,307 | 0.032538 | 74560702 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,922,748 | 1,564.952955 | 74560702 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,652,085 | 0.000021 | 74560702 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,768,137 | 1,565.135348 | 74560702 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,633,142 | 0.032603 | 74560702 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,508,861 | 1.000021 | 74560702 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,430,198 | 2.536897 | 74560702 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,246,310 | 45,493.818079 | 74560702 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 107 | 1,859,426 | 1,565.288016 | 74560702 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,732,842 | 0.000021 | 74560702 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,372,438 | 46.644955 | 74560702 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,361,641 | 0.029620 | 74560702 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,733 | 0.865326 | 74560702 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,319,342 | 0.032554 | 74560702 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,314,535 | 1,438,155.583723 | 74560702 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v2 | WETH/USDC | 3000 | 1,081,687 | 1,567.106108 | 74560702 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,061,020 | 86.316253 | 74560702 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,058,616 | 16.304765 | 74560702 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,053,817 | 0.000000 | 74560702 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 984,264 | 0.005530 | 74560702 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 460 | 979,070 | 0.000021 | 74560702 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 925,807 | 475.462517 | 74560702 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | DRB/WETH | 10000 | 889,867 | 0.000000 | 74560702 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/AERO | 3000 | 851,216 | 3,971.370236 | 74560702 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 823,388 | 14,606.375426 | 74560702 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 821,651 | 31,082,946.900495 | 74560702 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 789,642 | 23.286550 | 74560702 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 710,457 | 0.000021 | 74560702 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 705,066 | 585,935.204099 | 74560702 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 687,205 | 22,351,854.681295 | 74560702 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 673,399 | 0.012655 | 74560702 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 650,074 | 1,021.801473 | 74560702 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 639,722 | 0.036922 | 74560702 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 628,918 | 0.001650 | 74560702 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 600,365 | 96.703485 | 74560702 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | TIG/USDC | 10000 | 593,935 | 0.431300 | 74560702 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| pancakeswap_v3 | ELSA/USDC | 100 | 570,557 | 0.085862 | 74560702 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 530,354 | 0.797874 | 74560702 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 528,020 | 4,253,192.316203 | 74560702 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 524,984 | 0.000003 | 74560702 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 515,355 | 1.000888 | 74560702 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 465,746 | 0.026304 | 74560702 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 465,076 | 3,999.162568 | 74560702 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4052 | 435,387 | 584,119.057503 | 74560702 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 426,899 | 1,565.565330 | 74560702 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 410,258 | 347.855199 | 74560702 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 11 | 386,576 | 1.000952 | 74560702 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 372,703 | 1,568.804029 | 74560702 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/cbZEC | 10000 | 370,380 | 2.143125 | 74560702 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 360,648 | 0.000008 | 74560702 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 325,624 | 0.313603 | 74560702 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | AWE/USDC | 3000 | 317,210 | 0.041841 | 74560702 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | EURC/USDC | 500 | 293,305 | 1.067819 | 74560702 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | USDC/MAI (stable) | 3000 | 293,189 | 1.361146 | 74560702 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 289,340 | 6,058.171743 | 74560702 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 285,699 | 3,364,167.322803 | 74560702 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 281,686 | 0.032613 | 74560702 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 35120 ; routes examinées : 397417920 ; candidats optimisés : 83834 ; net attendu > 0 : 0 ; dernier cycle 1226.8 ms
- Rejets (moteur) : {'spread_below_threshold': 385937135, 'liquidity_below_min': 6660937, 'negative_expected_net': 83834, 'borrow_bound_too_small': 37424, 'cycle_budget_exhausted': 5020}
- Enregistrements de la session : 5107 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 5107} ; motifs de rejet : {'negative_expected_net': 5107}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 74513625 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 4.039137 USDC | 0.002034 USDC | 0.000000 USDC | 0.003469 USDC | -0.0013 | -3.55 |
| 74513625 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 4.039137 USDC | 0.002034 USDC | 0.000000 USDC | 0.003469 USDC | -0.0013 | -3.55 |
| 74513626 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 4.039137 USDC | 0.002034 USDC | 0.000000 USDC | 0.003469 USDC | -0.0013 | -3.55 |
| 74513627 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 4.039137 USDC | 0.002034 USDC | 0.000000 USDC | 0.003469 USDC | -0.0013 | -3.55 |
| 74513628 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 4.039137 USDC | 0.002034 USDC | 0.000000 USDC | 0.003469 USDC | -0.0013 | -3.55 |
| 74513629 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 4.039137 USDC | 0.002034 USDC | 0.000000 USDC | 0.003469 USDC | -0.0013 | -3.55 |
| 74513630 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 4.039137 USDC | 0.002034 USDC | 0.000000 USDC | 0.003469 USDC | -0.0013 | -3.55 |
| 74513631 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 4.039137 USDC | 0.002034 USDC | 0.000000 USDC | 0.003469 USDC | -0.0013 | -3.55 |
| 74513631 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 4.039137 USDC | 0.002034 USDC | 0.000000 USDC | 0.003469 USDC | -0.0013 | -3.55 |
| 74513648 | USDC→[pancakeswap_v3]→RIVER→[aerodrome_slipstream]→USDC | 4.039137 USDC | 0.002034 USDC | 0.000000 USDC | 0.003470 USDC | -0.0013 | -3.56 |

## Fiabilité et décision
- Observations ghost : 9424 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
