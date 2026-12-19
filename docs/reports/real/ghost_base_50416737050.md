# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-19T04:25:45+00:00 ; durée 231.44 min ; blocs 72250383 → 72319825 (13954 vus)

## Connexion
- Requêtes RPC : 118321 ; erreurs : 95 ; latence p50/p95 : 403.9/1,414.9 ms
- Rafraîchissements d'état : 13954 ; âge des données au dernier bloc : 5.64 s ; changements de frais LP observés (pools à frais dynamiques) : 8794
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 94 ; cycles déclenchés par événement : 9 ; avance médiane sur le rafraîchissement multicall : — ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,558.73 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 226 jetons, 11722 routes
- Par DEX : uniswap_v3 117, aerodrome 149, aerodrome_slipstream 82, pancakeswap_v3 27, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 129 (rejetés 2) → 534 jetons ; pools candidats 3508 (énumérés 229, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1527.838013, 'cbBTC': 45959.893037, 'AERO': 0.376134}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 70,997,857 | 1,558.729899 | 72319825 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,914,296 | 0.033129 | 72319825 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,079,191 | 54.769640 | 72319825 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,663,358 | 0.033204 | 72319825 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,727,143 | 1,554.960733 | 72319825 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,384,432 | 0.000021 | 72319825 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,969,210 | 0.033132 | 72319825 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,707,674 | 1,555.230550 | 72319825 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,474,426 | 1.000000 | 72319825 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,468,605 | 2.608139 | 72319825 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,337,181 | 41,611.838509 | 72319825 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 193 | 1,885,358 | 1,555.049695 | 72319825 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,703,144 | 0.000021 | 72319825 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,398,676 | 1,257,692.858388 | 72319825 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| uniswap_v3 | WETH/VVV | 10000 | 1,340,479 | 54.841890 | 72319825 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,315,254 | 0.033188 | 72319825 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,291,182 | 0.035031 | 72319825 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,092,543 | 0.000000 | 72319825 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,091,627 | 0.868066 | 72319825 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v2 | WETH/USDC | 3000 | 1,079,318 | 1,558.515212 | 72319825 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,055,100 | 87.287472 | 72319825 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,039,000 | 17.139371 | 72319825 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 520 | 1,002,395 | 0.000021 | 72319825 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 995,002 | 0.005694 | 72319825 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 927,049 | 470.814209 | 72319825 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 831,433 | 4,063.119375 | 72319825 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 813,904 | 14,210.856639 | 72319825 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| aerodrome_slipstream | USDC/SAPIEN | 4605 | 808,261 | 22.388365 | 72319825 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/doginme | 10000 | 806,330 | 32,470,687.017302 | 72319825 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 782,645 | 0.000000 | 72319825 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 708,172 | 569,883.482969 | 72319825 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 686,782 | 0.000021 | 72319825 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/TOSHI | 10000 | 658,076 | 23,925,046.028396 | 72319825 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 642,080 | 974.422642 | 72319825 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | ELSA/USDC | 100 | 639,678 | 0.106187 | 72319825 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | CRV/cbBTC | 3000 | 633,430 | 0.000003 | 72319825 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 620,501 | 0.001674 | 72319825 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 619,314 | 0.035061 | 72319825 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | USDC/NOCK | 3000 | 594,169 | 98.730688 | 72319825 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | XDP/USDC | 100 | 588,833 | 0.009735 | 72319825 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | USDC/USDT | 100 | 541,464 | 1.000750 | 72319825 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 527,740 | 0.797893 | 72319825 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 521,269 | 4,314,000.782825 | 72319825 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 517,927 | 0.328209 | 72319825 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 485,849 | 0.028033 | 72319825 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 459,413 | 4,045.395281 | 72319825 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 439,235 | 567,607.767591 | 72319825 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 434,347 | 1,554.942438 | 72319825 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 386,035 | 351.134286 | 72319825 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | WETH/USDC | 3000 | 376,781 | 1,559.771205 | 72319825 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/USDT | 11 | 372,629 | 1.000836 | 72319825 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 359,012 | 0.000008 | 72319825 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 351,067 | 2.280284 | 72319825 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 317,769 | 0.041988 | 72319825 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 302,665 | 6,052.051088 | 72319825 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,493 | 1.357931 | 72319825 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 289,912 | 3,091,939.670609 | 72319825 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8481 | 283,013 | 54.768134 | 72319825 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/AERO | 10000 | 267,347 | 4,045.591051 | 72319825 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |
| aerodrome | DOLA/USDC (stable) | 3000 | 264,121 | 0.756026 | 72319825 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 13962 ; routes examinées : 163662564 ; candidats optimisés : 48902 ; net attendu > 0 : 101 ; dernier cycle 614.7 ms
- Rejets (moteur) : {'spread_below_threshold': 159299549, 'liquidity_below_min': 2645403, 'negative_expected_net': 48801, 'borrow_bound_too_small': 18286, 'unquotable': 3892, 'cycle_budget_exhausted': 1292}
- Enregistrements de la session : 18907 ; net attendu > 0 : 93 ; simulés (eth_call de la vraie tx) : 5 (ok 5, échec 0) ; étiquettes ghost N+1 : 5/5 positives
- Décisions : {'REJECTED': 18907} ; motifs de rejet : {'below_safety_margin': 28, 'negative_expected_net': 18814, 'p_lower_below_threshold': 91, 'price_impact': 9, 'reliability_not_demonstrated': 2}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 72250512 | cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→cbBTC | 0.000615 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0690 €) | — | 26.33 | 0.059 (n=73) | REJECTED | p_lower_below_threshold(0.06<0.75) |
| 72250512 | WETH→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.018522 WETH | 0.000052 WETH | 0.000000 WETH | 0.000004 WETH | 0.000048 WETH (0.0689 €) | 0.000068 WETH | 25.97 | 0.059 (n=73) | REJECTED | p_lower_below_threshold(0.06<0.75) |
| 72250512 | cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.000615 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0682 €) | — | 26.02 | 0.109 (n=70) | REJECTED | p_lower_below_threshold(0.11<0.75) |
| 72250512 | WETH→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.020080 WETH | 0.000051 WETH | 0.000000 WETH | 0.000004 WETH | 0.000047 WETH (0.0677 €) | 0.000046 WETH | 23.54 | 0.109 (n=70) | REJECTED | p_lower_below_threshold(0.11<0.75) |
| 72250512 | cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.000615 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0635 €) | — | 24.22 | 0.109 (n=70) | REJECTED | p_lower_below_threshold(0.11<0.75) |
| 72250512 | WETH→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.018286 WETH | 0.000048 WETH | 0.000000 WETH | 0.000004 WETH | 0.000044 WETH (0.0633 €) | 0.000046 WETH | 24.16 | 0.109 (n=70) | REJECTED | p_lower_below_threshold(0.11<0.75) |
| 72250512 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.016267 WETH | 0.000046 WETH | 0.000000 WETH | 0.000004 WETH | 0.000042 WETH (0.0596 €) | — | 25.60 | 0.109 (n=70) | REJECTED | p_lower_below_threshold(0.11<0.75) |
| 72250512 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 25.183865 USDC | 0.070908 USDC | 0.000000 USDC | 0.006117 USDC | 0.064791 USDC (0.0596 €) | — | 25.73 | 0.109 (n=70) | REJECTED | p_lower_below_threshold(0.11<0.75) |
| 72250512 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.016150 WETH | 0.000045 WETH | 0.000000 WETH | 0.000004 WETH | 0.000041 WETH (0.0591 €) | — | 25.57 | 0.059 (n=73) | REJECTED | p_lower_below_threshold(0.06<0.75) |
| 72250512 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 25.134970 USDC | 0.070366 USDC | 0.000000 USDC | 0.006117 USDC | 0.064249 USDC (0.0591 €) | — | 25.56 | 0.059 (n=73) | REJECTED | p_lower_below_threshold(0.06<0.75) |
| 72250512 | WETH→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.017672 WETH | 0.000045 WETH | 0.000000 WETH | 0.000004 WETH | 0.000041 WETH (0.0581 €) | — | 22.96 | 0.059 (n=73) | REJECTED | p_lower_below_threshold(0.06<0.75) |
| 72250512 | cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[uniswap_v3]→cbBTC | 0.000565 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0579 €) | — | 24.06 | 0.059 (n=73) | REJECTED | p_lower_below_threshold(0.06<0.75) |
| 72250512 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.015903 WETH | 0.000044 WETH | 0.000000 WETH | 0.000004 WETH | 0.000040 WETH (0.0577 €) | — | 25.33 | 0.059 (n=73) | REJECTED | p_lower_below_threshold(0.06<0.75) |
| 72250512 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 24.659962 USDC | 0.068794 USDC | 0.000000 USDC | 0.006117 USDC | 0.062677 USDC (0.0577 €) | — | 25.42 | 0.059 (n=73) | REJECTED | p_lower_below_threshold(0.06<0.75) |
| 72250512 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.015840 WETH | 0.000044 WETH | 0.000000 WETH | 0.000004 WETH | 0.000040 WETH (0.0573 €) | — | 25.26 | 0.109 (n=70) | REJECTED | p_lower_below_threshold(0.11<0.75) |
| 72250512 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 24.581414 USDC | 0.068357 USDC | 0.000000 USDC | 0.006117 USDC | 0.062240 USDC (0.0573 €) | — | 25.32 | 0.109 (n=70) | REJECTED | p_lower_below_threshold(0.11<0.75) |
| 72250512 | WETH→[sushiswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.014665 WETH | 0.000039 WETH | 0.000000 WETH | 0.000004 WETH | 0.000035 WETH (0.0496 €) | — | 23.64 | 0.059 (n=73) | REJECTED | p_lower_below_threshold(0.06<0.75) |
| 72250512 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[sushiswap_v3]→USDC | 22.734808 USDC | 0.060014 USDC | 0.000000 USDC | 0.006117 USDC | 0.053897 USDC (0.0496 €) | — | 23.71 | 0.059 (n=73) | REJECTED | p_lower_below_threshold(0.06<0.75) |
| 72250512 | WETH→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.014621 WETH | 0.000031 WETH | 0.000000 WETH | 0.000004 WETH | 0.000027 WETH (0.0384 €) | — | 18.34 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 72250512 | cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[uniswap_v3]→cbBTC | 0.000527 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0383 €) | — | 17.06 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 72250512 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.013262 WETH | 0.000030 WETH | 0.000000 WETH | 0.000004 WETH | 0.000026 WETH (0.0379 €) | — | 19.96 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 72250512 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 20.550237 USDC | 0.047253 USDC | 0.000000 USDC | 0.006117 USDC | 0.041136 USDC (0.0378 €) | — | 20.02 | 0.059 (n=73) | REJECTED | p_lower_below_threshold(0.06<0.75) |
| 72250512 | WETH→[uniswap_v2]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.012394 WETH | 0.000027 WETH | 0.000000 WETH | 0.000004 WETH | 0.000023 WETH (0.0335 €) | — | 18.89 | — (n=0) | REJECTED | reliability_not_demonstrated |
| 72250512 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH→[uniswap_v2]→USDC | 19.247337 USDC | 0.041859 USDC | 0.000000 USDC | 0.005485 USDC | 0.036374 USDC (0.0335 €) | — | 18.90 | — (n=0) | REJECTED | reliability_not_demonstrated |
| 72250512 | WETH→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→WETH | 0.010363 WETH | 0.000014 WETH | 0.000000 WETH | 0.000004 WETH | 0.000010 WETH (0.0147 €) | — | 9.87 | 0.149 (n=180) | REJECTED | p_lower_below_threshold(0.15<0.75) |

## Fiabilité et décision
- Observations ghost : 9350 ; taux observé 0.250 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
