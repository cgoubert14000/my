# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-09T07:51:48+00:00 ; durée 33.39 min ; blocs 68051614 → 68061613 (1895 vus)

## Connexion
- Requêtes RPC : 19875 ; erreurs : 0 ; latence p50/p95 : 386.2/1,455.3 ms
- Rafraîchissements d'état : 1895 ; âge des données au dernier bloc : 10.19 s ; changements de frais LP observés (pools à frais dynamiques) : 1172
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 7006 ; cycles déclenchés par événement : 1421 ; avance médiane sur le rafraîchissement multicall : 320 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,436.75 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 229 jetons, 10658 routes
- Par DEX : uniswap_v3 111, aerodrome 152, aerodrome_slipstream 80, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 132 (rejetés 2) → 537 jetons ; pools candidats 3511 (énumérés 231, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1431.707464, 'cbBTC': 47982.773042, 'AERO': 0.312074}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,397,173 | 1,436.745629 | 68061645 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,628,520 | 0.029804 | 68061645 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,339,238 | 0.029757 | 68061645 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,176,548 | 62.255568 | 68061645 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,474,702 | 0.000021 | 68061645 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,064,305 | 1,438.320887 | 68061645 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,947,918 | 0.029801 | 68061645 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,536,096 | 0.999163 | 68061645 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,467,475 | 1,438.057464 | 68061645 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,311,877 | 3.206393 | 68061645 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,169,645 | 41,024.538253 | 68061645 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 123 | 1,819,210 | 1,437.892753 | 68061645 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,599,766 | 0.000021 | 68061645 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,549 | 0.856896 | 68061645 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,339,057 | 1,165,818.879168 | 68061645 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,337,959 | 0.029761 | 68061645 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,141,116 | 13.450577 | 68061645 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,076,378 | 0.000000 | 68061645 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,060,642 | 62.564191 | 68061645 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,051,104 | 0.043328 | 68061645 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 1,045,301 | 0.000021 | 68061645 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v2 | WETH/USDC | 3000 | 1,034,553 | 1,437.102961 | 68061645 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,033,463 | 90.980725 | 68061645 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 915,185 | 0.005706 | 68061645 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 867,599 | 436.400476 | 68061645 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 821,240 | 14,613.269709 | 68061645 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 760,890 | 4,614.184230 | 68061645 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 741,189 | 32,250,784.946476 | 68061645 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 712,536 | 0.013546 | 68061645 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 708,042 | 0.000021 | 68061645 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 677,461 | 511,807.663513 | 68061645 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 668,986 | 21,051,214.879054 | 68061645 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | DRB/WETH | 10000 | 660,793 | 0.000000 | 68061645 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome | USDC/NOCK | 3000 | 660,001 | 80.016971 | 68061645 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 643,446 | 0.107935 | 68061645 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 639,868 | 0.037006 | 68061645 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 629,585 | 0.001642 | 68061645 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome_slipstream | USDC/SAPIEN | 4520 | 602,891 | 32.044322 | 68061645 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 492,312 | 1,163.735905 | 68061645 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 485,443 | 0.801173 | 68061645 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 473,644 | 4,427,365.966885 | 68061645 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 466,840 | 0.268468 | 68061645 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 456,181 | 1,441.583090 | 68061645 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 445,079 | 0.024779 | 68061645 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 435,916 | 1.001869 | 68061645 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | WETH/BRETT | 4046 | 426,910 | 514,807.930848 | 68061645 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 426,891 | 1,438.335177 | 68061645 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 410,625 | 4,603.180630 | 68061645 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 356,960 | 371.060039 | 68061645 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 352,971 | 1.864343 | 68061645 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 325,217 | 0.000006 | 68061645 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | USDC/MAI (stable) | 3000 | 317,278 | 1.340021 | 68061645 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 312,537 | 0.040617 | 68061645 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 310,731 | 1.001941 | 68061645 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 298,792 | 5,655.726244 | 68061645 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 2733 | 283,555 | 62.263590 | 68061645 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/DEGEN | 3000 | 280,072 | 2,917,088.889857 | 68061645 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 256,991 | 31.216021 | 68061645 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,765 | 0.700567 | 68061645 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,445 | 0.002813 | 68061645 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 3315 ; routes examinées : 35331270 ; candidats optimisés : 40634 ; net attendu > 0 : 0 ; dernier cycle 2438.5 ms
- Rejets (moteur) : {'spread_below_threshold': 34434727, 'liquidity_below_min': 473104, 'negative_expected_net': 40634, 'borrow_bound_too_small': 3643, 'cycle_budget_exhausted': 360}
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
