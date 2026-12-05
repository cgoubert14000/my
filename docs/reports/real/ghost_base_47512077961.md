# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T12:15:51+00:00 ; durée 63.83 min ; blocs 66393684 → 66412835 (2950 vus)

## Connexion
- Requêtes RPC : 29373 ; erreurs : 0 ; latence p50/p95 : 452.4/1,946.9 ms
- Rafraîchissements d'état : 2950 ; âge des données au dernier bloc : 9.47 s ; changements de frais LP observés (pools à frais dynamiques) : 4019
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 9894 ; cycles déclenchés par événement : 1978 ; avance médiane sur le rafraîchissement multicall : 348 ms
- Gaz : base fee 0.005353 gwei ; prix ETH (pool le plus profond) : 1,351.79 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 371 pools, 226 jetons, 11120 routes
- Par DEX : uniswap_v3 107, aerodrome 154, aerodrome_slipstream 75, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3556 (énumérés 229, par paires 0), mesurés 374, sous le plancher de 10000.0 $ : 3 → gardés 371 (max 1500) ; prix des hubs : {'USDC': 1.0, 'DAI': 1.0, 'USDbC': 1.0, 'WETH': 1396.051571, 'cbBTC': 43979.871466, 'AERO': 0.302309}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 69,268,917 | 1,351.793453 | 66412866 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,215,019 | 0.031665 | 66412866 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 5,944,139 | 59.677584 | 66412866 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,482,173 | 0.031736 | 66412866 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,257,852 | 1,352.821170 | 66412866 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,979,731 | 0.000023 | 66412866 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,736,598 | 0.031657 | 66412866 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,406,083 | 1,352.492488 | 66412866 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,333,263 | 3.372744 | 66412866 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,221,188 | 1.000032 | 66412866 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 1,985,519 | 43,367.796900 | 66412866 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 565 | 1,727,408 | 1,353.433043 | 66412866 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,463,234 | 0.853349 | 66412866 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2645 | 1,366,019 | 0.031725 | 66412866 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,256,899 | 1,170,918.270431 | 66412866 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,090,268 | 15.057437 | 66412866 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,043,071 | 59.343258 | 66412866 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,040,916 | 89.682630 | 66412866 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,021,567 | 0.000000 | 66412866 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 998,799 | 0.044079 | 66412866 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 982,999 | 1,354.437834 | 66412866 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 544 | 941,895 | 0.000023 | 66412866 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/cbBTC | 3000 | 853,135 | 0.000023 | 66412866 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | CLANKER/WETH | 10000 | 850,333 | 0.005600 | 66412866 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 811,167 | 446.677528 | 66412866 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 797,641 | 0.000023 | 66412866 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 736,805 | 14,082.740468 | 66412866 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 724,144 | 4,578.324445 | 66412866 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 709,762 | 31,143,777.920951 | 66412866 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 669,554 | 95.583666 | 66412866 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 655,548 | 0.000000 | 66412866 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 622,125 | 548,080.926626 | 66412866 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 620,197 | 0.010980 | 66412866 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 601,303 | 22,740,035.582263 | 66412866 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | WETH/USDC | 3000 | 579,547 | 1,354.866468 | 66412866 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| pancakeswap_v3 | QUID/USDC | 100 | 577,458 | 0.031535 | 66412866 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 569,172 | 0.001712 | 66412866 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 538,856 | 0.079387 | 66412866 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4570 | 502,074 | 39.480843 | 66412866 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 460,539 | 1,353.159501 | 66412866 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/wstETH | 3000 | 457,640 | 0.803015 | 66412866 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 437,381 | 4,565,039.316030 | 66412866 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 400,302 | 0.202376 | 66412866 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | WETH/USDC | 10000 | 399,304 | 1,363.716061 | 66412866 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| aerodrome | WETH/AERO | 10000 | 395,750 | 4,595.569934 | 66412866 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4082 | 387,260 | 543,367.387205 | 66412866 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/MORPHO | 3000 | 386,422 | 1,039.902302 | 66412866 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | FLOCK/USDC | 3000 | 384,486 | 0.020124 | 66412866 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 346,566 | 0.031663 | 66412866 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |
| aerodrome | USDC/MAI (stable) | 3000 | 339,584 | 1.391741 | 66412866 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/UNI | 10000 | 307,535 | 367.864337 | 66412866 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 299,753 | 0.000007 | 66412866 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 299,232 | 1.713790 | 66412866 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 296,743 | 0.036616 | 66412866 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 284,768 | 1.004380 | 66412866 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/DEGEN | 3000 | 272,227 | 2,600,487.673983 | 66412866 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 270,966 | 154.122358 | 66412866 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome | WETH/SPX | 10000 | 269,928 | 6,134.637118 | 66412866 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 2724 | 261,683 | 59.661405 | 66412866 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 257,237 | 31.156417 | 66412866 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |

## Recherche d'opportunités
- Cycles : 4927 ; routes examinées : 54788240 ; candidats optimisés : 29997 ; net attendu > 0 : 67 ; dernier cycle 1282.5 ms
- Rejets (moteur) : {'spread_below_threshold': 52330320, 'liquidity_below_min': 1656044, 'borrow_bound_too_small': 96360, 'negative_expected_net': 29930, 'unquotable': 9878, 'cycle_budget_exhausted': 96}
- Enregistrements de la session : 1486 ; net attendu > 0 : 61 ; simulés (eth_call de la vraie tx) : 3 (ok 3, échec 0) ; étiquettes ghost N+1 : 0/3 positives
- Décisions : {'REJECTED': 1486} ; motifs de rejet : {'below_safety_margin': 47, 'negative_expected_net': 1425, 'p_lower_below_threshold': 52, 'reliability_not_demonstrated': 9, 'sim_below_estimate': 2}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66408024 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 211.166118 USDC | 0.073591 USDC | 0.000000 USDC | 0.004281 USDC | 0.069310 USDC (0.0638 €) | — | 3.28 | 0.170 (n=13) | REJECTED | reliability_not_demonstrated |
| 66408024 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.004713 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0637 €) | — | 3.39 | 0.170 (n=13) | REJECTED | reliability_not_demonstrated |
| 66408024 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.149917 WETH | 0.000053 WETH | 0.000000 WETH | 0.000003 WETH | 0.000050 WETH (0.0635 €) | 0.000032 WETH | 3.35 | 0.170 (n=13) | REJECTED | sim_below_estimate(34979879707731<53387092631820), reliability_not_demonstrated |
| 66408024 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.004881 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0621 €) | — | 3.20 | 0.170 (n=13) | REJECTED | reliability_not_demonstrated |
| 66408024 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 229.200497 USDC | 0.071573 USDC | 0.000000 USDC | 0.004281 USDC | 0.067292 USDC (0.0619 €) | — | 2.94 | 0.145 (n=53) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66408024 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.153947 WETH | 0.000052 WETH | 0.000000 WETH | 0.000003 WETH | 0.000049 WETH (0.0618 €) | 0.000029 WETH | 3.18 | 0.170 (n=13) | REJECTED | sim_below_estimate(32212766038114<52019738191759), reliability_not_demonstrated |
| 66408024 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.260632 WETH | 0.000049 WETH | 0.000000 WETH | 0.000002 WETH | 0.000046 WETH (0.0586 €) | — | 1.78 | 0.310 (n=23) | REJECTED | below_safety_margin(46345817564094<52126422002216), reliability_not_demonstrated |
| 66408024 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.008017 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0585 €) | — | 1.83 | 0.310 (n=23) | REJECTED | below_safety_margin(147<160), reliability_not_demonstrated |
| 66408024 | USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 109.017512 USDC | 0.047081 USDC | 0.000000 USDC | 0.004699 USDC | 0.042382 USDC (0.0390 €) | — | 3.89 | 0.237 (n=1354) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66408024 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→USDT→[uniswap_v3]→WETH | 0.079372 WETH | 0.000034 WETH | 0.000000 WETH | 0.000003 WETH | 0.000031 WETH (0.0389 €) | 0.000024 WETH | 3.88 | 0.237 (n=1354) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66408024 | USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 113.438854 USDC | 0.043343 USDC | 0.000000 USDC | 0.004281 USDC | 0.039062 USDC (0.0359 €) | — | 3.44 | 0.237 (n=1354) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66408024 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→USDT→[uniswap_v3]→WETH | 0.082472 WETH | 0.000031 WETH | 0.000000 WETH | 0.000003 WETH | 0.000028 WETH (0.0358 €) | — | 3.44 | 0.237 (n=1354) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66408024 | USDC→[pancakeswap_v3]→USDT→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 86.895847 USDC | 0.038380 USDC | 0.000000 USDC | 0.004281 USDC | 0.034099 USDC (0.0314 €) | — | 3.92 | 0.237 (n=1354) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66408024 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→USDT→[uniswap_v3]→WETH | 0.063335 WETH | 0.000028 WETH | 0.000000 WETH | 0.000003 WETH | 0.000025 WETH (0.0313 €) | — | 3.91 | 0.237 (n=1354) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66408024 | USDC→[uniswap_v2]→WETH→[pancakeswap_v3]→USDC | 90.739671 USDC | 0.020400 USDC | 0.000000 USDC | 0.002781 USDC | 0.017619 USDC (0.0162 €) | — | 1.94 | 0.156 (n=2) | REJECTED | below_safety_margin(17619<18147), reliability_not_demonstrated |
| 66408024 | WETH→[pancakeswap_v3]→USDC→[uniswap_v2]→WETH | 0.066479 WETH | 0.000015 WETH | 0.000000 WETH | 0.000002 WETH | 0.000013 WETH (0.0162 €) | — | 1.92 | 0.156 (n=2) | REJECTED | below_safety_margin(12791152277259<13295708484462), reliability_not_demonstrated |
| 66408053 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002164 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0139 €) | — | 1.62 | 0.145 (n=53) | REJECTED | below_safety_margin(35<43), p_lower_below_threshold(0.14<0.75) |
| 66408053 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002164 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0139 €) | — | 1.62 | 0.145 (n=53) | REJECTED | below_safety_margin(35<43), p_lower_below_threshold(0.14<0.75) |
| 66408053 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.068578 WETH | 0.000014 WETH | 0.000000 WETH | 0.000003 WETH | 0.000011 WETH (0.0139 €) | — | 1.61 | 0.145 (n=53) | REJECTED | below_safety_margin(11024278074904<13715672086077), p_lower_below_threshold(0.14<0.75) |
| 66408053 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.068578 WETH | 0.000014 WETH | 0.000000 WETH | 0.000003 WETH | 0.000011 WETH (0.0139 €) | — | 1.61 | 0.145 (n=53) | REJECTED | below_safety_margin(11024278074904<13715672086077), p_lower_below_threshold(0.14<0.75) |
| 66408053 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 97.692735 USDC | 0.019654 USDC | 0.000000 USDC | 0.004515 USDC | 0.015139 USDC (0.0139 €) | — | 1.55 | 0.145 (n=53) | REJECTED | below_safety_margin(15139<19538), p_lower_below_threshold(0.14<0.75) |
| 66408053 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 97.692735 USDC | 0.019654 USDC | 0.000000 USDC | 0.004515 USDC | 0.015139 USDC (0.0139 €) | — | 1.55 | 0.145 (n=53) | REJECTED | below_safety_margin(15139<19538), p_lower_below_threshold(0.14<0.75) |
| 66408053 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002354 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0127 €) | — | 1.36 | 0.145 (n=53) | REJECTED | below_safety_margin(32<47), p_lower_below_threshold(0.14<0.75) |
| 66408053 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.002354 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0127 €) | — | 1.36 | 0.145 (n=53) | REJECTED | below_safety_margin(32<47), p_lower_below_threshold(0.14<0.75) |
| 66408053 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 121.088433 USDC | 0.018338 USDC | 0.000000 USDC | 0.004515 USDC | 0.013823 USDC (0.0127 €) | — | 1.14 | 0.145 (n=53) | REJECTED | below_safety_margin(13823<24217), p_lower_below_threshold(0.14<0.75) |

## Fiabilité et décision
- Observations ghost : 9012 ; taux observé 0.243 ; borne inférieure crédible (0.9) 0.238 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.8% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
