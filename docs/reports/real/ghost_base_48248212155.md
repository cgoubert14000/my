# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-09T10:34:32+00:00 ; durée 196.13 min ; blocs 68051614 → 68110434 (10037 vus)

## Connexion
- Requêtes RPC : 107734 ; erreurs : 234 ; latence p50/p95 : 353.2/1,420.3 ms
- Rafraîchissements d'état : 10031 ; âge des données au dernier bloc : 8.59 s ; changements de frais LP observés (pools à frais dynamiques) : 6336
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 42962 ; cycles déclenchés par événement : 6928 ; avance médiane sur le rafraîchissement multicall : 265 ms
- Gaz : base fee 0.007638 gwei ; prix ETH (pool le plus profond) : 1,449.15 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 380 pools, 229 jetons, 10658 routes
- Par DEX : uniswap_v3 111, aerodrome 152, aerodrome_slipstream 80, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 132 (rejetés 2) → 537 jetons ; pools candidats 3511 (énumérés 231, par paires 0), mesurés 382, sous le plancher de 10000.0 $ : 2 → gardés 380 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1431.707464, 'cbBTC': 47982.773042, 'AERO': 0.312074}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 73,172,773 | 1,449.153298 | 68110458 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,737,693 | 0.029693 | 68110458 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,411,291 | 0.029765 | 68110458 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,198,479 | 62.888016 | 68110458 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,161,205 | 0.000021 | 68110458 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,097,091 | 1,445.835047 | 68110458 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,975,511 | 0.029695 | 68110458 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,567,523 | 0.999195 | 68110458 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,486,945 | 1,446.385437 | 68110458 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,304,855 | 3.225598 | 68110458 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,200,437 | 40,576.264118 | 68110458 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 146 | 1,833,438 | 1,446.038489 | 68110458 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,609,301 | 0.000021 | 68110458 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,358,219 | 0.856509 | 68110458 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2505 | 1,351,423 | 0.029753 | 68110458 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome | WETH/FAI | 10000 | 1,350,621 | 1,165,818.879168 | 68110458 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,141,880 | 13.431769 | 68110458 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,081,827 | 0.000000 | 68110458 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,062,426 | 62.541379 | 68110458 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/cbBTC | 448 | 1,056,536 | 0.000021 | 68110458 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/VVV | 3000 | 1,051,503 | 0.043438 | 68110458 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,039,032 | 1,449.329069 | 68110458 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,033,483 | 90.977327 | 68110458 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 923,919 | 0.005648 | 68110458 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 871,580 | 444.902550 | 68110458 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 823,331 | 14,960.795053 | 68110458 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 758,371 | 4,657.242065 | 68110458 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | XDP/USDC | 100 | 753,783 | 0.014502 | 68110458 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/doginme | 10000 | 753,179 | 32,089,647.875861 | 68110458 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 715,871 | 0.000021 | 68110458 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 677,479 | 524,211.987543 | 68110458 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 676,249 | 20,971,044.722508 | 68110458 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 666,750 | 78.405476 | 68110458 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 666,671 | 0.000000 | 68110458 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | QUID/USDC | 100 | 636,158 | 0.036649 | 68110458 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 636,128 | 0.001636 | 68110458 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | ELSA/USDC | 100 | 634,618 | 0.105061 | 68110458 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4555 | 596,607 | 32.484096 | 68110458 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 492,526 | 1,175.998384 | 68110458 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 489,635 | 0.801173 | 68110458 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 478,858 | 4,406,651.553979 | 68110458 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 467,671 | 0.269413 | 68110458 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome | WETH/USDC | 3000 | 458,146 | 1,449.160568 | 68110458 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 447,881 | 0.025003 | 68110458 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 8 | 435,964 | 1.001767 | 68110458 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 432,486 | 1,445.757984 | 68110458 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome_slipstream | WETH/BRETT | 4040 | 425,293 | 526,185.468016 | 68110458 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| aerodrome | WETH/AERO | 10000 | 411,171 | 4,624.500726 | 68110458 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 358,203 | 373.164864 | 68110458 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 353,367 | 1.888912 | 68110458 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 324,599 | 0.000006 | 68110458 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 321,027 | 1.001804 | 68110458 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/MAI (stable) | 3000 | 317,275 | 1.340043 | 68110458 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 312,764 | 0.040676 | 68110458 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 300,925 | 5,672.541153 | 68110458 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 283,402 | 2,898,003.040171 | 68110458 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2700 | 278,466 | 62.926233 | 68110458 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,354 | 31.371394 | 68110458 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,765 | 0.700567 | 68110458 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 252,242 | 0.002809 | 68110458 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 16958 ; routes examinées : 180738364 ; candidats optimisés : 428166 ; net attendu > 0 : 96 ; dernier cycle 1688.7 ms
- Rejets (moteur) : {'spread_below_threshold': 176006626, 'liquidity_below_min': 2563582, 'negative_expected_net': 428070, 'unquotable': 64937, 'borrow_bound_too_small': 26836, 'cycle_budget_exhausted': 1778}
- Enregistrements de la session : 289150 ; net attendu > 0 : 96 ; simulés (eth_call de la vraie tx) : 3 (ok 2, échec 1) ; étiquettes ghost N+1 : 1/3 positives
- Décisions : {'REJECTED': 289150} ; motifs de rejet : {'below_safety_margin': 93, 'negative_expected_net': 289054, 'p_lower_below_threshold': 95, 'reliability_not_demonstrated': 1, 'simulation_failed': 1, 'stale_data': 3}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 68081810 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 339.987667 USDC | 0.060830 USDC | 0.000000 USDC | 0.003243 USDC | 0.057587 USDC (0.0530 €) | — | 1.69 | 0.126 (n=406) | REJECTED | below_safety_margin(57587<67997), p_lower_below_threshold(0.13<0.75) |
| 68081810 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.235866 WETH | 0.000042 WETH | 0.000000 WETH | 0.000002 WETH | 0.000040 WETH (0.0529 €) | — | 1.69 | 0.126 (n=406) | REJECTED | below_safety_margin(39906792244382<47173240408495), p_lower_below_threshold(0.13<0.75) |
| 68098354 | USDC→[pancakeswap_v3]→ICNT→[uniswap_v3]→USDC | 51.631663 USDC | 0.030974 USDC | 0.000000 USDC | 0.003233 USDC | 0.027741 USDC (0.0255 €) | 0.027741 USDC | 5.37 | 0.085 (n=537) | REJECTED | stale_data(4855ms>4000.0), p_lower_below_threshold(0.08<0.75) |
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
| 68086646 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 78.146939 USDC | 0.010789 USDC | 0.000000 USDC | 0.003242 USDC | 0.007547 USDC (0.0069 €) | — | 0.97 | 0.108 (n=133) | REJECTED | below_safety_margin(7547<15629), p_lower_below_threshold(0.11<0.75) |
| 68086646 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 78.146939 USDC | 0.010789 USDC | 0.000000 USDC | 0.003242 USDC | 0.007547 USDC (0.0069 €) | — | 0.97 | 0.108 (n=133) | REJECTED | below_safety_margin(7547<15629), p_lower_below_threshold(0.11<0.75) |
| 68086646 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.054474 WETH | 0.000007 WETH | 0.000000 WETH | 0.000002 WETH | 0.000005 WETH (0.0069 €) | — | 0.96 | 0.108 (n=133) | REJECTED | below_safety_margin(5232738923280<10894710347487), p_lower_below_threshold(0.11<0.75) |
| 68086646 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.054474 WETH | 0.000007 WETH | 0.000000 WETH | 0.000002 WETH | 0.000005 WETH (0.0069 €) | — | 0.96 | 0.108 (n=133) | REJECTED | below_safety_margin(5232738923280<10894710347487), p_lower_below_threshold(0.11<0.75) |
| 68086646 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.036399 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0046 €) | — | 0.95 | 0.293 (n=1767) | REJECTED | below_safety_margin(3464008546835<7279812178017), p_lower_below_threshold(0.29<0.75) |
| 68086646 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.036399 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0046 €) | — | 0.95 | 0.293 (n=1767) | REJECTED | below_safety_margin(3464008546835<7279812178017), p_lower_below_threshold(0.29<0.75) |
| 68086646 | cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000898 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0045 €) | — | 1.11 | 0.293 (n=1767) | REJECTED | below_safety_margin(10<17), p_lower_below_threshold(0.29<0.75) |
| 68086646 | cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.000898 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0045 €) | — | 1.11 | 0.293 (n=1767) | REJECTED | below_safety_margin(10<17), p_lower_below_threshold(0.29<0.75) |
| 68086646 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 43.475671 USDC | 0.009331 USDC | 0.000000 USDC | 0.004557 USDC | 0.004774 USDC (0.0044 €) | — | 1.10 | 0.293 (n=1767) | REJECTED | below_safety_margin(4774<8695), p_lower_below_threshold(0.29<0.75) |
| 68086646 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 43.475671 USDC | 0.009331 USDC | 0.000000 USDC | 0.004557 USDC | 0.004774 USDC (0.0044 €) | — | 1.10 | 0.293 (n=1767) | REJECTED | below_safety_margin(4774<8695), p_lower_below_threshold(0.29<0.75) |
| 68079357 | USDC→[aerodrome_slipstream]→AERO→[uniswap_v3]→USDC | 19.004677 USDC | 0.007493 USDC | 0.000000 USDC | 0.003244 USDC | 0.004249 USDC (0.0039 €) | — | 2.24 | 0.102 (n=132) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.10<0.75) |

## Fiabilité et décision
- Observations ghost : 9219 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
