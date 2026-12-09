# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-09T08:10:10+00:00 ; durée 51.77 min ; blocs 68051614 → 68067136 (2951 vus)

## Connexion
- Requêtes RPC : 30951 ; erreurs : 0 ; latence p50/p95 : 350.3/1,378.6 ms
- Rafraîchissements d'état : 2951 ; âge des données au dernier bloc : 8.92 s ; changements de frais LP observés (pools à frais dynamiques) : 1606
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 10411 ; cycles déclenchés par événement : 2192 ; avance médiane sur le rafraîchissement multicall : 334 ms
- Gaz : base fee 0.005016 gwei ; prix ETH (pool le plus profond) : 1,436.75 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 229 jetons, 10658 routes
- Par DEX : uniswap_v3 111, aerodrome 152, aerodrome_slipstream 80, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 132 (rejetés 2) → 537 jetons ; pools candidats 3511 (énumérés 231, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1431.707464, 'cbBTC': 47982.773042, 'AERO': 0.312074}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,387,673 | 1,436.746236 | 68067162 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,640,688 | 0.029757 | 68067162 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,342,733 | 0.029757 | 68067162 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,172,951 | 62.331693 | 68067162 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,478,972 | 0.000021 | 68067162 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,062,551 | 1,433.776360 | 68067162 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,910,349 | 0.029748 | 68067162 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,540,168 | 0.999163 | 68067162 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,467,490 | 1,433.211827 | 68067162 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,310,714 | 3.209621 | 68067162 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,169,658 | 41,024.099828 | 68067162 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 177 | 1,819,493 | 1,433.310735 | 68067162 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,601,470 | 0.000021 | 68067162 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,549 | 0.856896 | 68067162 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,339,057 | 1,165,818.879168 | 68067162 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,338,748 | 0.029761 | 68067162 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,144,152 | 13.363289 | 68067162 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,076,118 | 0.000000 | 68067162 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,060,086 | 62.564191 | 68067162 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,051,584 | 0.043471 | 68067162 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/cbBTC | 412 | 1,046,760 | 0.000021 | 68067162 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v2 | WETH/USDC | 3000 | 1,034,553 | 1,437.115866 | 68067162 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,033,452 | 90.982662 | 68067162 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 925,475 | 0.005703 | 68067162 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 867,439 | 436.796883 | 68067162 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 821,695 | 14,662.693214 | 68067162 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 760,267 | 4,615.783015 | 68067162 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 745,208 | 32,250,784.946476 | 68067162 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 727,981 | 0.013541 | 68067162 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 709,063 | 0.000021 | 68067162 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 677,009 | 512,758.121844 | 68067162 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 668,986 | 21,051,214.879054 | 68067162 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | DRB/WETH | 10000 | 660,792 | 0.000000 | 68067162 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome | USDC/NOCK | 3000 | 660,350 | 79.932427 | 68067162 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 637,072 | 0.105836 | 68067162 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 636,090 | 0.036749 | 68067162 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 630,025 | 0.001639 | 68067162 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome_slipstream | USDC/SAPIEN | 4550 | 600,837 | 32.186171 | 68067162 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 491,520 | 1,166.392619 | 68067162 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 485,443 | 0.801173 | 68067162 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 473,883 | 4,422,910.472347 | 68067162 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 466,832 | 0.268459 | 68067162 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 456,181 | 1,436.972742 | 68067162 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 445,079 | 0.024779 | 68067162 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 434,753 | 1.001874 | 68067162 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 429,093 | 1,433.931461 | 68067162 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 426,498 | 515,748.638336 | 68067162 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/AERO | 10000 | 410,419 | 4,603.180630 | 68067162 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 356,960 | 371.060039 | 68067162 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 352,967 | 1.864343 | 68067162 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 325,084 | 0.000006 | 68067162 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | USDC/MAI (stable) | 3000 | 317,275 | 1.340043 | 68067162 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 312,703 | 0.040660 | 68067162 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 310,731 | 1.001940 | 68067162 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 298,792 | 5,655.726244 | 68067162 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 2718 | 283,428 | 62.347027 | 68067162 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/DEGEN | 3000 | 280,152 | 2,915,517.500707 | 68067162 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 256,991 | 31.216021 | 68067162 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,765 | 0.700567 | 68067162 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,140 | 0.002806 | 68067162 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 5142 ; routes examinées : 54803436 ; candidats optimisés : 63277 ; net attendu > 0 : 0 ; dernier cycle 2438.5 ms
- Rejets (moteur) : {'spread_below_threshold': 53376792, 'liquidity_below_min': 786497, 'negative_expected_net': 63277, 'borrow_bound_too_small': 5470, 'cycle_budget_exhausted': 360}
- Enregistrements de la session : 1042 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 1042} ; motifs de rejet : {'negative_expected_net': 1042}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 68052786 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 1.283977 USDC | 0.000272 USDC | 0.000000 USDC | 0.003320 USDC | -0.0028 | -23.74 |
| 68052786 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 1.283977 USDC | 0.000272 USDC | 0.000000 USDC | 0.003320 USDC | -0.0028 | -23.74 |
| 68052786 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.000894 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0028 | -23.75 |
| 68052786 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.000894 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0028 | -23.75 |
| 68052787 | WETH→[aerodrome]→TEVA→[uniswap_v3]→WETH | 0.000696 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.09 |
| 68052787 | WETH→[aerodrome]→TEVA→[uniswap_v3]→WETH | 0.000696 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.09 |
| 68052784 | WETH→[aerodrome]→TEVA→[uniswap_v3]→WETH | 0.000696 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.10 |
| 68052784 | WETH→[aerodrome]→TEVA→[uniswap_v3]→WETH | 0.000696 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.10 |
| 68052786 | WETH→[aerodrome]→TEVA→[uniswap_v3]→WETH | 0.000696 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.10 |
| 68052786 | WETH→[aerodrome]→TEVA→[uniswap_v3]→WETH | 0.000696 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -31.10 |

## Fiabilité et décision
- Observations ghost : 9216 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
