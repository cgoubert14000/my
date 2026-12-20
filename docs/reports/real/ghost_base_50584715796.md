# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-20T08:52:53+00:00 ; durée 207.05 min ; blocs 72769852 → 72831954 (22950 vus)

## Connexion
- Requêtes RPC : 198340 ; erreurs : 60 ; latence p50/p95 : 97.7/699.9 ms
- Rafraîchissements d'état : 22950 ; âge des données au dernier bloc : 6.74 s ; changements de frais LP observés (pools à frais dynamiques) : 4025
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 17590 ; cycles déclenchés par événement : 5800 ; avance médiane sur le rafraîchissement multicall : 144 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,548.24 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 382 pools, 224 jetons, 11982 routes
- Par DEX : uniswap_v3 114, aerodrome 150, aerodrome_slipstream 81, pancakeswap_v3 27, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 128 (rejetés 2) → 533 jetons ; pools candidats 3497 (énumérés 228, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 3 → gardés 382 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1542.832238, 'cbBTC': 46287.754292, 'AERO': 0.41206}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,171,477 | 1,548.239560 | 72831979 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,208,659 | 0.033325 | 72831979 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,195,436 | 52.297746 | 72831979 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,590,540 | 0.033252 | 72831979 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,714,936 | 1,550.092213 | 72831979 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,375,179 | 0.000021 | 72831979 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,720,085 | 0.033312 | 72831979 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,719,061 | 1,549.592203 | 72831979 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,543,510 | 2.385975 | 72831979 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,443,253 | 1.000000 | 72831979 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,265,051 | 43,708.254144 | 72831979 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 193 | 1,835,695 | 1,549.319359 | 72831979 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,693,002 | 0.000021 | 72831979 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,382,533 | 1,269,967.642909 | 72831979 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,335,879 | 52.361169 | 72831979 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,299,648 | 0.033271 | 72831979 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,273,013 | 0.033853 | 72831979 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,098,558 | 0.000000 | 72831979 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,074,649 | 1,554.108187 | 72831979 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,054,000 | 87.469766 | 72831979 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,025,678 | 17.756151 | 72831979 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | CLANKER/WETH | 10000 | 965,005 | 0.005499 | 72831979 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 952,420 | 0.000021 | 72831979 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 917,175 | 478.726238 | 72831979 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 897,242 | 0.868923 | 72831979 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/AERO | 3000 | 877,981 | 3,703.038105 | 72831979 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 812,059 | 0.000000 | 72831979 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 809,142 | 31,126,076.928682 | 72831979 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 800,317 | 14,344.562920 | 72831979 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4535 | 773,544 | 23.827191 | 72831979 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/BRETT | 10000 | 701,166 | 575,296.191855 | 72831979 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 679,136 | 0.000021 | 72831979 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/TOSHI | 10000 | 651,736 | 24,093,257.945185 | 72831979 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 644,542 | 882.417632 | 72831979 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | ELSA/USDC | 100 | 626,710 | 0.102091 | 72831979 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 621,074 | 0.035219 | 72831979 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 618,410 | 0.010701 | 72831979 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 614,923 | 0.001686 | 72831979 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 610,029 | 93.663643 | 72831979 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | CRV/cbBTC | 3000 | 604,616 | 0.000003 | 72831979 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 541,546 | 1.000728 | 72831979 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 523,989 | 0.798482 | 72831979 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 517,675 | 0.327732 | 72831979 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 517,161 | 4,325,422.675544 | 72831979 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 478,636 | 3,710.620250 | 72831979 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 472,270 | 0.026886 | 72831979 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 434,313 | 578,242.865411 | 72831979 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 431,963 | 1,550.225443 | 72831979 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 385,079 | 346.078671 | 72831979 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | WETH/USDC | 3000 | 374,935 | 1,554.108762 | 72831979 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/USDT | 8 | 372,592 | 1.000637 | 72831979 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 361,006 | 0.000009 | 72831979 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 343,796 | 2.321411 | 72831979 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | USDC/MORPHO | 10000 | 318,095 | 0.570924 | 72831979 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | AWE/USDC | 3000 | 314,244 | 0.041062 | 72831979 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | VIRTUAL/USDC | 3000 | 307,205 | 0.316772 | 72831979 | `0x529d2863a1521d0b57db028168fdE2E97120017C` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,493 | 1.357931 | 72831979 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 299,928 | 6,080.330893 | 72831979 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 292,745 | 3,123,555.249031 | 72831979 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/AERO | 10000 | 289,505 | 3,716.142195 | 72831979 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 28749 ; routes examinées : 344470518 ; candidats optimisés : 309181 ; net attendu > 0 : 0 ; dernier cycle 1231.7 ms
- Rejets (moteur) : {'spread_below_threshold': 335676541, 'liquidity_below_min': 5403523, 'negative_expected_net': 309181, 'borrow_bound_too_small': 29464, 'unquotable': 14410, 'cycle_budget_exhausted': 9190}
- Enregistrements de la session : 55531 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 55531} ; motifs de rejet : {'negative_expected_net': 55531}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 72817828 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 1.572857 USDC | 0.000389 USDC | 0.000000 USDC | 0.000587 USDC | -0.0002 | -1.26 |
| 72817828 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.001088 WETH | 0.000000 WETH | 0.000000 WETH | 0.000000 WETH | -0.0002 | -1.18 |
| 72817828 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 1.488120 USDC | 0.000303 USDC | 0.000000 USDC | 0.000587 USDC | -0.0003 | -1.91 |
| 72817828 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.000902 WETH | 0.000000 WETH | 0.000000 WETH | 0.000000 WETH | -0.0003 | -2.04 |
| 72817828 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 1.282379 USDC | 0.000251 USDC | 0.000000 USDC | 0.000587 USDC | -0.0003 | -2.62 |
| 72817828 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.000902 WETH | 0.000000 WETH | 0.000000 WETH | 0.000000 WETH | -0.0003 | -2.42 |
| 72817828 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→cbBTC | 0.000032 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0004 | -3.12 |
| 72817828 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.001431 WETH | -0.000000 WETH | 0.000000 WETH | 0.000001 WETH | -0.0007 | -3.65 |
| 72817828 | USDC→[aerodrome_slipstream]→USDT→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 0.999999 USDC | -0.000023 USDC | 0.000000 USDC | 0.000786 USDC | -0.0007 | -8.09 |
| 72817828 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→USDT→[aerodrome_slipstream]→WETH | 0.000646 WETH | -0.000000 WETH | 0.000000 WETH | 0.000001 WETH | -0.0007 | -8.10 |

## Fiabilité et décision
- Observations ghost : 9361 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
