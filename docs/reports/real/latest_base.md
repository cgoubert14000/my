# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T13:44:12+00:00 ; durée 152.18 min ; blocs 66393684 → 66439359 (7695 vus)

## Connexion
- Requêtes RPC : 73608 ; erreurs : 18 ; latence p50/p95 : 470.5/1,218.3 ms
- Rafraîchissements d'état : 7695 ; âge des données au dernier bloc : 5.77 s ; changements de frais LP observés (pools à frais dynamiques) : 12541
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 18548 ; cycles déclenchés par événement : 3124 ; avance médiane sur le rafraîchissement multicall : 312 ms
- Gaz : base fee 0.010756 gwei ; prix ETH (pool le plus profond) : 1,284.34 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 371 pools, 226 jetons, 11120 routes
- Par DEX : uniswap_v3 107, aerodrome 154, aerodrome_slipstream 75, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3556 (énumérés 229, par paires 0), mesurés 374, sous le plancher de 10000.0 $ : 3 → gardés 371 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1396.051571, 'cbBTC': 43979.871466, 'AERO': 0.302309}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 64,907,103 | 1,284.340043 | 66439359 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,759,570 | 0.030638 | 66439359 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 5,733,169 | 57.909068 | 66439359 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,340,284 | 0.030672 | 66439359 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,907,360 | 0.000024 | 66439359 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,892,687 | 1,286.720560 | 66439359 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,622,657 | 0.030638 | 66439359 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,299,385 | 3.472772 | 66439359 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,237,014 | 1,287.169411 | 66439359 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,177,813 | 1.000036 | 66439359 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 1,901,732 | 42,673.312316 | 66439359 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 340 | 1,636,822 | 1,286.879198 | 66439359 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,463,832 | 0.853447 | 66439359 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,210,282 | 1,140,396.967756 | 66439359 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2540 | 1,195,783 | 0.030661 | 66439359 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,084,331 | 15.290569 | 66439359 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,040,782 | 89.705639 | 66439359 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | WETH/VVV | 10000 | 989,411 | 57.506795 | 66439359 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 984,503 | 0.045023 | 66439359 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 983,638 | 0.000000 | 66439359 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 958,729 | 1,283.787817 | 66439359 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 909,587 | 0.000024 | 66439359 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/cbBTC | 3000 | 819,347 | 0.000024 | 66439359 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | CLANKER/WETH | 10000 | 807,719 | 0.005619 | 66439359 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 783,281 | 0.000024 | 66439359 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 774,550 | 436.373580 | 66439359 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 720,828 | 14,242.475242 | 66439359 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 700,416 | 4,453.163796 | 66439359 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 682,720 | 29,938,686.404729 | 66439359 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 656,425 | 99.445373 | 66439359 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | XDP/USDC | 100 | 616,780 | 0.010852 | 66439359 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | DRB/WETH | 10000 | 601,201 | 0.000000 | 66439359 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 598,325 | 529,364.837803 | 66439359 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 587,130 | 21,723,141.738422 | 66439359 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | QUID/USDC | 100 | 569,468 | 0.030903 | 66439359 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 564,229 | 1,283.775239 | 66439359 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 557,111 | 0.001701 | 66439359 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 540,416 | 0.079635 | 66439359 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 489,202 | 40.735273 | 66439359 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 434,400 | 0.804514 | 66439359 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 422,635 | 4,422,103.143048 | 66439359 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| pancakeswap_v3 | WETH/USDC | 500 | 422,605 | 1,286.644518 | 66439359 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | TIG/USDC | 10000 | 389,394 | 0.191291 | 66439359 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/AERO | 10000 | 380,151 | 4,443.053571 | 66439359 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 376,797 | 0.019558 | 66439359 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4046 | 374,700 | 526,448.296950 | 66439359 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/MORPHO | 3000 | 374,416 | 999.171200 | 66439359 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | WETH/USDC | 10000 | 351,536 | 1,281.799572 | 66439359 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| aerodrome | USDC/MAI (stable) | 3000 | 346,173 | 1.346075 | 66439359 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/UNI | 10000 | 298,877 | 356.389060 | 66439359 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | AWE/USDC | 3000 | 294,422 | 0.036045 | 66439359 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | WETH/cbZEC | 10000 | 292,899 | 1.666845 | 66439359 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 292,638 | 0.000007 | 66439359 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 278,233 | 1.003062 | 66439359 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | USDC/REPPO | 3000 | 264,991 | 158.716825 | 66439359 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| uniswap_v3 | WETH/DEGEN | 3000 | 262,541 | 2,525,720.284421 | 66439359 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | WETH/SPX | 10000 | 260,543 | 5,943.850735 | 66439359 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/TALNT | 3000 | 257,221 | 31.160352 | 66439359 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,656 | 0.699655 | 66439359 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | WETH/VVV | 2880 | 250,649 | 57.957275 | 66439359 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 10818 ; routes examinées : 120296160 ; candidats optimisés : 73621 ; net attendu > 0 : 371 ; dernier cycle 1565.6 ms
- Rejets (moteur) : {'spread_below_threshold': 112548594, 'liquidity_below_min': 5090955, 'borrow_bound_too_small': 124358, 'negative_expected_net': 73250, 'unquotable': 9878, 'cycle_budget_exhausted': 8171}
- Enregistrements de la session : 6593 ; net attendu > 0 : 117 ; simulés (eth_call de la vraie tx) : 9 (ok 9, échec 0) ; étiquettes ghost N+1 : 6/9 positives
- Décisions : {'REJECTED': 6593} ; motifs de rejet : {'below_safety_margin': 55, 'negative_expected_net': 6476, 'p_lower_below_threshold': 102, 'reliability_not_demonstrated': 15, 'sim_below_estimate': 2, 'stale_data': 54}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66429552 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.245787 WETH | 0.000288 WETH | 0.000000 WETH | 0.000027 WETH | 0.000261 WETH (0.3016 €) | 0.000261 WETH | 10.61 | 0.161 (n=251) | REJECTED | stale_data(6329ms>4000.0), p_lower_below_threshold(0.16<0.75) |
| 66429552 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 314.976660 USDC | 0.362331 USDC | 0.000000 USDC | 0.034533 USDC | 0.327798 USDC (0.3016 €) | — | 10.41 | 0.161 (n=251) | REJECTED | stale_data(6334ms>4000.0), p_lower_below_threshold(0.16<0.75) |
| 66429552 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.007335 cbBTC | 0.000009 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000008 cbBTC (0.3015 €) | — | 10.91 | 0.161 (n=251) | REJECTED | stale_data(6339ms>4000.0), p_lower_below_threshold(0.16<0.75) |
| 66429552 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.004100 cbBTC | 0.000007 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000007 cbBTC (0.2484 €) | — | 16.07 | 0.011 (n=124) | REJECTED | stale_data(6154ms>4000.0), p_lower_below_threshold(0.01<0.75) |
| 66429552 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 168.599156 USDC | 0.297413 USDC | 0.000000 USDC | 0.027718 USDC | 0.269695 USDC (0.2481 €) | — | 16.00 | 0.011 (n=124) | REJECTED | stale_data(6151ms>4000.0), p_lower_below_threshold(0.01<0.75) |
| 66429552 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.156792 WETH | 0.000176 WETH | 0.000000 WETH | 0.000027 WETH | 0.000149 WETH (0.1719 €) | 0.000149 WETH | 9.48 | 0.121 (n=169) | REJECTED | stale_data(6378ms>4000.0), p_lower_below_threshold(0.12<0.75) |
| 66429552 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.004624 cbBTC | 0.000005 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000005 cbBTC (0.1718 €) | — | 9.86 | 0.121 (n=169) | REJECTED | stale_data(6386ms>4000.0), p_lower_below_threshold(0.12<0.75) |
| 66429552 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 202.389968 USDC | 0.221316 USDC | 0.000000 USDC | 0.034533 USDC | 0.186783 USDC (0.1718 €) | — | 9.23 | 0.121 (n=169) | REJECTED | stale_data(6382ms>4000.0), p_lower_below_threshold(0.12<0.75) |
| 66429552 | USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 231.693872 USDC | 0.210791 USDC | 0.000000 USDC | 0.034533 USDC | 0.176258 USDC (0.1622 €) | — | 7.61 | 0.347 (n=660) | REJECTED | stale_data(6483ms>4000.0), p_lower_below_threshold(0.35<0.75) |
| 66429552 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→WETH | 0.186096 WETH | 0.000168 WETH | 0.000000 WETH | 0.000027 WETH | 0.000140 WETH (0.1621 €) | 0.000140 WETH | 7.54 | 0.347 (n=660) | REJECTED | stale_data(6478ms>4000.0), p_lower_below_threshold(0.35<0.75) |
| 66429552 | cbBTC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.005571 cbBTC | 0.000005 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000004 cbBTC (0.1621 €) | — | 7.72 | 0.347 (n=660) | REJECTED | stale_data(6488ms>4000.0), p_lower_below_threshold(0.35<0.75) |
| 66429552 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 222.820975 USDC | 0.203915 USDC | 0.000000 USDC | 0.034533 USDC | 0.169382 USDC (0.1558 €) | — | 7.60 | 0.237 (n=1355) | REJECTED | stale_data(6464ms>4000.0), p_lower_below_threshold(0.24<0.75) |
| 66429552 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.005347 cbBTC | 0.000005 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000004 cbBTC (0.1556 €) | — | 7.72 | 0.237 (n=1355) | REJECTED | stale_data(6468ms>4000.0), p_lower_below_threshold(0.24<0.75) |
| 66429552 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.176957 WETH | 0.000162 WETH | 0.000000 WETH | 0.000027 WETH | 0.000135 WETH (0.1556 €) | — | 7.61 | 0.237 (n=1355) | REJECTED | stale_data(6460ms>4000.0), p_lower_below_threshold(0.24<0.75) |
| 66429552 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.087955 WETH | 0.000103 WETH | 0.000000 WETH | 0.000027 WETH | 0.000075 WETH (0.0872 €) | — | 8.57 | 0.006 (n=1) | REJECTED | stale_data(6353ms>4000.0), reliability_not_demonstrated |
| 66429552 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 108.965859 USDC | 0.129216 USDC | 0.000000 USDC | 0.034533 USDC | 0.094683 USDC (0.0871 €) | — | 8.69 | 0.006 (n=1) | REJECTED | stale_data(6357ms>4000.0), reliability_not_demonstrated |
| 66429552 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002652 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000002 cbBTC (0.0871 €) | — | 8.71 | 0.006 (n=1) | REJECTED | stale_data(6361ms>4000.0), reliability_not_demonstrated |
| 66429552 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.077762 WETH | 0.000095 WETH | 0.000000 WETH | 0.000029 WETH | 0.000066 WETH (0.0765 €) | — | 8.51 | 0.161 (n=251) | REJECTED | stale_data(6281ms>4000.0), p_lower_below_threshold(0.16<0.75) |
| 66429552 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.002281 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000002 cbBTC (0.0765 €) | — | 8.90 | 0.161 (n=251) | REJECTED | stale_data(6289ms>4000.0), p_lower_below_threshold(0.16<0.75) |
| 66429552 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 99.929177 USDC | 0.118907 USDC | 0.000000 USDC | 0.035841 USDC | 0.083066 USDC (0.0764 €) | — | 8.31 | 0.161 (n=251) | REJECTED | stale_data(6285ms>4000.0), p_lower_below_threshold(0.16<0.75) |
| 66429552 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 102.484829 USDC | 0.105253 USDC | 0.000000 USDC | 0.034533 USDC | 0.070720 USDC (0.0651 €) | — | 6.90 | 0.237 (n=1355) | REJECTED | stale_data(6409ms>4000.0), p_lower_below_threshold(0.24<0.75) |
| 66429552 | WETH→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.080427 WETH | 0.000084 WETH | 0.000000 WETH | 0.000027 WETH | 0.000056 WETH (0.0649 €) | — | 6.98 | 0.237 (n=1355) | REJECTED | stale_data(6405ms>4000.0), p_lower_below_threshold(0.24<0.75) |
| 66429552 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→cbBTC | 0.002354 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC | 0.000002 cbBTC (0.0648 €) | — | 7.31 | 0.237 (n=1355) | REJECTED | stale_data(6413ms>4000.0), p_lower_below_threshold(0.24<0.75) |
| 66408024 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 211.166118 USDC | 0.073591 USDC | 0.000000 USDC | 0.004281 USDC | 0.069310 USDC (0.0638 €) | — | 3.28 | 0.170 (n=13) | REJECTED | reliability_not_demonstrated |
| 66408024 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.004713 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0637 €) | — | 3.39 | 0.170 (n=13) | REJECTED | reliability_not_demonstrated |

## Fiabilité et décision
- Observations ghost : 9018 ; taux observé 0.244 ; borne inférieure crédible (0.9) 0.238 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.8% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
