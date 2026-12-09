# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-09T09:11:13+00:00 ; durée 112.81 min ; blocs 68051614 → 68085466 (5960 vus)

## Connexion
- Requêtes RPC : 63394 ; erreurs : 102 ; latence p50/p95 : 363.8/1,393.7 ms
- Rafraîchissements d'état : 5958 ; âge des données au dernier bloc : 4.66 s ; changements de frais LP observés (pools à frais dynamiques) : 3535
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 25597 ; cycles déclenchés par événement : 4520 ; avance médiane sur le rafraîchissement multicall : 415 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,440.87 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 229 jetons, 10658 routes
- Par DEX : uniswap_v3 111, aerodrome 152, aerodrome_slipstream 80, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 132 (rejetés 2) → 537 jetons ; pools candidats 3511 (énumérés 231, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1431.707464, 'cbBTC': 47982.773042, 'AERO': 0.312074}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,741,772 | 1,440.871861 | 68085466 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,693,690 | 0.029788 | 68085466 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,362,192 | 0.029803 | 68085466 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,203,786 | 62.065046 | 68085466 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,146,534 | 0.000021 | 68085466 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,079,624 | 1,441.505734 | 68085466 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,955,188 | 0.029781 | 68085466 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,544,755 | 0.999194 | 68085466 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,473,980 | 1,441.981304 | 68085466 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,318,180 | 3.188980 | 68085466 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,179,573 | 40,885.477692 | 68085466 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 100 | 1,823,966 | 1,441.968227 | 68085466 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,600,238 | 0.000021 | 68085466 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,357,644 | 0.857142 | 68085466 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,342,902 | 1,165,818.879168 | 68085466 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,342,101 | 0.029817 | 68085466 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,149,064 | 13.224248 | 68085466 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,077,072 | 0.000000 | 68085466 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,064,988 | 62.501975 | 68085466 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,056,581 | 0.043040 | 68085466 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome_slipstream | USDC/cbBTC | 424 | 1,048,407 | 0.000021 | 68085466 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v2 | WETH/USDC | 3000 | 1,036,042 | 1,440.294670 | 68085466 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,033,459 | 90.981531 | 68085466 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 916,829 | 0.005699 | 68085466 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 869,160 | 438.686933 | 68085466 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 822,058 | 14,717.006927 | 68085466 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 764,725 | 4,598.943224 | 68085466 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 747,825 | 32,207,583.096685 | 68085466 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 742,998 | 0.013732 | 68085466 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 710,220 | 0.000021 | 68085466 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 674,808 | 76.544120 | 68085466 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 674,244 | 522,825.271706 | 68085466 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 672,041 | 20,989,758.346240 | 68085466 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | DRB/WETH | 10000 | 662,686 | 0.000000 | 68085466 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | ELSA/USDC | 100 | 644,809 | 0.108377 | 68085466 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 635,882 | 0.036623 | 68085466 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 631,791 | 0.001642 | 68085466 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome_slipstream | USDC/SAPIEN | 4535 | 602,204 | 32.093961 | 68085466 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 488,762 | 1,178.654698 | 68085466 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 486,837 | 0.801173 | 68085466 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 475,374 | 4,420,484.669853 | 68085466 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 466,896 | 0.268532 | 68085466 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 456,836 | 1,445.124813 | 68085466 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 446,646 | 0.024904 | 68085466 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 435,927 | 1.001816 | 68085466 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 430,257 | 1,441.481545 | 68085466 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 423,436 | 519,767.046408 | 68085466 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/AERO | 10000 | 412,336 | 4,580.823573 | 68085466 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 357,295 | 372.007645 | 68085466 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 352,652 | 1.878110 | 68085466 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 326,869 | 0.000006 | 68085466 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | USDC/MAI (stable) | 3000 | 317,275 | 1.340043 | 68085466 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 313,399 | 0.040841 | 68085466 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 310,730 | 1.001903 | 68085466 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 299,205 | 5,672.541153 | 68085466 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome_slipstream | WETH/VVV | 2709 | 284,733 | 62.073157 | 68085466 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/DEGEN | 3000 | 281,256 | 2,908,071.514467 | 68085466 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 256,354 | 31.371394 | 68085466 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,765 | 0.700567 | 68085466 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,140 | 0.002806 | 68085466 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 10477 ; routes examinées : 111663866 ; candidats optimisés : 219345 ; net attendu > 0 : 66 ; dernier cycle 302.4 ms
- Rejets (moteur) : {'spread_below_threshold': 108584886, 'liquidity_below_min': 1723654, 'negative_expected_net': 219279, 'unquotable': 20280, 'borrow_bound_too_small': 18168, 'cycle_budget_exhausted': 464}
- Enregistrements de la session : 110635 ; net attendu > 0 : 66 ; simulés (eth_call de la vraie tx) : 2 (ok 1, échec 1) ; étiquettes ghost N+1 : 1/2 positives
- Décisions : {'REJECTED': 110635} ; motifs de rejet : {'below_safety_margin': 64, 'negative_expected_net': 110569, 'p_lower_below_threshold': 66, 'simulation_failed': 1}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 68081810 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 339.987667 USDC | 0.060830 USDC | 0.000000 USDC | 0.003243 USDC | 0.057587 USDC (0.0530 €) | — | 1.69 | 0.126 (n=406) | REJECTED | below_safety_margin(57587<67997), p_lower_below_threshold(0.13<0.75) |
| 68081810 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.235866 WETH | 0.000042 WETH | 0.000000 WETH | 0.000002 WETH | 0.000040 WETH (0.0529 €) | — | 1.69 | 0.126 (n=406) | REJECTED | below_safety_margin(39906792244382<47173240408495), p_lower_below_threshold(0.13<0.75) |
| 68081810 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→cbBTC | 0.002109 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0178 €) | — | 1.90 | 0.293 (n=1767) | REJECTED | below_safety_margin(40<42), p_lower_below_threshold(0.29<0.75) |
| 68081810 | WETH→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.069879 WETH | 0.000017 WETH | 0.000000 WETH | 0.000003 WETH | 0.000013 WETH (0.0178 €) | — | 1.92 | 0.293 (n=1767) | REJECTED | below_safety_margin(13436762661041<13975821391883), p_lower_below_threshold(0.29<0.75) |
| 68081810 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 104.557458 USDC | 0.023996 USDC | 0.000000 USDC | 0.004777 USDC | 0.019219 USDC (0.0177 €) | — | 1.84 | 0.293 (n=1767) | REJECTED | below_safety_margin(19219<20911), p_lower_below_threshold(0.29<0.75) |
| 68081810 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 114.177583 USDC | 0.020738 USDC | 0.000000 USDC | 0.003243 USDC | 0.017495 USDC (0.0161 €) | — | 1.53 | 0.126 (n=406) | REJECTED | below_safety_margin(17495<22835), p_lower_below_threshold(0.13<0.75) |
| 68081810 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.079022 WETH | 0.000014 WETH | 0.000000 WETH | 0.000002 WETH | 0.000012 WETH (0.0161 €) | — | 1.53 | 0.126 (n=406) | REJECTED | below_safety_margin(12121923939190<15804352065588), p_lower_below_threshold(0.13<0.75) |
| 68081810 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.056381 WETH | 0.000014 WETH | 0.000000 WETH | 0.000003 WETH | 0.000011 WETH (0.0143 €) | — | 1.91 | 0.150 (n=62) | REJECTED | below_safety_margin(10757988822141<11276144627684), p_lower_below_threshold(0.15<0.75) |
| 68081810 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001552 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0142 €) | 0.000000 cbBTC | 2.06 | 0.150 (n=62) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 68081810 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 79.739288 USDC | 0.020006 USDC | 0.000000 USDC | 0.004777 USDC | 0.015229 USDC (0.0140 €) | — | 1.91 | 0.150 (n=62) | REJECTED | below_safety_margin(15229<15947), p_lower_below_threshold(0.15<0.75) |
| 68081810 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001342 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0089 €) | — | 1.49 | 0.150 (n=62) | REJECTED | below_safety_margin(20<26), p_lower_below_threshold(0.15<0.75) |
| 68081810 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 75.268316 USDC | 0.014446 USDC | 0.000000 USDC | 0.004777 USDC | 0.009669 USDC (0.0089 €) | — | 1.28 | 0.150 (n=62) | REJECTED | below_safety_margin(9669<15053), p_lower_below_threshold(0.15<0.75) |
| 68081810 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.048180 WETH | 0.000010 WETH | 0.000000 WETH | 0.000003 WETH | 0.000007 WETH (0.0087 €) | — | 1.36 | 0.150 (n=62) | REJECTED | below_safety_margin(6543064970972<9636058558692), p_lower_below_threshold(0.15<0.75) |
| 68079357 | USDC→[aerodrome_slipstream]→AERO→[uniswap_v3]→USDC | 19.004677 USDC | 0.007493 USDC | 0.000000 USDC | 0.003244 USDC | 0.004249 USDC (0.0039 €) | — | 2.24 | 0.102 (n=132) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.10<0.75) |
| 68081810 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 26.693799 USDC | 0.007937 USDC | 0.000000 USDC | 0.004559 USDC | 0.003378 USDC (0.0031 €) | — | 1.27 | 0.293 (n=1767) | REJECTED | below_safety_margin(3378<5338), p_lower_below_threshold(0.29<0.75) |
| 68081810 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.017348 WETH | 0.000005 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0029 €) | — | 1.25 | 0.293 (n=1767) | REJECTED | below_safety_margin(2164141882820<3469548351193), p_lower_below_threshold(0.29<0.75) |
| 68081810 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000512 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0027 €) | — | 1.17 | 0.293 (n=1767) | REJECTED | below_safety_margin(6<10), p_lower_below_threshold(0.29<0.75) |
| 68081388 | USDC→[uniswap_v3]→AERO→[aerodrome]→USDC | 24.205661 USDC | 0.005235 USDC | 0.000000 USDC | 0.003043 USDC | 0.002192 USDC (0.0020 €) | — | 0.91 | 0.248 (n=35) | REJECTED | below_safety_margin(2192<4841), p_lower_below_threshold(0.25<0.75) |
| 68081390 | USDC→[uniswap_v3]→AERO→[aerodrome]→USDC | 24.205661 USDC | 0.005235 USDC | 0.000000 USDC | 0.003043 USDC | 0.002192 USDC (0.0020 €) | — | 0.91 | 0.248 (n=35) | REJECTED | below_safety_margin(2192<4841), p_lower_below_threshold(0.25<0.75) |
| 68081389 | USDC→[uniswap_v3]→AERO→[aerodrome]→USDC | 24.205661 USDC | 0.005235 USDC | 0.000000 USDC | 0.003043 USDC | 0.002192 USDC (0.0020 €) | — | 0.91 | 0.248 (n=35) | REJECTED | below_safety_margin(2192<4841), p_lower_below_threshold(0.25<0.75) |
| 68079080 | USDC→[aerodrome_slipstream]→USDbC→[aerodrome]→AERO→[uniswap_v3]→USDC | 14.787780 USDC | 0.005402 USDC | 0.000000 USDC | 0.004145 USDC | 0.001257 USDC (0.0012 €) | — | 0.85 | 0.281 (n=255) | REJECTED | below_safety_margin(1257<2957), p_lower_below_threshold(0.28<0.75) |
| 68079080 | USDC→[aerodrome_slipstream]→USDbC→[aerodrome]→AERO→[uniswap_v3]→USDC | 14.787780 USDC | 0.005402 USDC | 0.000000 USDC | 0.004145 USDC | 0.001257 USDC (0.0012 €) | — | 0.85 | 0.281 (n=255) | REJECTED | below_safety_margin(1257<2957), p_lower_below_threshold(0.28<0.75) |
| 68082250 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.000872 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0009 €) | — | 0.23 | 0.293 (n=1767) | REJECTED | below_safety_margin(2<17), p_lower_below_threshold(0.29<0.75) |
| 68082251 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.000872 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0009 €) | — | 0.23 | 0.293 (n=1767) | REJECTED | below_safety_margin(2<17), p_lower_below_threshold(0.29<0.75) |
| 68082252 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.000872 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0009 €) | — | 0.23 | 0.293 (n=1767) | REJECTED | below_safety_margin(2<17), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9218 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
