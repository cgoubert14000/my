# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-20T22:42:50+00:00 ; durée 330.06 min ; blocs 72981923 → 73080927 (16390 vus)

## Connexion
- Requêtes RPC : 173436 ; erreurs : 28 ; latence p50/p95 : 625.7/1,774.4 ms
- Rafraîchissements d'état : 16390 ; âge des données au dernier bloc : 9.29 s ; changements de frais LP observés (pools à frais dynamiques) : 8409
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 22224 ; cycles déclenchés par événement : 7995 ; avance médiane sur le rafraîchissement multicall : 434 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,522.10 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 388 pools, 226 jetons, 12198 routes
- Par DEX : uniswap_v3 117, aerodrome 150, aerodrome_slipstream 84, pancakeswap_v3 27, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 128 (rejetés 2) → 533 jetons ; pools candidats 3497 (énumérés 231, par paires 0), mesurés 391, sous le plancher de 10000.0 $ : 3 → gardés 388 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1543.333687, 'cbBTC': 46766.536829, 'AERO': 0.414939}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,814,342 | 1,523.349409 | 73080956 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,107,562 | 0.033099 | 73080956 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,311,956 | 48.948706 | 73080956 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,504,314 | 0.033116 | 73080956 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,692,305 | 1,527.144855 | 73080956 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,370,250 | 0.000022 | 73080956 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,694,412 | 0.033115 | 73080956 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,642,006 | 1,527.756018 | 73080956 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,497,739 | 2.463887 | 73080956 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,416,506 | 1.000003 | 73080956 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,196,711 | 44,914.282090 | 73080956 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 309 | 1,803,401 | 1,527.427433 | 73080956 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,697,810 | 0.000022 | 73080956 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,306 | 0.869326 | 73080956 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,352,372 | 1,282,808.931286 | 73080956 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,307,194 | 48.910216 | 73080956 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,277,014 | 0.033111 | 73080956 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,264,936 | 0.032007 | 73080956 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,065,655 | 1,523.263763 | 73080956 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,053,625 | 87.532115 | 73080956 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,017,129 | 18.173635 | 73080956 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,000,394 | 0.000000 | 73080956 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | CLANKER/WETH | 10000 | 950,947 | 0.005499 | 73080956 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 935,497 | 0.000022 | 73080956 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 900,807 | 480.876649 | 73080956 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 853,743 | 3,752.580753 | 73080956 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | DRB/WETH | 10000 | 819,495 | 0.000000 | 73080956 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/doginme | 10000 | 797,447 | 31,317,143.100753 | 73080956 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 788,720 | 14,517.990759 | 73080956 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4670 | 684,516 | 28.213399 | 73080956 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/BRETT | 10000 | 681,870 | 594,199.947025 | 73080956 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 671,411 | 0.000022 | 73080956 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | XDP/USDC | 100 | 646,217 | 0.011677 | 73080956 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 637,346 | 24,287,032.531796 | 73080956 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 636,619 | 0.105199 | 73080956 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/MORPHO | 3000 | 629,620 | 894.882445 | 73080956 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/NOCK | 3000 | 622,391 | 89.979924 | 73080956 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | QUID/USDC | 100 | 618,783 | 0.035011 | 73080956 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 607,586 | 0.001680 | 73080956 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 561,269 | 0.000003 | 73080956 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | TIG/USDC | 10000 | 550,015 | 0.368375 | 73080956 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | USDC/USDT | 100 | 541,829 | 1.000964 | 73080956 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 515,143 | 0.798482 | 73080956 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 504,615 | 4,391,536.947357 | 73080956 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 467,019 | 3,730.872391 | 73080956 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 455,592 | 0.025511 | 73080956 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 423,021 | 1,527.182628 | 73080956 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4064 | 419,814 | 597,766.349377 | 73080956 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 378,295 | 347.223357 | 73080956 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | USDC/USDT | 8 | 372,654 | 1.000970 | 73080956 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome | WETH/USDC | 3000 | 371,549 | 1,526.463171 | 73080956 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 353,658 | 0.000009 | 73080956 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 312,079 | 0.040498 | 73080956 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/MORPHO | 10000 | 310,379 | 0.583696 | 73080956 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| uniswap_v3 | WETH/cbZEC | 10000 | 310,069 | 2.310930 | 73080956 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,493 | 1.357931 | 73080956 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 292,990 | 6,158.369839 | 73080956 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 288,374 | 3,112,125.119907 | 73080956 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | WETH/AERO | 10000 | 280,714 | 3,733.862510 | 73080956 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |
| uniswap_v3 | EURC/USDC | 500 | 267,624 | 1.066952 | 73080956 | `0x7279c08A36333e12c3Fc81747963264c100D66fB` |

## Recherche d'opportunités
- Cycles : 24384 ; routes examinées : 297436032 ; candidats optimisés : 168343 ; net attendu > 0 : 25 ; dernier cycle 420.4 ms
- Rejets (moteur) : {'spread_below_threshold': 289366789, 'liquidity_below_min': 4599285, 'borrow_bound_too_small': 566113, 'negative_expected_net': 168318, 'cycle_budget_exhausted': 154}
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
