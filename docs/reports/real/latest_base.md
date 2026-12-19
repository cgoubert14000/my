# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-19T00:58:38+00:00 ; durée 24.32 min ; blocs 72250383 → 72257681 (1595 vus)

## Connexion
- Requêtes RPC : 14728 ; erreurs : 95 ; latence p50/p95 : 288.3/1,190.9 ms
- Rafraîchissements d'état : 1595 ; âge des données au dernier bloc : 7.64 s ; changements de frais LP observés (pools à frais dynamiques) : 1367
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 94 ; cycles déclenchés par événement : 9 ; avance médiane sur le rafraîchissement multicall : — ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,542.81 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 385 pools, 226 jetons, 11722 routes
- Par DEX : uniswap_v3 117, aerodrome 149, aerodrome_slipstream 82, pancakeswap_v3 27, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 129 (rejetés 2) → 534 jetons ; pools candidats 3508 (énumérés 229, par paires 0), mesurés 387, sous le plancher de 10000.0 $ : 2 → gardés 385 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'DAI': 1.0, 'USDC': 1.0, 'WETH': 1527.838013, 'cbBTC': 45959.893037, 'AERO': 0.376134}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 70,583,402 | 1,542.811334 | 72257703 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,585,025 | 0.033395 | 72257703 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,048,369 | 54.126763 | 72257703 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,562,428 | 0.033474 | 72257703 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,683,920 | 1,540.726912 | 72257703 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,340,078 | 0.000022 | 72257703 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,923,296 | 0.033383 | 72257703 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,616,603 | 1,540.570457 | 72257703 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,454,900 | 2.637631 | 72257703 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,429,902 | 0.999946 | 72257703 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,312,799 | 41,630.154255 | 72257703 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 169 | 1,867,667 | 1,540.835551 | 72257703 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,668,872 | 0.000022 | 72257703 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,389,732 | 1,248,042.176786 | 72257703 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,918 | 0.868578 | 72257703 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | WETH/VVV | 10000 | 1,330,333 | 53.990396 | 72257703 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,295,559 | 0.033458 | 72257703 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | USDC/VVV | 3000 | 1,291,433 | 0.034893 | 72257703 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,078,285 | 0.000000 | 72257703 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,073,744 | 1,543.000283 | 72257703 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,055,238 | 87.264719 | 72257703 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,041,049 | 17.059530 | 72257703 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 436 | 986,896 | 0.000022 | 72257703 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 980,053 | 0.005616 | 72257703 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 917,965 | 469.923984 | 72257703 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 822,397 | 4,065.304224 | 72257703 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | USDC/SAPIEN | 4525 | 807,902 | 22.401165 | 72257703 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 802,307 | 14,058.708671 | 72257703 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 798,205 | 32,456,814.065179 | 72257703 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 777,093 | 0.000000 | 72257703 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 696,077 | 581,735.969273 | 72257703 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 677,228 | 0.000022 | 72257703 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/TOSHI | 10000 | 655,285 | 23,765,620.778011 | 72257703 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 641,689 | 0.106834 | 72257703 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/MORPHO | 3000 | 637,919 | 994.594769 | 72257703 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | QUID/USDC | 100 | 618,688 | 0.035005 | 72257703 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 610,892 | 0.001683 | 72257703 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | CRV/cbBTC | 3000 | 602,881 | 0.000003 | 72257703 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | USDC/NOCK | 3000 | 597,405 | 97.664067 | 72257703 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | XDP/USDC | 100 | 584,465 | 0.009597 | 72257703 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | USDC/USDT | 100 | 523,272 | 1.000576 | 72257703 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 522,349 | 0.797893 | 72257703 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 521,781 | 4,218,333.453957 | 72257703 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 517,578 | 0.327784 | 72257703 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 487,608 | 0.028184 | 72257703 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 454,497 | 4,074.055416 | 72257703 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| pancakeswap_v3 | WETH/USDC | 500 | 430,555 | 1,540.819338 | 72257703 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4040 | 430,065 | 581,870.019045 | 72257703 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/UNI | 10000 | 385,173 | 348.559343 | 72257703 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | WETH/USDC | 3000 | 374,850 | 1,544.825559 | 72257703 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/USDT | 11 | 372,648 | 1.000601 | 72257703 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 353,501 | 0.000008 | 72257703 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 350,761 | 2.254888 | 72257703 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 317,205 | 0.041839 | 72257703 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,887 | 1.354837 | 72257703 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 300,815 | 6,002.195303 | 72257703 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 285,776 | 3,117,401.755622 | 72257703 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8409 | 280,580 | 54.134123 | 72257703 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/AERO | 10000 | 264,382 | 4,075.819115 | 72257703 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |
| aerodrome | DOLA/USDC (stable) | 3000 | 264,121 | 0.756026 | 72257703 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 1603 ; routes examinées : 18790366 ; candidats optimisés : 16216 ; net attendu > 0 : 90 ; dernier cycle 1201.3 ms
- Rejets (moteur) : {'spread_below_threshold': 18194255, 'liquidity_below_min': 309684, 'negative_expected_net': 16126, 'borrow_bound_too_small': 1695, 'cycle_budget_exhausted': 611, 'unquotable': 86}
- Enregistrements de la session : 820 ; net attendu > 0 : 82 ; simulés (eth_call de la vraie tx) : 5 (ok 5, échec 0) ; étiquettes ghost N+1 : 5/5 positives
- Décisions : {'REJECTED': 820} ; motifs de rejet : {'below_safety_margin': 17, 'negative_expected_net': 738, 'p_lower_below_threshold': 80, 'price_impact': 9, 'reliability_not_demonstrated': 2}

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
