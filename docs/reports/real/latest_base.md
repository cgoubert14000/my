# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-08T14:23:44+00:00 ; durée 27.29 min ; blocs 67739033 → 67747224 (2833 vus)

## Connexion
- Requêtes RPC : 23970 ; erreurs : 5 ; latence p50/p95 : 251.6/864.5 ms
- Rafraîchissements d'état : 2833 ; âge des données au dernier bloc : 4.19 s ; changements de frais LP observés (pools à frais dynamiques) : 1309
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 6648 ; cycles déclenchés par événement : 1649 ; avance médiane sur le rafraîchissement multicall : 195 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,446.95 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 229 jetons, 11730 routes
- Par DEX : uniswap_v3 113, aerodrome 155, aerodrome_slipstream 80, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3519 (énumérés 234, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1446.950278, 'cbBTC': 47707.199391, 'AERO': 0.309565}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,699,678 | 1,446.947656 | 67747224 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,403,827 | 0.030422 | 67747224 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,692,155 | 0.030410 | 67747224 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,103,475 | 64.663802 | 67747224 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,327,809 | 0.000021 | 67747224 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,114,402 | 1,446.505996 | 67747224 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,957,573 | 0.030431 | 67747224 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,500,591 | 1.000001 | 67747224 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,481,652 | 1,445.859552 | 67747224 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,301,520 | 3.254776 | 67747224 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,183,375 | 41,087.571083 | 67747224 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 138 | 1,829,590 | 1,446.027091 | 67747224 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,571,368 | 0.000021 | 67747224 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,360,129 | 0.854680 | 67747224 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,356,392 | 1,152,403.614682 | 67747224 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,335,417 | 0.030396 | 67747224 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,160,557 | 12.908028 | 67747224 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,089,737 | 0.000000 | 67747224 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,076,718 | 64.309935 | 67747224 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v2 | WETH/USDC | 3000 | 1,038,029 | 1,446.871072 | 67747224 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,033,571 | 90.961764 | 67747224 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/VVV | 3000 | 1,032,779 | 0.044674 | 67747224 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/cbBTC | 472 | 1,031,888 | 0.000021 | 67747224 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 920,219 | 0.005696 | 67747224 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 884,317 | 408.749681 | 67747224 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 837,802 | 13,424.933852 | 67747224 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 754,101 | 31,956,085.720531 | 67747224 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | WETH/AERO | 3000 | 751,525 | 4,708.241219 | 67747224 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 706,614 | 0.000021 | 67747224 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 706,313 | 0.013634 | 67747224 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 689,351 | 497,479.310225 | 67747224 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 687,081 | 0.000000 | 67747224 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 655,141 | 22,087,671.399340 | 67747224 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 636,413 | 86.058563 | 67747224 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 626,881 | 0.102678 | 67747224 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 622,770 | 0.001651 | 67747224 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 621,028 | 0.035242 | 67747224 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 5025 | 596,120 | 32.329863 | 67747224 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 516,537 | 1,094.808455 | 67747224 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 488,890 | 0.801173 | 67747224 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 473,636 | 0.276408 | 67747224 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 466,997 | 4,618,054.065825 | 67747224 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 457,835 | 1,450.254322 | 67747224 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 448,906 | 0.025006 | 67747224 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4070 | 436,289 | 501,285.254084 | 67747224 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 428,858 | 1,446.283056 | 67747224 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 409,009 | 4,675.641075 | 67747224 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 362,259 | 367.151140 | 67747224 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 348,154 | 1.930398 | 67747224 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/USDT | 100 | 334,161 | 1.002297 | 67747224 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,686 | 1.349301 | 67747224 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 320,363 | 0.000006 | 67747224 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 315,869 | 0.041487 | 67747224 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 303,264 | 5,568.384766 | 67747224 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 290,323 | 2,757,271.807303 | 67747224 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2706 | 275,931 | 64.652921 | 67747224 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,605 | 31.310120 | 67747224 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,930 | 0.002847 | 67747224 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67747224 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 235,072 | 0.030422 | 67747224 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 4481 ; routes examinées : 52562130 ; candidats optimisés : 66961 ; net attendu > 0 : 0 ; dernier cycle 117.8 ms
- Rejets (moteur) : {'spread_below_threshold': 51404298, 'liquidity_below_min': 741228, 'negative_expected_net': 66961, 'borrow_bound_too_small': 5032, 'cycle_budget_exhausted': 390}
- Enregistrements de la session : 24749 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 24749} ; motifs de rejet : {'negative_expected_net': 24749}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 67746491 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.010968 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0017 | -1.19 |
| 67746491 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.010968 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0017 | -1.19 |
| 67746492 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.010968 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0017 | -1.19 |
| 67746492 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.010968 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0017 | -1.19 |
| 67746493 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.010968 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0017 | -1.19 |
| 67746494 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.010968 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0017 | -1.19 |
| 67746490 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→WETH | 0.010968 WETH | 0.000001 WETH | 0.000000 WETH | 0.000002 WETH | -0.0017 | -1.19 |
| 67746490 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 15.616421 USDC | 0.001191 USDC | 0.000000 USDC | 0.003084 USDC | -0.0017 | -1.21 |
| 67746491 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 15.616421 USDC | 0.001191 USDC | 0.000000 USDC | 0.003084 USDC | -0.0017 | -1.21 |
| 67746491 | USDC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 15.616421 USDC | 0.001191 USDC | 0.000000 USDC | 0.003084 USDC | -0.0017 | -1.21 |

## Fiabilité et décision
- Observations ghost : 9194 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
