# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-04T11:46:21+00:00 ; durée 322.74 min ; blocs 65875188 → 65971993 (21278 vus)

## Connexion
- Requêtes RPC : 237797 ; erreurs : 25 ; latence p50/p95 : 118.6/948.3 ms
- Rafraîchissements d'état : 21278 ; âge des données au dernier bloc : 7.42 s ; changements de frais LP observés (pools à frais dynamiques) : 17623
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 872 ; cycles déclenchés par événement : 170 ; avance médiane sur le rafraîchissement multicall : 123 ms
- Gaz : base fee 0.005003 gwei ; prix ETH (pool le plus profond) : 1,564.70 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 394 pools, 236 jetons, 11364 routes
- Par DEX : uniswap_v3 115, aerodrome 161, aerodrome_slipstream 81, pancakeswap_v3 26, uniswap_v2 9, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 137 (rejetés 2) → 542 jetons ; pools candidats 3556 (énumérés 241, par paires 0), mesurés 396, sous le plancher de 10000.0 $ : 2 → gardés 394 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1555.12126, 'cbBTC': 51868.812559, 'AERO': 0.361643}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 98,657,003 | 1,564.699213 | 65971994 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 23,954,846 | 0.030659 | 65971994 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,662,237 | 0.030617 | 65971994 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,271,534 | 71.822232 | 65971994 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 5,377,882 | 1,566.680665 | 65971994 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,730,441 | 0.000020 | 65971994 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,631,250 | 0.030670 | 65971994 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,886,359 | 1,566.527404 | 65971994 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,689,956 | 0.997171 | 65971994 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,621,845 | 2.821151 | 65971994 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,214,158 | 46,723.922036 | 65971994 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| uniswap_v3 | USDC/cbBTC | 3000 | 2,058,334 | 0.000020 | 65971994 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/USDC | 115 | 2,004,480 | 1,566.585769 | 65971994 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,646,221 | 0.030611 | 65971994 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,465,180 | 0.849844 | 65971994 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,405,945 | 1,254,279.097139 | 65971994 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,204,363 | 11.815550 | 65971994 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,167,948 | 0.000000 | 65971994 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 448 | 1,157,562 | 0.000020 | 65971994 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | WETH/VVV | 10000 | 1,102,125 | 71.553346 | 65971994 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,048,498 | 88.390160 | 65971994 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 1,025,655 | 0.005817 | 65971994 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| uniswap_v3 | USDC/VVV | 3000 | 1,022,024 | 0.045833 | 65971994 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 948,643 | 0.000020 | 65971994 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 944,290 | 430.575322 | 65971994 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v2 | WETH/USDC | 3000 | 942,497 | 1,565.881559 | 65971994 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 879,785 | 14,029.688062 | 65971994 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 876,803 | 4,420.739087 | 65971994 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 821,173 | 31,042,000.446769 | 65971994 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 742,669 | 0.000000 | 65971994 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 730,932 | 525,709.323437 | 65971994 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 710,656 | 21,918,942.177998 | 65971994 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 696,312 | 88.378507 | 65971994 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/MORPHO | 3000 | 686,118 | 996.385270 | 65971994 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 682,694 | 0.001723 | 65971994 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 647,780 | 0.011790 | 65971994 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 631,359 | 0.036208 | 65971994 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 624,467 | 1,568.449947 | 65971994 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 578,743 | 33.052541 | 65971994 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 551,627 | 1,566.741604 | 65971994 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| pancakeswap_v3 | ELSA/USDC | 100 | 544,550 | 0.080618 | 65971994 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 529,727 | 0.802972 | 65971994 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 500,993 | 4,662,445.516268 | 65971994 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 465,997 | 4,387.123140 | 65971994 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4082 | 457,540 | 529,673.881277 | 65971994 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | FLOCK/USDC | 3000 | 453,556 | 0.025447 | 65971994 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/USDC | 10000 | 447,499 | 1,571.887136 | 65971994 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| uniswap_v2 | WETH/NPC | 3000 | 429,520 | 170,496.161495 | 65971994 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| uniswap_v3 | TIG/USDC | 10000 | 421,763 | 0.227116 | 65971994 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | WETH/cbZEC | 10000 | 378,075 | 1.712117 | 65971994 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | WETH/MORPHO | 3166 | 374,447 | 996.068238 | 65971994 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 356,538 | 0.000007 | 65971994 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/UNI | 10000 | 346,889 | 366.651883 | 65971994 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/USDC | 100 | 342,831 | 1,566.471629 | 65971994 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/MAI (stable) | 3000 | 339,694 | 1.455542 | 65971994 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 325,445 | 0.044041 | 65971994 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 319,209 | 5,877.282440 | 65971994 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 314,354 | 2,607,241.485730 | 65971994 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 306,346 | 131.481919 | 65971994 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome_slipstream | WETH/VVV | 2727 | 278,812 | 71.851845 | 65971994 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 21447 ; routes examinées : 189687888 ; candidats optimisés : 77389 ; net attendu > 0 : 0 ; dernier cycle 1412.5 ms
- Rejets (moteur) : {'spread_below_threshold': 185149012, 'liquidity_below_min': 2632095, 'negative_expected_net': 77389, 'borrow_bound_too_small': 16705, 'cycle_budget_exhausted': 8115, 'unquotable': 190}
- Enregistrements de la session : 1819 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 1819} ; motifs de rejet : {'negative_expected_net': 1819}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 65883808 | cbBTC→[aerodrome]→tBTC→[pancakeswap_v3]→cbBTC | 0.000019 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0010 | -10.34 |
| 65966275 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→cbXRP→[pancakeswap_v3]→WETH | 0.016557 WETH | 0.000002 WETH | 0.000000 WETH | 0.000003 WETH | -0.0013 | -0.53 |
| 65966275 | cbBTC→[pancakeswap_v3]→cbXRP→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000446 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0014 | -0.67 |
| 65879617 | cbBTC→[aerodrome]→tBTC→[pancakeswap_v3]→cbBTC | 0.000019 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0014 | -15.70 |
| 65879617 | cbBTC→[aerodrome]→tBTC→[aerodrome_slipstream]→cbBTC | 0.000019 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0014 | -15.70 |
| 65879617 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000019 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0019 | -20.93 |
| 65937457 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 9.661143 USDC | 0.001107 USDC | 0.000000 USDC | 0.003492 USDC | -0.0022 | -2.47 |
| 65937457 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000090 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0023 | -5.54 |
| 65937889 | USDC→[aerodrome_slipstream]→CARV→[aerodrome_slipstream]→USDC | 3.158634 USDC | 0.000621 USDC | 0.000000 USDC | 0.003491 USDC | -0.0026 | -9.09 |
| 65937908 | USDC→[aerodrome_slipstream]→CARV→[aerodrome_slipstream]→USDC | 3.158634 USDC | 0.000621 USDC | 0.000000 USDC | 0.003491 USDC | -0.0026 | -9.09 |

## Fiabilité et décision
- Observations ghost : 8820 ; taux observé 0.234 ; borne inférieure crédible (0.9) 0.229 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 22.9% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
