# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-20T22:27:25+00:00 ; durée 314.63 min ; blocs 72981923 → 73076302 (15712 vus)

## Connexion
- Requêtes RPC : 165871 ; erreurs : 28 ; latence p50/p95 : 636.7/1,839.6 ms
- Rafraîchissements d'état : 15712 ; âge des données au dernier bloc : 8.84 s ; changements de frais LP observés (pools à frais dynamiques) : 7540
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 20001 ; cycles déclenchés par événement : 7552 ; avance médiane sur le rafraîchissement multicall : 450 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,535.80 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 388 pools, 226 jetons, 12198 routes
- Par DEX : uniswap_v3 117, aerodrome 150, aerodrome_slipstream 84, pancakeswap_v3 27, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 128 (rejetés 2) → 533 jetons ; pools candidats 3497 (énumérés 231, par paires 0), mesurés 391, sous le plancher de 10000.0 $ : 3 → gardés 388 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1543.333687, 'cbBTC': 46766.536829, 'AERO': 0.414939}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 70,276,353 | 1,535.797504 | 73076330 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,277,893 | 0.033146 | 73076330 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,376,642 | 48.963394 | 73076330 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,554,946 | 0.033116 | 73076330 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,725,145 | 1,537.042452 | 73076330 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,405,304 | 0.000022 | 73076330 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,715,220 | 0.033139 | 73076330 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,661,981 | 1,536.921239 | 73076330 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,508,227 | 2.443325 | 73076330 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,434,475 | 1.000003 | 73076330 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,217,093 | 44,889.352290 | 73076330 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 131 | 1,818,095 | 1,536.878884 | 73076330 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,706,798 | 0.000022 | 73076330 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,364,541 | 1,282,808.931286 | 73076330 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,306 | 0.869326 | 73076330 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,318,921 | 48.905769 | 73076330 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,287,022 | 0.033111 | 73076330 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,269,422 | 0.031955 | 73076330 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,070,429 | 1,536.020971 | 73076330 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,053,625 | 87.532115 | 73076330 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,019,704 | 18.046036 | 73076330 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,008,874 | 0.000000 | 73076330 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 962,261 | 0.005518 | 73076330 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 424 | 941,719 | 0.000022 | 73076330 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 911,199 | 476.069087 | 73076330 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 861,141 | 3,754.936957 | 73076330 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 826,868 | 0.000000 | 73076330 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 804,622 | 31,317,173.421747 | 73076330 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 798,367 | 14,358.770629 | 73076330 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 706,065 | 27.048625 | 73076330 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/BRETT | 10000 | 689,363 | 590,681.033961 | 73076330 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 675,905 | 0.000022 | 73076330 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 646,284 | 0.011680 | 73076330 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 643,081 | 24,278,717.226147 | 73076330 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 637,577 | 0.105506 | 73076330 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/MORPHO | 3000 | 635,056 | 897.497631 | 73076330 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 622,605 | 89.918205 | 73076330 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 621,218 | 0.035231 | 73076330 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 613,793 | 0.001689 | 73076330 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 581,192 | 0.000003 | 73076330 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 550,015 | 0.368375 | 73076330 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 541,852 | 1.000859 | 73076330 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 519,778 | 0.798482 | 73076330 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 509,151 | 4,391,606.361395 | 73076330 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 471,085 | 3,730.872391 | 73076330 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 458,945 | 0.025784 | 73076330 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 426,379 | 1,537.305390 | 73076330 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 424,896 | 594,353.276180 | 73076330 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 382,690 | 345.053632 | 73076330 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | WETH/USDC | 3000 | 373,218 | 1,541.433297 | 73076330 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/USDT | 11 | 372,685 | 1.000804 | 73076330 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 356,372 | 0.000009 | 73076330 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 314,340 | 2.306846 | 73076330 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 313,152 | 0.040777 | 73076330 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/MORPHO | 10000 | 311,921 | 0.581951 | 73076330 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,493 | 1.357931 | 73076330 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 295,627 | 6,158.369839 | 73076330 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 290,226 | 3,127,314.496766 | 73076330 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/AERO | 10000 | 283,091 | 3,733.862510 | 73076330 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |
| uniswap_v3 | EURC/USDC | 500 | 267,611 | 1.066919 | 73076330 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |

## Recherche d'opportunités
- Cycles : 23263 ; routes examinées : 283762074 ; candidats optimisés : 161422 ; net attendu > 0 : 25 ; dernier cycle 420.4 ms
- Rejets (moteur) : {'spread_below_threshold': 276168425, 'liquidity_below_min': 4349639, 'borrow_bound_too_small': 540330, 'negative_expected_net': 161397, 'cycle_budget_exhausted': 154}
- Enregistrements de la session : 40836 ; net attendu > 0 : 25 ; simulés (eth_call de la vraie tx) : 3 (ok 3, échec 0) ; étiquettes ghost N+1 : 0/3 positives
- Décisions : {'REJECTED': 40836} ; motifs de rejet : {'below_safety_margin': 19, 'negative_expected_net': 40811, 'p_lower_below_threshold': 25, 'stale_data': 17}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 73041421 | WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.016393 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0046 €) | — | 1.98 | 0.296 (n=1784) | REJECTED | below_safety_margin(3240843478572<3278563908225), stale_data(4486ms>4000.0), p_lower_below_threshold(0.30<0.75) |
| 73041421 | WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.016393 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0046 €) | — | 1.98 | 0.296 (n=1784) | REJECTED | below_safety_margin(3240843478572<3278563908225), stale_data(5271ms>4000.0), p_lower_below_threshold(0.30<0.75) |
| 73041421 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC | 25.103400 USDC | 0.009945 USDC | 0.000000 USDC | 0.004939 USDC | 0.005006 USDC (0.0046 €) | — | 1.99 | 0.296 (n=1784) | REJECTED | below_safety_margin(5006<5020), stale_data(4479ms>4000.0), p_lower_below_threshold(0.30<0.75) |
| 73041421 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC | 25.103400 USDC | 0.009945 USDC | 0.000000 USDC | 0.004939 USDC | 0.005006 USDC (0.0046 €) | — | 1.99 | 0.296 (n=1784) | REJECTED | below_safety_margin(5006<5020), stale_data(5263ms>4000.0), p_lower_below_threshold(0.30<0.75) |
| 73041421 | WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.014873 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0035 €) | — | 1.63 | 0.374 (n=692) | REJECTED | below_safety_margin(2425777341687<2974669387439), stale_data(4508ms>4000.0), p_lower_below_threshold(0.37<0.75) |
| 73041421 | WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.014873 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0035 €) | — | 1.63 | 0.374 (n=692) | REJECTED | below_safety_margin(2425777341687<2974669387439), stale_data(5292ms>4000.0), p_lower_below_threshold(0.37<0.75) |
| 73041421 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC | 23.226889 USDC | 0.008685 USDC | 0.000000 USDC | 0.004939 USDC | 0.003746 USDC (0.0034 €) | — | 1.61 | 0.374 (n=692) | REJECTED | below_safety_margin(3746<4645), stale_data(4501ms>4000.0), p_lower_below_threshold(0.37<0.75) |
| 73041421 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDbC→[aerodrome_slipstream]→USDC | 23.226889 USDC | 0.008685 USDC | 0.000000 USDC | 0.004939 USDC | 0.003746 USDC (0.0034 €) | — | 1.61 | 0.374 (n=692) | REJECTED | below_safety_margin(3746<4645), stale_data(5285ms>4000.0), p_lower_below_threshold(0.37<0.75) |
| 73067951 | USDC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 10.894728 USDC | 0.006462 USDC | 0.000000 USDC | 0.003446 USDC | 0.003016 USDC (0.0028 €) | — | 2.77 | 0.105 (n=137) | REJECTED | stale_data(4717ms>4000.0), p_lower_below_threshold(0.10<0.75) |
| 73067951 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.007165 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000002 WETH (0.0028 €) | 0.000002 WETH | 2.73 | 0.105 (n=137) | REJECTED | stale_data(4713ms>4000.0), p_lower_below_threshold(0.10<0.75) |
| 73067951 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 10.911600 USDC | 0.006370 USDC | 0.000000 USDC | 0.003446 USDC | 0.002924 USDC (0.0027 €) | — | 2.68 | 0.129 (n=412) | REJECTED | stale_data(4724ms>4000.0), p_lower_below_threshold(0.13<0.75) |
| 73067951 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.007189 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000002 WETH (0.0027 €) | 0.000002 WETH | 2.64 | 0.129 (n=412) | REJECTED | stale_data(4721ms>4000.0), p_lower_below_threshold(0.13<0.75) |
| 73067951 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 10.730945 USDC | 0.006275 USDC | 0.000000 USDC | 0.003446 USDC | 0.002829 USDC (0.0026 €) | — | 2.64 | 0.105 (n=137) | REJECTED | stale_data(4732ms>4000.0), p_lower_below_threshold(0.10<0.75) |
| 73067951 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.007060 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000002 WETH (0.0026 €) | 0.000002 WETH | 2.60 | 0.105 (n=137) | REJECTED | stale_data(4728ms>4000.0), p_lower_below_threshold(0.10<0.75) |
| 73022150 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 29.149764 USDC | 0.005234 USDC | 0.000000 USDC | 0.003274 USDC | 0.001960 USDC (0.0018 €) | — | 0.67 | 0.258 (n=37) | REJECTED | below_safety_margin(1960<5829), p_lower_below_threshold(0.26<0.75) |
| 73022151 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 29.149764 USDC | 0.005234 USDC | 0.000000 USDC | 0.003274 USDC | 0.001960 USDC (0.0018 €) | — | 0.67 | 0.258 (n=37) | REJECTED | below_safety_margin(1960<5829), p_lower_below_threshold(0.26<0.75) |
| 73022150 | WETH→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.018953 WETH | 0.000003 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0018 €) | — | 0.67 | 0.258 (n=37) | REJECTED | below_safety_margin(1262822893071<3790674299155), p_lower_below_threshold(0.26<0.75) |
| 73022151 | WETH→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.018953 WETH | 0.000003 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0018 €) | — | 0.67 | 0.258 (n=37) | REJECTED | below_safety_margin(1262822893071<3790674299155), p_lower_below_threshold(0.26<0.75) |
| 73067951 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.000229 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0013 €) | — | 1.31 | 0.296 (n=1784) | REJECTED | below_safety_margin(3<4), stale_data(4748ms>4000.0), p_lower_below_threshold(0.30<0.75) |
| 73061611 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→cbBTC | 0.000451 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0013 €) | — | 0.67 | 0.296 (n=1784) | REJECTED | below_safety_margin(3<9), p_lower_below_threshold(0.30<0.75) |
| 73061611 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→cbBTC | 0.000451 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0013 €) | — | 0.67 | 0.296 (n=1784) | REJECTED | below_safety_margin(3<9), p_lower_below_threshold(0.30<0.75) |
| 73061611 | WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.014908 WETH | 0.000005 WETH | 0.000000 WETH | 0.000004 WETH | 0.000001 WETH (0.0012 €) | — | 0.57 | 0.296 (n=1784) | REJECTED | below_safety_margin(842831290113<2981674728197), p_lower_below_threshold(0.30<0.75) |
| 73061611 | WETH→[pancakeswap_v3]→AERO→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.014908 WETH | 0.000005 WETH | 0.000000 WETH | 0.000004 WETH | 0.000001 WETH (0.0012 €) | — | 0.57 | 0.296 (n=1784) | REJECTED | below_safety_margin(842831290113<2981674728197), p_lower_below_threshold(0.30<0.75) |
| 73067951 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.005647 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0009 €) | — | 1.19 | 0.296 (n=1784) | REJECTED | below_safety_margin(671653922751<1129427802819), stale_data(4743ms>4000.0), p_lower_below_threshold(0.30<0.75) |
| 73067951 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 10.941125 USDC | 0.005577 USDC | 0.000000 USDC | 0.004611 USDC | 0.000966 USDC (0.0009 €) | — | 0.88 | 0.296 (n=1784) | REJECTED | below_safety_margin(966<2188), stale_data(4737ms>4000.0), p_lower_below_threshold(0.30<0.75) |

## Fiabilité et décision
- Observations ghost : 9369 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
