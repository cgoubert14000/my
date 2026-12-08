# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-08T14:14:37+00:00 ; durée 18.17 min ; blocs 67739033 → 67744478 (2042 vus)

## Connexion
- Requêtes RPC : 16779 ; erreurs : 3 ; latence p50/p95 : 227.1/815.1 ms
- Rafraîchissements d'état : 2042 ; âge des données au dernier bloc : 6.12 s ; changements de frais LP observés (pools à frais dynamiques) : 887
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 4708 ; cycles déclenchés par événement : 1002 ; avance médiane sur le rafraîchissement multicall : 175 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,446.95 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 229 jetons, 11730 routes
- Par DEX : uniswap_v3 113, aerodrome 155, aerodrome_slipstream 80, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 133 (rejetés 2) → 538 jetons ; pools candidats 3519 (énumérés 234, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1446.950278, 'cbBTC': 47707.199391, 'AERO': 0.309565}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,697,325 | 1,446.948684 | 67744494 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,408,902 | 0.030400 | 67744494 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,694,961 | 0.030410 | 67744494 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,098,891 | 64.761119 | 67744494 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,330,938 | 0.000021 | 67744494 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,114,338 | 1,448.192855 | 67744494 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,958,728 | 0.030411 | 67744494 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,502,501 | 1.000001 | 67744494 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,481,649 | 1,448.222996 | 67744494 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,303,284 | 3.249793 | 67744494 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,183,376 | 41,087.571083 | 67744494 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 146 | 1,830,091 | 1,448.302109 | 67744494 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,572,208 | 0.000021 | 67744494 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,360,129 | 0.854680 | 67744494 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,356,624 | 1,152,010.012222 | 67744494 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,335,887 | 0.030396 | 67744494 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,154,548 | 13.079477 | 67744494 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,089,729 | 0.000000 | 67744494 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,075,971 | 64.309935 | 67744494 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v2 | WETH/USDC | 3000 | 1,038,030 | 1,446.826702 | 67744494 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,033,571 | 90.961764 | 67744494 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 472 | 1,032,581 | 0.000021 | 67744494 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/VVV | 3000 | 1,031,688 | 0.044798 | 67744494 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | CLANKER/WETH | 10000 | 925,225 | 0.005685 | 67744494 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 884,468 | 408.315446 | 67744494 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 838,527 | 13,443.238726 | 67744494 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 754,102 | 31,956,085.720531 | 67744494 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | WETH/AERO | 3000 | 752,487 | 4,701.252276 | 67744494 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 707,108 | 0.000021 | 67744494 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 706,100 | 0.013634 | 67744494 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 689,526 | 497,134.964942 | 67744494 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 687,081 | 0.000000 | 67744494 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 655,142 | 22,087,671.399340 | 67744494 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 636,413 | 86.058563 | 67744494 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 626,921 | 0.102691 | 67744494 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 623,536 | 0.001652 | 67744494 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 619,924 | 0.035141 | 67744494 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4720 | 607,500 | 31.546864 | 67744494 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 516,238 | 1,095.228422 | 67744494 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 488,890 | 0.801173 | 67744494 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 473,636 | 0.276408 | 67744494 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 466,998 | 4,618,054.065825 | 67744494 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 457,836 | 1,450.854978 | 67744494 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 447,983 | 0.024933 | 67744494 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4046 | 436,446 | 500,580.269145 | 67744494 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 428,858 | 1,448.080619 | 67744494 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 409,323 | 4,668.370836 | 67744494 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 362,260 | 367.151140 | 67744494 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 348,157 | 1.930398 | 67744494 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,686 | 1.349301 | 67744494 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 320,795 | 0.000006 | 67744494 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 319,956 | 1.002297 | 67744494 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 315,871 | 0.041488 | 67744494 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 303,264 | 5,568.384766 | 67744494 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 290,304 | 2,757,621.334624 | 67744494 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2709 | 275,704 | 64.785313 | 67744494 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,605 | 31.310120 | 67744494 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,930 | 0.002847 | 67744494 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67744494 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 235,170 | 0.030398 | 67744494 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 3043 ; routes examinées : 35694390 ; candidats optimisés : 30191 ; net attendu > 0 : 0 ; dernier cycle 1508.0 ms
- Rejets (moteur) : {'spread_below_threshold': 34900288, 'liquidity_below_min': 514630, 'negative_expected_net': 30191, 'borrow_bound_too_small': 3058, 'cycle_budget_exhausted': 390}
- Enregistrements de la session : 2110 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 2110} ; motifs de rejet : {'negative_expected_net': 2110}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 67742773 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000031 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0026 | -19.14 |
| 67742770 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000031 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0026 | -19.14 |
| 67742771 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000031 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0026 | -19.14 |
| 67742772 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000031 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0026 | -19.14 |
| 67742773 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000031 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0026 | -19.14 |
| 67742774 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000031 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0026 | -19.14 |
| 67742786 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000031 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0026 | -19.14 |
| 67742786 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000031 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0026 | -19.14 |
| 67742787 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000031 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0026 | -19.14 |
| 67742787 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000031 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0026 | -19.14 |

## Fiabilité et décision
- Observations ghost : 9194 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
