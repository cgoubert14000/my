# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T17:27:17+00:00 ; durée 27.31 min ; blocs 66498083 → 66506273 (1619 vus)

## Connexion
- Requêtes RPC : 15711 ; erreurs : 0 ; latence p50/p95 : 434.4/1,470.9 ms
- Rafraîchissements d'état : 1619 ; âge des données au dernier bloc : 7.37 s ; changements de frais LP observés (pools à frais dynamiques) : 2419
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 5150 ; cycles déclenchés par événement : 947 ; avance médiane sur le rafraîchissement multicall : 307 ms
- Gaz : base fee 0.009330 gwei ; prix ETH (pool le plus profond) : 1,344.76 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 364 pools, 218 jetons, 11282 routes
- Par DEX : uniswap_v3 108, aerodrome 147, aerodrome_slipstream 76, pancakeswap_v3 25, uniswap_v2 7, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 125 (rejetés 2) → 530 jetons ; pools candidats 3479 (énumérés 223, par paires 0), mesurés 366, sous le plancher de 10000.0 $ : 2 → gardés 364 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1309.965849, 'cbBTC': 43337.446352, 'AERO': 0.294726}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 67,254,128 | 1,344.762405 | 66506294 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,821,461 | 0.030437 | 66506294 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,118,173 | 55.744841 | 66506294 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,662,605 | 0.030356 | 66506294 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,028,824 | 0.000023 | 66506294 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,971,236 | 1,346.646535 | 66506294 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,757,530 | 0.030444 | 66506294 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,362,843 | 3.288487 | 66506294 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,294,457 | 1.000040 | 66506294 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,249,390 | 1,346.798619 | 66506294 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | WETH/KTA | 3000 | 1,971,492 | 43,530.757489 | 66506294 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 1030 | 1,700,199 | 1,346.327043 | 66506294 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,465,922 | 0.853660 | 66506294 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2650 | 1,257,260 | 0.030364 | 66506294 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,253,337 | 1,165,801.693286 | 66506294 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,097,298 | 14.842748 | 66506294 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | USDC/VVV | 3000 | 1,043,426 | 0.041466 | 66506294 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,040,838 | 89.696000 | 66506294 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,038,695 | 0.000000 | 66506294 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,021,424 | 55.891592 | 66506294 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v2 | WETH/USDC | 3000 | 1,004,793 | 1,345.503971 | 66506294 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 954,967 | 0.000023 | 66506294 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/cbBTC | 3000 | 889,656 | 0.000023 | 66506294 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | CLANKER/WETH | 10000 | 847,326 | 0.005631 | 66506294 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 815,124 | 426.179844 | 66506294 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 765,891 | 14,041.430501 | 66506294 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 738,325 | 4,413.956377 | 66506294 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 717,526 | 0.000023 | 66506294 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/doginme | 10000 | 716,199 | 29,898,949.350108 | 66506294 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 651,192 | 0.000000 | 66506294 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome | USDC/NOCK | 3000 | 649,353 | 101.623178 | 66506294 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 631,082 | 518,578.764152 | 66506294 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | XDP/USDC | 100 | 617,925 | 0.010888 | 66506294 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/TOSHI | 10000 | 612,851 | 21,839,063.681121 | 66506294 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 584,863 | 0.001684 | 66506294 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 569,960 | 0.030941 | 66506294 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 550,078 | 1,344.712759 | 66506294 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| pancakeswap_v3 | ELSA/USDC | 100 | 540,095 | 0.079551 | 66506294 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4895 | 502,777 | 39.427380 | 66506294 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 453,489 | 0.808831 | 66506294 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 437,911 | 4,516,028.055267 | 66506294 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| pancakeswap_v3 | WETH/USDC | 500 | 402,140 | 1,347.054067 | 66506294 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 399,742 | 4,445.847767 | 66506294 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4049 | 396,597 | 520,470.751269 | 66506294 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | FLOCK/USDC | 3000 | 390,617 | 0.020569 | 66506294 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 388,888 | 1,018.242826 | 66506294 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | TIG/USDC | 10000 | 386,441 | 0.188282 | 66506294 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | USDC/MAI (stable) | 3000 | 345,761 | 1.346844 | 66506294 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/UNI | 10000 | 311,291 | 358.993619 | 66506294 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 309,046 | 0.000007 | 66506294 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 305,684 | 1.613655 | 66506294 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 297,750 | 0.036865 | 66506294 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 293,034 | 1.002273 | 66506294 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 270,419 | 6,048.971454 | 66506294 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/REPPO | 3000 | 269,862 | 154.980866 | 66506294 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome_slipstream | WETH/VVV | 2712 | 264,403 | 55.760522 | 66506294 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/DEGEN | 3000 | 262,902 | 2,755,603.542073 | 66506294 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 257,221 | 31.160352 | 66506294 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,729 | 0.699999 | 66506294 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 246,991 | 0.002693 | 66506294 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 2565 ; routes examinées : 28938330 ; candidats optimisés : 23148 ; net attendu > 0 : 89 ; dernier cycle 1201.5 ms
- Rejets (moteur) : {'spread_below_threshold': 27407113, 'liquidity_below_min': 1035181, 'negative_expected_net': 23059, 'borrow_bound_too_small': 3141, 'cycle_budget_exhausted': 795}
- Enregistrements de la session : 6332 ; net attendu > 0 : 82 ; simulés (eth_call de la vraie tx) : 6 (ok 6, échec 0) ; étiquettes ghost N+1 : 3/6 positives
- Décisions : {'REJECTED': 6332} ; motifs de rejet : {'below_safety_margin': 14, 'negative_expected_net': 6250, 'p_lower_below_threshold': 78, 'reliability_not_demonstrated': 4, 'sim_below_estimate': 1}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66505007 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 96.063868 USDC | 0.142576 USDC | 0.000000 USDC | 0.003873 USDC | 0.138703 USDC (0.1276 €) | — | 14.44 | 0.011 (n=124) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 66505007 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.002121 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000003 cbBTC (0.1271 €) | — | 14.76 | 0.011 (n=124) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 66505007 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 81.767370 USDC | 0.095020 USDC | 0.000000 USDC | 0.003873 USDC | 0.091147 USDC (0.0839 €) | — | 11.15 | 0.054 (n=39) | REJECTED | p_lower_below_threshold(0.05<0.75) |
| 66505007 | cbBTC→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.001772 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0837 €) | — | 11.62 | 0.054 (n=39) | REJECTED | p_lower_below_threshold(0.05<0.75) |
| 66505007 | USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→USDC | 79.209170 USDC | 0.086534 USDC | 0.000000 USDC | 0.003873 USDC | 0.082661 USDC (0.0760 €) | — | 10.44 | 0.054 (n=39) | REJECTED | p_lower_below_threshold(0.05<0.75) |
| 66505007 | cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.001746 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0760 €) | — | 10.71 | 0.054 (n=39) | REJECTED | p_lower_below_threshold(0.05<0.75) |
| 66498282 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.124217 WETH | 0.000029 WETH | 0.000000 WETH | 0.000003 WETH | 0.000026 WETH (0.0312 €) | 0.000026 WETH | 2.08 | 0.145 (n=53) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66498282 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 161.907071 USDC | 0.038198 USDC | 0.000000 USDC | 0.004392 USDC | 0.033806 USDC (0.0311 €) | 0.033806 USDC | 2.09 | 0.145 (n=53) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66498282 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.003628 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0310 €) | 0.000001 cbBTC | 2.15 | 0.145 (n=53) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66505007 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000231 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0236 €) | — | 25.12 | 0.011 (n=26) | REJECTED | reliability_not_demonstrated |
| 66505007 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 11.899621 USDC | 0.029355 USDC | 0.000000 USDC | 0.003873 USDC | 0.025482 USDC (0.0234 €) | — | 21.41 | 0.011 (n=26) | REJECTED | reliability_not_demonstrated |
| 66505007 | cbBTC→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→cbBTC | 0.000209 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0183 €) | — | 21.49 | 0.011 (n=26) | REJECTED | reliability_not_demonstrated |
| 66505007 | USDC→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→USDC | 9.415631 USDC | 0.023570 USDC | 0.000000 USDC | 0.003873 USDC | 0.019697 USDC (0.0181 €) | — | 20.92 | 0.011 (n=26) | REJECTED | reliability_not_demonstrated |
| 66505007 | USDC→[aerodrome_slipstream]→cbBTC→[uniswap_v3]→USDC | 9.415631 USDC | 0.021562 USDC | 0.000000 USDC | 0.003873 USDC | 0.017689 USDC (0.0163 €) | — | 18.79 | 0.054 (n=39) | REJECTED | p_lower_below_threshold(0.05<0.75) |
| 66505007 | cbBTC→[uniswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000204 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0162 €) | — | 19.56 | 0.054 (n=39) | REJECTED | p_lower_below_threshold(0.05<0.75) |
| 66505007 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→WETH | 0.006723 WETH | 0.000014 WETH | 0.000000 WETH | 0.000004 WETH | 0.000010 WETH (0.0122 €) | 0.000010 WETH | 14.84 | 0.173 (n=256) | REJECTED | p_lower_below_threshold(0.17<0.75) |
| 66505007 | cbBTC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000204 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0122 €) | — | 14.67 | 0.173 (n=256) | REJECTED | p_lower_below_threshold(0.17<0.75) |
| 66505007 | USDC→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 8.532843 USDC | 0.018412 USDC | 0.000000 USDC | 0.005171 USDC | 0.013241 USDC (0.0122 €) | — | 15.52 | 0.173 (n=256) | REJECTED | p_lower_below_threshold(0.17<0.75) |
| 66505007 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 8.532843 USDC | 0.017657 USDC | 0.000000 USDC | 0.005171 USDC | 0.012486 USDC (0.0115 €) | — | 14.63 | 0.173 (n=256) | REJECTED | p_lower_below_threshold(0.17<0.75) |
| 66505007 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.006346 WETH | 0.000013 WETH | 0.000000 WETH | 0.000004 WETH | 0.000009 WETH (0.0115 €) | 0.000009 WETH | 14.76 | 0.173 (n=256) | REJECTED | sim_below_estimate(12583219246217<13255605062537), p_lower_below_threshold(0.17<0.75) |
| 66505007 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000165 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0114 €) | — | 16.95 | 0.173 (n=256) | REJECTED | p_lower_below_threshold(0.17<0.75) |
| 66505007 | USDC→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→WETH→[sushiswap_v3]→USDC | 8.065399 USDC | 0.016762 USDC | 0.000000 USDC | 0.005171 USDC | 0.011591 USDC (0.0107 €) | — | 14.37 | 0.126 (n=170) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 66505007 | WETH→[sushiswap_v3]→USDC→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→WETH | 0.006090 WETH | 0.000013 WETH | 0.000000 WETH | 0.000004 WETH | 0.000009 WETH (0.0106 €) | 0.000009 WETH | 14.28 | 0.126 (n=170) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 66505007 | cbBTC→[aerodrome_slipstream]→WETH→[sushiswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000204 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0106 €) | — | 12.71 | 0.126 (n=170) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 66505007 | cbBTC→[pancakeswap_v3]→WETH→[sushiswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000169 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0102 €) | — | 14.82 | 0.173 (n=256) | REJECTED | p_lower_below_threshold(0.17<0.75) |

## Fiabilité et décision
- Observations ghost : 9044 ; taux observé 0.245 ; borne inférieure crédible (0.9) 0.239 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.9% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
