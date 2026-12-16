# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-16T00:18:37+00:00 ; durée 203.27 min ; blocs 70888695 → 70949681 (16607 vus)

## Connexion
- Requêtes RPC : 130982 ; erreurs : 8 ; latence p50/p95 : 238.4/1,086.8 ms
- Rafraîchissements d'état : 16607 ; âge des données au dernier bloc : 6.34 s ; changements de frais LP observés (pools à frais dynamiques) : 6059
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 23449 ; cycles déclenchés par événement : 8664 ; avance médiane sur le rafraîchissement multicall : 226 ms
- Gaz : base fee 0.005011 gwei ; prix ETH (pool le plus profond) : 1,378.56 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 377 pools, 224 jetons, 10874 routes
- Par DEX : uniswap_v3 112, aerodrome 150, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 127 (rejetés 2) → 532 jetons ; pools candidats 3497 (énumérés 229, par paires 0), mesurés 379, sous le plancher de 10000.0 $ : 2 → gardés 377 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1406.380214, 'cbBTC': 45396.654372, 'AERO': 0.323741}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 68,416,147 | 1,378.559159 | 70949696 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,726,857 | 0.031168 | 70949696 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 5,976,910 | 60.098253 | 70949696 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,789,959 | 0.031141 | 70949696 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,198,150 | 0.000023 | 70949696 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,927,144 | 1,378.061994 | 70949696 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,758,478 | 0.031162 | 70949696 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,325,057 | 1,377.549177 | 70949696 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,315,070 | 1.000014 | 70949696 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,279,891 | 3.143548 | 70949696 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,096,771 | 40,439.914912 | 70949696 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 107 | 1,689,527 | 1,377.510185 | 70949696 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,540,723 | 0.000023 | 70949696 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,282,449 | 1,170,139.839581 | 70949696 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,212,852 | 0.031163 | 70949696 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,097,773 | 60.027084 | 70949696 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,092,025 | 0.043881 | 70949696 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,052,726 | 16.541172 | 70949696 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,043,659 | 89.211850 | 70949696 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,014,336 | 1,378.762063 | 70949696 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| uniswap_v3 | BNKR/WETH | 10000 | 976,080 | 0.000000 | 70949696 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 532 | 942,738 | 0.000023 | 70949696 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 937,508 | 0.006145 | 70949696 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 865,054 | 0.867012 | 70949696 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 826,931 | 451.795355 | 70949696 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 771,742 | 4,331.431245 | 70949696 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 758,070 | 14,488.285846 | 70949696 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4545 | 712,365 | 26.543217 | 70949696 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 707,534 | 33,129,779.153909 | 70949696 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 682,837 | 0.000000 | 70949696 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 656,051 | 0.000023 | 70949696 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| pancakeswap_v3 | ELSA/USDC | 100 | 633,713 | 0.104453 | 70949696 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/BRETT | 10000 | 632,776 | 552,995.694980 | 70949696 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | QUID/USDC | 100 | 615,365 | 0.034712 | 70949696 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | USDC/NOCK | 3000 | 608,261 | 94.208895 | 70949696 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/TOSHI | 10000 | 603,269 | 22,575,396.575047 | 70949696 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 601,654 | 0.010176 | 70949696 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 575,442 | 0.001629 | 70949696 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 544,841 | 1,057.139900 | 70949696 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 486,256 | 0.290039 | 70949696 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 474,379 | 4,072,465.539668 | 70949696 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 466,282 | 0.799459 | 70949696 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | FLOCK/USDC | 3000 | 450,120 | 0.025112 | 70949696 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 449,609 | 0.000003 | 70949696 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| pancakeswap_v3 | WETH/USDC | 500 | 398,131 | 1,378.196090 | 70949696 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 395,410 | 4,315.325998 | 70949696 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 394,181 | 550,989.555714 | 70949696 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/USDC | 3000 | 355,102 | 1,380.332090 | 70949696 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/UNI | 10000 | 343,616 | 360.781773 | 70949696 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 316,671 | 0.000007 | 70949696 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 316,070 | 2.230003 | 70949696 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 312,362 | 0.040571 | 70949696 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 299,543 | 1.365429 | 70949696 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 293,129 | 1.002040 | 70949696 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 271,440 | 5,885.571423 | 70949696 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 260,797 | 3,096,816.194844 | 70949696 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8409 | 259,478 | 60.124062 | 70949696 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 258,031 | 30.964958 | 70949696 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 250,848 | 0.691538 | 70949696 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/USDC | 100 | 248,400 | 1,377.646374 | 70949696 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |

## Recherche d'opportunités
- Cycles : 25270 ; routes examinées : 122658720 ; candidats optimisés : 51559 ; net attendu > 0 : 0 ; dernier cycle 1234.1 ms
- Rejets (moteur) : {'spread_below_threshold': 119279937, 'liquidity_below_min': 1548937, 'unquotable': 248160, 'negative_expected_net': 51559, 'borrow_bound_too_small': 11280, 'cycle_budget_exhausted': 801}
- Enregistrements de la session : 23 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 23} ; motifs de rejet : {'negative_expected_net': 23}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 70948946 | cbBTC→[aerodrome]→tBTC→[pancakeswap_v3]→cbBTC | 0.000023 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0024 | -26.54 |
| 70948946 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000023 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0024 | -26.54 |
| 70948946 | cbBTC→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC | 0.000037 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0024 | -16.13 |
| 70933216 | cbBTC→[aerodrome]→tBTC→[pancakeswap_v3]→cbBTC | 0.000036 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0025 | -16.49 |
| 70948946 | WETH→[aerodrome_slipstream]→cbBTC→[aerodrome]→tBTC→[aerodrome]→WETH | 0.000725 WETH | -0.000001 WETH | 0.000000 WETH | 0.000003 WETH | -0.0051 | -55.07 |
| 70936981 | cbBTC→[aerodrome]→tBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000023 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0073 | -79.75 |
| 70948946 | cbBTC→[aerodrome]→tBTC→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→cbBTC | 0.000023 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0089 | -97.30 |
| 70948946 | cbBTC→[aerodrome]→tBTC→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→cbBTC | 0.000023 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0089 | -97.30 |
| 70948946 | cbBTC→[aerodrome]→tBTC→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.000023 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0089 | -97.30 |
| 70948946 | cbBTC→[aerodrome]→tBTC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.000023 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0089 | -97.30 |

## Fiabilité et décision
- Observations ghost : 9306 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
