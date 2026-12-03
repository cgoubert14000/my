# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-03T14:49:31+00:00 ; durée 103.4 min ; blocs 65563939 → 65594948 (11103 vus)

## Connexion
- Requêtes RPC : 94502 ; erreurs : 112 ; latence p50/p95 : 96.4/840.9 ms
- Rafraîchissements d'état : 11103 ; âge des données au dernier bloc : 6.05 s ; changements de frais LP observés (pools à frais dynamiques) : 10101
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 39755 ; cycles déclenchés par événement : 6797 ; avance médiane sur le rafraîchissement multicall : 114 ms
- Gaz : base fee 0.016007 gwei ; prix ETH (pool le plus profond) : 1,555.82 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 393 pools, 237 jetons, 11430 routes
- Par DEX : uniswap_v3 116, aerodrome 160, aerodrome_slipstream 82, pancakeswap_v3 25, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 138 (rejetés 2) → 543 jetons ; pools candidats 3563 (énumérés 241, par paires 0), mesurés 395, sous le plancher de 10000.0 $ : 2 → gardés 393 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1522.391032, 'cbBTC': 51758.765252, 'AERO': 0.356654}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 96,825,967 | 1,555.819065 | 65594949 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 25,134,721 | 0.029715 | 65594949 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,630,584 | 0.029689 | 65594949 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,311,543 | 70.131836 | 65594949 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 5,427,070 | 1,554.099598 | 65594949 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,518,727 | 0.000019 | 65594949 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,754,328 | 0.029719 | 65594949 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,961,892 | 2.705904 | 65594949 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,899,800 | 1,552.553639 | 65594949 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,758,704 | 0.997346 | 65594949 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| uniswap_v3 | USDC/cbBTC | 3000 | 2,658,962 | 0.000019 | 65594949 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/KTA | 3000 | 2,154,976 | 48,767.254966 | 65594949 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 603 | 1,998,422 | 1,554.041339 | 65594949 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2590 | 1,633,909 | 0.029698 | 65594949 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,460,410 | 0.849953 | 65594949 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,404,086 | 1,243,369.374051 | 65594949 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,174,491 | 12.534867 | 65594949 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,157,899 | 0.000019 | 65594949 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,154,053 | 0.000000 | 65594949 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 1,065,923 | 0.006200 | 65594949 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome | USDC/SEND | 3000 | 1,050,364 | 88.076452 | 65594949 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | WETH/VVV | 10000 | 1,042,893 | 70.404109 | 65594949 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,036,640 | 0.045005 | 65594949 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 974,084 | 0.000019 | 65594949 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 940,965 | 425.015588 | 65594949 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v2 | WETH/USDC | 3000 | 939,473 | 1,556.423694 | 65594949 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 895,473 | 14,307.582813 | 65594949 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 866,323 | 4,203.003322 | 65594949 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 819,541 | 31,051,031.713236 | 65594949 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | WETH/BRETT | 10000 | 746,354 | 488,656.844141 | 65594949 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 740,901 | 0.000000 | 65594949 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 717,817 | 21,323,897.180312 | 65594949 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 711,626 | 84.615786 | 65594949 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 686,407 | 0.001655 | 65594949 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 683,998 | 976.250094 | 65594949 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | XDP/USDC | 100 | 656,609 | 0.012238 | 65594949 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 626,766 | 0.035782 | 65594949 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 622,739 | 1,556.170564 | 65594949 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/SAPIEN | 4715 | 597,372 | 31.712414 | 65594949 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | ELSA/USDC | 100 | 583,456 | 0.090459 | 65594949 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | WETH/USDC | 500 | 566,179 | 1,554.055042 | 65594949 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/wstETH | 3000 | 527,275 | 0.801286 | 65594949 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 507,834 | 4,485,520.853816 | 65594949 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 474,726 | 4,216.762364 | 65594949 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 472,523 | 0.027023 | 65594949 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4202 | 472,042 | 486,557.097045 | 65594949 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/USDC | 10000 | 440,635 | 1,567.042995 | 65594949 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| uniswap_v3 | TIG/USDC | 10000 | 434,818 | 0.242350 | 65594949 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/NPC | 3000 | 430,722 | 167,508.470439 | 65594949 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| aerodrome_slipstream | WETH/MORPHO | 3193 | 371,558 | 976.473683 | 65594949 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 368,710 | 0.000007 | 65594949 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/UNI | 10000 | 357,351 | 345.304586 | 65594949 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 352,133 | 1.831886 | 65594949 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/USDC | 100 | 343,803 | 1,553.450364 | 65594949 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | AWE/USDC | 3000 | 330,736 | 0.045485 | 65594949 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 320,568 | 1.603151 | 65594949 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 315,088 | 5,963.750386 | 65594949 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 313,497 | 2,591,829.363174 | 65594949 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 307,036 | 130.985561 | 65594949 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| uniswap_v3 | USDC/USDT | 100 | 300,441 | 1.002115 | 65594949 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |

## Recherche d'opportunités
- Cycles : 17899 ; routes examinées : 204585570 ; candidats optimisés : 23365 ; net attendu > 0 : 32 ; dernier cycle 2387.2 ms
- Rejets (moteur) : {'spread_below_threshold': 199506902, 'liquidity_below_min': 2585051, 'negative_expected_net': 23333, 'borrow_bound_too_small': 17899, 'cycle_budget_exhausted': 5008, 'unquotable': 2471}
- Enregistrements de la session : 73 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 73} ; motifs de rejet : {'negative_expected_net': 73}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 65588182 | WETH→[aerodrome_slipstream]→cbBTC→[aerodrome]→tBTC→[aerodrome]→WETH | 0.000639 WETH | -0.000000 WETH | 0.000000 WETH | 0.000001 WETH | -0.0020 | -21.58 |
| 65580860 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000019 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0039 | -42.11 |
| 65581036 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000019 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0039 | -42.22 |
| 65581216 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000019 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0039 | -42.22 |
| 65588839 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000019 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0039 | -42.24 |
| 65581580 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000019 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0039 | -42.28 |
| 65588113 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000019 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0039 | -42.31 |
| 65588020 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000019 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0039 | -42.31 |
| 65582633 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000019 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0039 | -42.44 |
| 65580980 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000019 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0044 | -47.49 |

## Fiabilité et décision
- Observations ghost : 8789 ; taux observé 0.233 ; borne inférieure crédible (0.9) 0.227 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 22.7% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
