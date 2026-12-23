# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-23T16:48:02+00:00 ; durée 48.83 min ; blocs 74255861 → 74270515 (2084 vus)

## Connexion
- Requêtes RPC : 27572 ; erreurs : 160 ; latence p50/p95 : 772.0/1,457.0 ms
- Rafraîchissements d'état : 2085 ; âge des données au dernier bloc : 4.93 s ; changements de frais LP observés (pools à frais dynamiques) : 1256
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 2320 ; cycles déclenchés par événement : 852 ; avance médiane sur le rafraîchissement multicall : 249 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,500.96 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 376 pools, 220 jetons, 11220 routes
- Par DEX : uniswap_v3 116, aerodrome 146, aerodrome_slipstream 78, pancakeswap_v3 26, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 123 (rejetés 2) → 528 jetons ; pools candidats 3462 (énumérés 223, par paires 0), mesurés 378, sous le plancher de 10000.0 $ : 2 → gardés 376 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1495.936562, 'cbBTC': 46577.593279, 'AERO': 0.373052}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 70,663,830 | 1,500.961354 | 74270515 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,921,963 | 0.032147 | 74270515 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,113,671 | 50.288439 | 74270515 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,314,704 | 0.032149 | 74270515 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,731,551 | 1,503.075635 | 74270515 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,719,141 | 0.000021 | 74270515 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,667,259 | 1,503.796411 | 74270515 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,582,971 | 0.032159 | 74270515 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,453,135 | 1.000003 | 74270515 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,364,201 | 2.682290 | 74270515 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,163,325 | 45,033.831929 | 74270515 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 123 | 1,793,880 | 1,503.561995 | 74270515 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,699,424 | 0.000021 | 74270515 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,962 | 0.866648 | 74270515 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,305,566 | 50.292648 | 74270515 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,291,829 | 0.033281 | 74270515 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,276,571 | 0.032136 | 74270515 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,258,348 | 1,440,804.693097 | 74270515 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome | USDC/SEND | 3000 | 1,062,411 | 86.090280 | 74270515 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v2 | WETH/USDC | 3000 | 1,058,751 | 1,500.993838 | 74270515 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,043,365 | 16.950707 | 74270515 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 991,363 | 0.000000 | 74270515 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 954,884 | 0.000021 | 74270515 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 952,505 | 0.005652 | 74270515 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 891,435 | 465.551407 | 74270515 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | DRB/WETH | 10000 | 827,730 | 0.000000 | 74270515 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 821,743 | 27,930,333.783187 | 74270515 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | WETH/AERO | 3000 | 808,339 | 4,028.405049 | 74270515 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 802,461 | 14,471.967896 | 74270515 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4520 | 772,853 | 23.992941 | 74270515 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 678,749 | 0.000021 | 74270515 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 677,190 | 581,706.278224 | 74270515 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 672,184 | 0.012612 | 74270515 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 635,274 | 23,880,984.621502 | 74270515 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 634,811 | 0.036456 | 74270515 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | WETH/MORPHO | 3000 | 629,802 | 980.692046 | 74270515 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 611,814 | 0.001653 | 74270515 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome | USDC/NOCK | 3000 | 588,037 | 100.800731 | 74270515 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 569,627 | 0.085651 | 74270515 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | TIG/USDC | 10000 | 546,417 | 0.365875 | 74270515 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 525,132 | 0.000003 | 74270515 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | USDC/USDT | 100 | 515,584 | 1.001482 | 74270515 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 511,489 | 4,160,396.167134 | 74270515 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 508,152 | 0.797874 | 74270515 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | FLOCK/USDC | 3000 | 455,003 | 0.025430 | 74270515 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 443,343 | 4,010.066399 | 74270515 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4043 | 418,720 | 582,041.759605 | 74270515 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 412,576 | 1,503.288067 | 74270515 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 388,604 | 354.351141 | 74270515 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 11 | 386,380 | 1.001415 | 74270515 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 364,835 | 1,508.411237 | 74270515 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | WETH/cbZEC | 10000 | 349,834 | 2.153395 | 74270515 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 346,978 | 0.000008 | 74270515 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | EURC/USDC | 500 | 318,940 | 1.067317 | 74270515 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |
| aerodrome | AWE/USDC | 3000 | 317,755 | 0.041985 | 74270515 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 297,461 | 1.356523 | 74270515 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 283,676 | 3,143,388.267000 | 74270515 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | WETH/SPX | 10000 | 277,493 | 6,046.578384 | 74270515 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/REPPO | 3000 | 276,622 | 59.834393 | 74270515 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 273,057 | 0.032146 | 74270515 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 2936 ; routes examinées : 32941920 ; candidats optimisés : 18445 ; net attendu > 0 : 0 ; dernier cycle 539.0 ms
- Rejets (moteur) : {'spread_below_threshold': 31815901, 'liquidity_below_min': 688773, 'negative_expected_net': 18445, 'borrow_bound_too_small': 4097}
- Enregistrements de la session : 2478 ; net attendu > 0 : 0 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 2478} ; motifs de rejet : {'negative_expected_net': 2478}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

_Aucun candidat à net positif. Les 10 plus proches de la rentabilité (net attendu négatif) :_

| Bloc | Route | Montant | Brut | Frais flash | Gaz (dont L1) | Net attendu (€) | Marge (bps) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 74262543 | USDC→[uniswap_v3]→REPPO→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 7.140637 USDC | 0.001668 USDC | 0.000000 USDC | 0.004589 USDC | -0.0027 | -4.09 |
| 74262543 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→REPPO→[uniswap_v3]→WETH | 0.004808 WETH | 0.000001 WETH | 0.000000 WETH | 0.000003 WETH | -0.0027 | -4.06 |
| 74262620 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.002841 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -7.36 |
| 74262593 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.002841 WETH | 0.000000 WETH | 0.000000 WETH | 0.000002 WETH | -0.0029 | -7.38 |
| 74262543 | USDC→[uniswap_v3]→REPPO→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 6.666172 USDC | 0.001441 USDC | 0.000000 USDC | 0.004589 USDC | -0.0029 | -4.72 |
| 74262543 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→REPPO→[uniswap_v3]→WETH | 0.004534 WETH | 0.000001 WETH | 0.000000 WETH | 0.000003 WETH | -0.0029 | -4.64 |
| 74257404 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000021 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0030 | -32.62 |
| 74257404 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000033 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0030 | -21.31 |
| 74257405 | cbBTC→[aerodrome]→tBTC→[uniswap_v3]→cbBTC | 0.000021 cbBTC | -0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0030 | -32.62 |
| 74257405 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000033 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | -0.0030 | -21.31 |

## Fiabilité et décision
- Observations ghost : 9424 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.246 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.6% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
