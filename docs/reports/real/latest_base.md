# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T17:39:27+00:00 ; durée 39.48 min ; blocs 66498083 → 66509938 (2352 vus)

## Connexion
- Requêtes RPC : 22394 ; erreurs : 0 ; latence p50/p95 : 473.0/1,552.1 ms
- Rafraîchissements d'état : 2352 ; âge des données au dernier bloc : 4.61 s ; changements de frais LP observés (pools à frais dynamiques) : 3652
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 8315 ; cycles déclenchés par événement : 1431 ; avance médiane sur le rafraîchissement multicall : 303 ms
- Gaz : base fee 0.005290 gwei ; prix ETH (pool le plus profond) : 1,361.45 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 364 pools, 218 jetons, 11282 routes
- Par DEX : uniswap_v3 108, aerodrome 147, aerodrome_slipstream 76, pancakeswap_v3 25, uniswap_v2 7, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 125 (rejetés 2) → 530 jetons ; pools candidats 3479 (énumérés 223, par paires 0), mesurés 366, sous le plancher de 10000.0 $ : 2 → gardés 364 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1309.965849, 'cbBTC': 43337.446352, 'AERO': 0.294726}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 67,866,574 | 1,361.445842 | 66509938 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,983,816 | 0.030654 | 66509938 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,158,122 | 56.397666 | 66509938 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,668,839 | 0.030580 | 66509938 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,050,986 | 0.000022 | 66509938 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,007,606 | 1,363.727407 | 66509938 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,779,124 | 0.030649 | 66509938 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,363,538 | 3.264322 | 66509938 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 204 | 2,337,498 | 0.997950 | 66509938 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,275,994 | 1,363.950602 | 66509938 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | WETH/KTA | 3000 | 2,011,565 | 42,857.556034 | 66509938 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 712 | 1,719,227 | 1,362.961416 | 66509938 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,465,317 | 0.853660 | 66509938 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2585 | 1,268,084 | 0.030597 | 66509938 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,267,216 | 1,168,875.775895 | 66509938 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,096,597 | 14.855036 | 66509938 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,047,741 | 0.000000 | 66509938 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 1,044,472 | 0.041539 | 66509938 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| aerodrome | USDC/SEND | 3000 | 1,040,849 | 89.694044 | 66509938 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | WETH/VVV | 10000 | 1,032,760 | 56.072076 | 66509938 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v2 | WETH/USDC | 3000 | 1,011,020 | 1,360.950711 | 66509938 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 958,773 | 0.000022 | 66509938 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/cbBTC | 3000 | 892,707 | 0.000023 | 66509938 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | CLANKER/WETH | 10000 | 864,507 | 0.005684 | 66509938 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 823,583 | 430.072191 | 66509938 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 768,485 | 14,054.048934 | 66509938 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 744,651 | 4,430.139537 | 66509938 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 725,088 | 29,898,547.174777 | 66509938 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 720,351 | 0.000022 | 66509938 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | DRB/WETH | 10000 | 658,665 | 0.000000 | 66509938 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome | USDC/NOCK | 3000 | 651,650 | 100.907916 | 66509938 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 637,737 | 521,258.746172 | 66509938 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 618,858 | 21,936,860.000377 | 66509938 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | XDP/USDC | 100 | 618,266 | 0.010899 | 66509938 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 587,099 | 0.001682 | 66509938 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 572,819 | 0.031166 | 66509938 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 553,480 | 1,359.589587 | 66509938 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| pancakeswap_v3 | ELSA/USDC | 100 | 541,237 | 0.079800 | 66509938 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4540 | 503,134 | 39.393631 | 66509938 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 459,849 | 0.806252 | 66509938 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 442,302 | 4,537,347.450053 | 66509938 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 411,611 | 1,023.361230 | 66509938 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | WETH/USDC | 500 | 406,714 | 1,364.296169 | 66509938 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 403,699 | 4,445.847767 | 66509938 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4112 | 400,446 | 525,377.443407 | 66509938 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | FLOCK/USDC | 3000 | 391,138 | 0.020608 | 66509938 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | TIG/USDC | 10000 | 388,161 | 0.189963 | 66509938 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | USDC/MAI (stable) | 3000 | 345,761 | 1.346844 | 66509938 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/UNI | 10000 | 337,219 | 356.693223 | 66509938 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 310,986 | 0.000007 | 66509938 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 308,699 | 1.639147 | 66509938 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 298,014 | 0.036930 | 66509938 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 289,572 | 1.002207 | 66509938 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/SPX | 10000 | 273,774 | 6,048.971454 | 66509938 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/REPPO | 3000 | 270,972 | 154.145651 | 66509938 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome_slipstream | WETH/VVV | 2784 | 267,136 | 56.409956 | 66509938 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/DEGEN | 3000 | 264,979 | 2,779,314.688469 | 66509938 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome | USDC/TALNT | 3000 | 257,223 | 31.159867 | 66509938 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,729 | 0.699999 | 66509938 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 246,991 | 0.002693 | 66509938 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 3782 ; routes examinées : 42668524 ; candidats optimisés : 30983 ; net attendu > 0 : 150 ; dernier cycle 256.8 ms
- Rejets (moteur) : {'spread_below_threshold': 40645273, 'liquidity_below_min': 1296160, 'negative_expected_net': 30833, 'borrow_bound_too_small': 4795, 'cycle_budget_exhausted': 817}
- Enregistrements de la session : 8935 ; net attendu > 0 : 143 ; simulés (eth_call de la vraie tx) : 9 (ok 9, échec 0) ; étiquettes ghost N+1 : 3/9 positives
- Décisions : {'REJECTED': 8935} ; motifs de rejet : {'below_safety_margin': 55, 'negative_expected_net': 8792, 'p_lower_below_threshold': 131, 'reliability_not_demonstrated': 12, 'sim_below_estimate': 1}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66505007 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 96.063868 USDC | 0.142576 USDC | 0.000000 USDC | 0.003873 USDC | 0.138703 USDC (0.1276 €) | — | 14.44 | 0.011 (n=124) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 66505007 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.002121 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000003 cbBTC (0.1271 €) | — | 14.76 | 0.011 (n=124) | REJECTED | p_lower_below_threshold(0.01<0.75) |
| 66505007 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→USDC | 81.767370 USDC | 0.095020 USDC | 0.000000 USDC | 0.003873 USDC | 0.091147 USDC (0.0839 €) | — | 11.15 | 0.054 (n=39) | REJECTED | p_lower_below_threshold(0.05<0.75) |
| 66505007 | cbBTC→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.001772 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0837 €) | — | 11.62 | 0.054 (n=39) | REJECTED | p_lower_below_threshold(0.05<0.75) |
| 66505007 | USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→USDC | 79.209170 USDC | 0.086534 USDC | 0.000000 USDC | 0.003873 USDC | 0.082661 USDC (0.0760 €) | — | 10.44 | 0.054 (n=39) | REJECTED | p_lower_below_threshold(0.05<0.75) |
| 66505007 | cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→cbBTC | 0.001746 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0760 €) | — | 10.71 | 0.054 (n=39) | REJECTED | p_lower_below_threshold(0.05<0.75) |
| 66507284 | WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.067624 WETH | 0.000033 WETH | 0.000000 WETH | 0.000005 WETH | 0.000028 WETH (0.0350 €) | 0.000028 WETH | 4.17 | 0.205 (n=145) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 66507284 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC | 0.001955 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0350 €) | — | 4.40 | 0.205 (n=145) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 66507284 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→USDC | 94.983445 USDC | 0.044754 USDC | 0.000000 USDC | 0.006869 USDC | 0.037885 USDC (0.0349 €) | — | 3.99 | 0.205 (n=145) | REJECTED | p_lower_below_threshold(0.20<0.75) |
| 66507284 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.110592 WETH | 0.000033 WETH | 0.000000 WETH | 0.000005 WETH | 0.000028 WETH (0.0347 €) | 0.000028 WETH | 2.52 | 0.137 (n=56) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66507284 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 149.132608 USDC | 0.044807 USDC | 0.000000 USDC | 0.007190 USDC | 0.037617 USDC (0.0346 €) | — | 2.52 | 0.137 (n=56) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66507284 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.003239 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0346 €) | — | 2.62 | 0.137 (n=56) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66498282 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.124217 WETH | 0.000029 WETH | 0.000000 WETH | 0.000003 WETH | 0.000026 WETH (0.0312 €) | 0.000026 WETH | 2.08 | 0.145 (n=53) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66498282 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 161.907071 USDC | 0.038198 USDC | 0.000000 USDC | 0.004392 USDC | 0.033806 USDC (0.0311 €) | 0.033806 USDC | 2.09 | 0.145 (n=53) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66498282 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.003628 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0310 €) | 0.000001 cbBTC | 2.15 | 0.145 (n=53) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66507284 | cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.002373 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0309 €) | — | 3.20 | 0.238 (n=1360) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66507284 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.081706 WETH | 0.000030 WETH | 0.000000 WETH | 0.000005 WETH | 0.000025 WETH (0.0308 €) | 0.000025 WETH | 3.03 | 0.238 (n=1360) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66507284 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 104.548158 USDC | 0.040545 USDC | 0.000000 USDC | 0.007190 USDC | 0.033355 USDC (0.0307 €) | — | 3.19 | 0.238 (n=1360) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 66505007 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.000231 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0236 €) | — | 25.12 | 0.011 (n=26) | REJECTED | reliability_not_demonstrated |
| 66505007 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 11.899621 USDC | 0.029355 USDC | 0.000000 USDC | 0.003873 USDC | 0.025482 USDC (0.0234 €) | — | 21.41 | 0.011 (n=26) | REJECTED | reliability_not_demonstrated |
| 66507284 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.104182 WETH | 0.000023 WETH | 0.000000 WETH | 0.000006 WETH | 0.000018 WETH (0.0221 €) | — | 1.71 | 0.288 (n=1741) | REJECTED | below_safety_margin(17771657809793<20836321467431), p_lower_below_threshold(0.29<0.75) |
| 66507284 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 123.213037 USDC | 0.031394 USDC | 0.000000 USDC | 0.007543 USDC | 0.023851 USDC (0.0219 €) | — | 1.94 | 0.288 (n=1741) | REJECTED | below_safety_margin(23851<24642), p_lower_below_threshold(0.29<0.75) |
| 66507284 | cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.002644 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0216 €) | — | 2.00 | 0.288 (n=1741) | REJECTED | p_lower_below_threshold(0.29<0.75) |
| 66507284 | USDC→[pancakeswap_v3]→cbBTC→[uniswap_v3]→WETH→[aerodrome]→USDC | 73.141142 USDC | 0.028239 USDC | 0.000000 USDC | 0.006869 USDC | 0.021370 USDC (0.0197 €) | — | 2.92 | 0.359 (n=170) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 66507284 | cbBTC→[uniswap_v3]→WETH→[aerodrome]→USDC→[pancakeswap_v3]→cbBTC | 0.001600 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0195 €) | — | 3.00 | 0.359 (n=170) | REJECTED | p_lower_below_threshold(0.36<0.75) |

## Fiabilité et décision
- Observations ghost : 9047 ; taux observé 0.245 ; borne inférieure crédible (0.9) 0.239 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.9% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
