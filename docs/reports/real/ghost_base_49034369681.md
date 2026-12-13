# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-13T03:33:02+00:00 ; durée 290.17 min ; blocs 69624960 → 69711998 (28646 vus)

## Connexion
- Requêtes RPC : 230264 ; erreurs : 3 ; latence p50/p95 : 225.7/1,087.3 ms
- Rafraîchissements d'état : 28647 ; âge des données au dernier bloc : 3.83 s ; changements de frais LP observés (pools à frais dynamiques) : 5306
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 23591 ; cycles déclenchés par événement : 10861 ; avance médiane sur le rafraîchissement multicall : 223 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,471.40 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 227 jetons, 10962 routes
- Par DEX : uniswap_v3 112, aerodrome 154, aerodrome_slipstream 78, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3505 (énumérés 231, par paires 0), mesurés 383, sous le plancher de 10000.0 $ : 3 → gardés 380 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1466.552996, 'cbBTC': 48060.047093, 'AERO': 0.342358}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,456,140 | 1,471.402408 | 69712015 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 21,815,443 | 0.030668 | 69712015 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,150,794 | 65.837807 | 69712015 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,064,833 | 0.030604 | 69712015 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,655,445 | 0.000021 | 69712015 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,286,614 | 1,474.499108 | 69712015 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,010,295 | 0.030657 | 69712015 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,539,030 | 1,474.535835 | 69712015 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,524,401 | 0.998804 | 69712015 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,398,852 | 2.873030 | 69712015 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,258,339 | 39,714.206283 | 69712015 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 239 | 1,758,510 | 1,474.291810 | 69712015 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,676,797 | 0.000021 | 69712015 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,360,121 | 1,185,159.484357 | 69712015 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,351,308 | 0.030620 | 69712015 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,109,489 | 65.558802 | 69712015 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,089,872 | 15.101500 | 69712015 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | USDC/VVV | 3000 | 1,089,699 | 0.044691 | 69712015 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,052,397 | 0.000000 | 69712015 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,047,516 | 1,471.152344 | 69712015 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,041,501 | 89.581934 | 69712015 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 967,785 | 0.000021 | 69712015 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 902,073 | 0.005438 | 69712015 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 879,367 | 458.078277 | 69712015 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 836,185 | 4,226.828247 | 69712015 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 811,255 | 14,927.137314 | 69712015 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 760,033 | 32,485,128.129419 | 69712015 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 737,849 | 0.000000 | 69712015 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 731,438 | 0.861334 | 69712015 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 705,908 | 0.000021 | 69712015 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 673,247 | 558,035.398911 | 69712015 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 663,468 | 22,401,501.670971 | 69712015 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 655,498 | 81.120120 | 69712015 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 649,935 | 29.398230 | 69712015 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | ELSA/USDC | 100 | 649,126 | 0.109634 | 69712015 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 637,991 | 0.036816 | 69712015 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 614,599 | 0.001580 | 69712015 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 582,378 | 0.009573 | 69712015 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/MORPHO | 3000 | 525,900 | 1,139.315484 | 69712015 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 497,001 | 0.801661 | 69712015 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 493,448 | 0.298734 | 69712015 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 491,925 | 4,313,110.823404 | 69712015 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 480,195 | 0.000003 | 69712015 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome_slipstream | USDC/USDT | 8 | 465,382 | 1.001315 | 69712015 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| uniswap_v3 | FLOCK/USDC | 3000 | 449,073 | 0.025069 | 69712015 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/USDC | 3000 | 448,810 | 1,476.047741 | 69712015 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| pancakeswap_v3 | WETH/USDC | 500 | 437,346 | 1,474.767471 | 69712015 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 433,183 | 4,239.195246 | 69712015 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4061 | 418,531 | 559,664.762208 | 69712015 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 363,361 | 2.025836 | 69712015 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 354,224 | 374.486732 | 69712015 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 347,976 | 0.000007 | 69712015 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 316,474 | 0.041647 | 69712015 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | USDC/MAI (stable) | 3000 | 301,559 | 1.354265 | 69712015 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | USDC/USDT | 100 | 297,768 | 1.001313 | 69712015 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 293,921 | 6,130.114930 | 69712015 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 285,725 | 2,942,794.198851 | 69712015 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2721 | 266,215 | 65.789469 | 69712015 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 257,026 | 31.207464 | 69712015 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,976 | 0.701569 | 69712015 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 39506 ; routes examinées : 430883334 ; candidats optimisés : 409410 ; net attendu > 0 : 426 ; dernier cycle 208.4 ms
- Rejets (moteur) : {'spread_below_threshold': 419436185, 'liquidity_below_min': 6603077, 'negative_expected_net': 408984, 'borrow_bound_too_small': 39786, 'unquotable': 10539, 'cycle_budget_exhausted': 2107}
- Enregistrements de la session : 65644 ; net attendu > 0 : 40 ; simulés (eth_call de la vraie tx) : 2 (ok 0, échec 2) ; étiquettes ghost N+1 : 0/2 positives
- Décisions : {'REJECTED': 65644} ; motifs de rejet : {'below_safety_margin': 38, 'negative_expected_net': 65604, 'p_lower_below_threshold': 40, 'simulation_failed': 2}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 69633671 | USDC→[uniswap_v3]→ICNT→[pancakeswap_v3]→USDC | 92.967026 USDC | 0.105224 USDC | 0.000000 USDC | 0.003337 USDC | 0.101887 USDC (0.0937 €) | — | 10.96 | 0.011 (n=125) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.01<0.75) |
| 69633512 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 11.182483 USDC | 0.008158 USDC | 0.000000 USDC | 0.003303 USDC | 0.004855 USDC (0.0045 €) | — | 4.34 | 0.085 (n=538) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.08<0.75) |
| 69633745 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.054751 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000002 WETH (0.0030 €) | — | 0.40 | 0.106 (n=135) | REJECTED | below_safety_margin(2207697284914<10950237447637), p_lower_below_threshold(0.11<0.75) |
| 69633746 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.054751 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000002 WETH (0.0030 €) | — | 0.40 | 0.106 (n=135) | REJECTED | below_safety_margin(2207697284914<10950237447637), p_lower_below_threshold(0.11<0.75) |
| 69633745 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 79.546780 USDC | 0.006504 USDC | 0.000000 USDC | 0.003296 USDC | 0.003208 USDC (0.0030 €) | — | 0.40 | 0.106 (n=135) | REJECTED | below_safety_margin(3208<15909), p_lower_below_threshold(0.11<0.75) |
| 69633746 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 79.546780 USDC | 0.006504 USDC | 0.000000 USDC | 0.003296 USDC | 0.003208 USDC (0.0030 €) | — | 0.40 | 0.106 (n=135) | REJECTED | below_safety_margin(3208<15909), p_lower_below_threshold(0.11<0.75) |
| 69633745 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.059060 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000002 WETH (0.0023 €) | — | 0.28 | 0.106 (n=135) | REJECTED | below_safety_margin(1680081609998<11811988038023), p_lower_below_threshold(0.11<0.75) |
| 69633746 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.059060 WETH | 0.000004 WETH | 0.000000 WETH | 0.000002 WETH | 0.000002 WETH (0.0023 €) | — | 0.28 | 0.106 (n=135) | REJECTED | below_safety_margin(1680081609998<11811988038023), p_lower_below_threshold(0.11<0.75) |
| 69633745 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 86.103480 USDC | 0.005735 USDC | 0.000000 USDC | 0.003296 USDC | 0.002439 USDC (0.0022 €) | — | 0.28 | 0.106 (n=135) | REJECTED | below_safety_margin(2439<17220), p_lower_below_threshold(0.11<0.75) |
| 69633746 | USDC→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 86.103480 USDC | 0.005735 USDC | 0.000000 USDC | 0.003296 USDC | 0.002439 USDC (0.0022 €) | — | 0.28 | 0.106 (n=135) | REJECTED | below_safety_margin(2439<17220), p_lower_below_threshold(0.11<0.75) |
| 69633745 | WETH→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.019402 WETH | 0.000003 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0009 €) | — | 0.33 | 0.241 (n=36) | REJECTED | below_safety_margin(640320285669<3880355093976), p_lower_below_threshold(0.24<0.75) |
| 69633746 | WETH→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.019402 WETH | 0.000003 WETH | 0.000000 WETH | 0.000002 WETH | 0.000001 WETH (0.0009 €) | — | 0.33 | 0.241 (n=36) | REJECTED | below_safety_margin(640320285669<3880355093976), p_lower_below_threshold(0.24<0.75) |
| 69633745 | WETH→[pancakeswap_v3]→AUKI→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.006355 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0009 €) | — | 1.00 | 0.363 (n=176) | REJECTED | below_safety_margin(638139005269<1271090145757), p_lower_below_threshold(0.36<0.75) |
| 69633746 | WETH→[pancakeswap_v3]→AUKI→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.006355 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0009 €) | — | 1.00 | 0.363 (n=176) | REJECTED | below_safety_margin(638139005269<1271090145757), p_lower_below_threshold(0.36<0.75) |
| 69633745 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 27.424249 USDC | 0.004017 USDC | 0.000000 USDC | 0.003093 USDC | 0.000924 USDC (0.0009 €) | — | 0.34 | 0.241 (n=36) | REJECTED | below_safety_margin(924<5484), p_lower_below_threshold(0.24<0.75) |
| 69633746 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 27.424249 USDC | 0.004017 USDC | 0.000000 USDC | 0.003093 USDC | 0.000924 USDC (0.0009 €) | — | 0.34 | 0.241 (n=36) | REJECTED | below_safety_margin(924<5484), p_lower_below_threshold(0.24<0.75) |
| 69633745 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→AUKI→[aerodrome]→USDC | 9.294064 USDC | 0.005126 USDC | 0.000000 USDC | 0.004208 USDC | 0.000918 USDC (0.0008 €) | — | 0.99 | 0.363 (n=176) | REJECTED | below_safety_margin(918<1858), p_lower_below_threshold(0.36<0.75) |
| 69633746 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→AUKI→[aerodrome]→USDC | 9.294064 USDC | 0.005126 USDC | 0.000000 USDC | 0.004208 USDC | 0.000918 USDC (0.0008 €) | — | 0.99 | 0.363 (n=176) | REJECTED | below_safety_margin(918<1858), p_lower_below_threshold(0.36<0.75) |
| 69683777 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 6.014993 USDC | 0.004641 USDC | 0.000000 USDC | 0.004411 USDC | 0.000230 USDC (0.0002 €) | — | 0.38 | 0.377 (n=687) | REJECTED | below_safety_margin(230<1202), p_lower_below_threshold(0.38<0.75) |
| 69683777 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 6.014993 USDC | 0.004641 USDC | 0.000000 USDC | 0.004411 USDC | 0.000230 USDC (0.0002 €) | — | 0.38 | 0.377 (n=687) | REJECTED | below_safety_margin(230<1202), p_lower_below_threshold(0.38<0.75) |
| 69683777 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.004125 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0002 €) | — | 0.36 | 0.377 (n=687) | REJECTED | below_safety_margin(148377679720<824971005646), p_lower_below_threshold(0.38<0.75) |
| 69683777 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.004125 WETH | 0.000003 WETH | 0.000000 WETH | 0.000003 WETH | 0.000000 WETH (0.0002 €) | — | 0.36 | 0.377 (n=687) | REJECTED | below_safety_margin(148377679720<824971005646), p_lower_below_threshold(0.38<0.75) |
| 69683775 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 6.055912 USDC | 0.004604 USDC | 0.000000 USDC | 0.004411 USDC | 0.000193 USDC (0.0002 €) | — | 0.32 | 0.294 (n=1770) | REJECTED | below_safety_margin(193<1211), p_lower_below_threshold(0.29<0.75) |
| 69683775 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 6.055912 USDC | 0.004604 USDC | 0.000000 USDC | 0.004411 USDC | 0.000193 USDC (0.0002 €) | — | 0.32 | 0.294 (n=1770) | REJECTED | below_safety_margin(193<1211), p_lower_below_threshold(0.29<0.75) |
| 69683777 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 6.055912 USDC | 0.004604 USDC | 0.000000 USDC | 0.004411 USDC | 0.000193 USDC (0.0002 €) | — | 0.32 | 0.294 (n=1770) | REJECTED | below_safety_margin(193<1211), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9252 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
