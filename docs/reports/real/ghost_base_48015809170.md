# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-08T10:59:04+00:00 ; durée 164.63 min ; blocs 67636437 → 67685812 (5072 vus)

## Connexion
- Requêtes RPC : 108823 ; erreurs : 27 ; latence p50/p95 : 85.1/856.3 ms
- Rafraîchissements d'état : 5072 ; âge des données au dernier bloc : 6.51 s ; changements de frais LP observés (pools à frais dynamiques) : 5601
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 5789 ; cycles déclenchés par événement : 1503 ; avance médiane sur le rafraîchissement multicall : 130 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,444.28 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 228 jetons, 11724 routes
- Par DEX : uniswap_v3 112, aerodrome 153, aerodrome_slipstream 81, pancakeswap_v3 28, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 132 (rejetés 2) → 537 jetons ; pools candidats 3517 (énumérés 233, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1439.170083, 'cbBTC': 47566.694799, 'AERO': 0.314484}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,603,213 | 1,444.276506 | 67685836 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,285,427 | 0.030492 | 67685836 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,709,088 | 0.030414 | 67685836 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,173,971 | 62.962414 | 67685836 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,360,688 | 0.000021 | 67685836 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,113,198 | 1,447.483977 | 67685836 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,948,212 | 0.030494 | 67685836 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,491,302 | 0.999931 | 67685836 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,482,209 | 1,448.254765 | 67685836 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,331,095 | 3.208118 | 67685836 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,172,713 | 41,338.731862 | 67685836 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 162 | 1,829,789 | 1,448.000553 | 67685836 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,527,877 | 0.000021 | 67685836 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,360,245 | 0.854543 | 67685836 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,350,235 | 1,158,647.254118 | 67685836 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2525 | 1,335,468 | 0.030429 | 67685836 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,139,614 | 13.493074 | 67685836 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,091,761 | 0.000000 | 67685836 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,085,663 | 62.767317 | 67685836 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,049,921 | 0.043510 | 67685836 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,037,049 | 1,444.270824 | 67685836 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,033,733 | 90.933215 | 67685836 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 472 | 1,028,134 | 0.000021 | 67685836 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 915,790 | 0.005638 | 67685836 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 876,145 | 425.702938 | 67685836 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 822,193 | 13,983.571175 | 67685836 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 763,155 | 4,639.374452 | 67685836 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 752,221 | 31,944,761.395486 | 67685836 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 724,677 | 0.014219 | 67685836 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 703,905 | 0.000021 | 67685836 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 689,945 | 493,820.935567 | 67685836 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 682,977 | 0.000000 | 67685836 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 651,695 | 22,218,054.178038 | 67685836 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 641,310 | 84.749205 | 67685836 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 635,188 | 0.105327 | 67685836 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| pancakeswap_v3 | QUID/USDC | 100 | 621,989 | 0.035330 | 67685836 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 621,912 | 0.001660 | 67685836 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| aerodrome_slipstream | USDC/SAPIEN | 4505 | 549,550 | 35.799520 | 67685836 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 521,086 | 1,073.369325 | 67685836 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 487,989 | 0.801168 | 67685836 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 477,228 | 0.280604 | 67685836 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 467,709 | 4,586,980.058394 | 67685836 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 459,595 | 1,448.138584 | 67685836 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 441,560 | 0.024424 | 67685836 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | WETH/BRETT | 4049 | 437,149 | 493,167.001163 | 67685836 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 428,105 | 1,447.583064 | 67685836 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 411,590 | 4,620.354572 | 67685836 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 361,475 | 367.358310 | 67685836 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 351,843 | 1.889463 | 67685836 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,686 | 1.349301 | 67685836 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 323,475 | 0.000007 | 67685836 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 321,435 | 1.002050 | 67685836 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 319,028 | 0.042321 | 67685836 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 301,186 | 5,624.659553 | 67685836 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 289,263 | 2,766,812.275616 | 67685836 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2706 | 278,686 | 62.945428 | 67685836 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,605 | 31.310120 | 67685836 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,583 | 0.002839 | 67685836 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67685836 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/ADS | 3000 | 234,729 | 5,211.865794 | 67685836 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |

## Recherche d'opportunités
- Cycles : 6574 ; routes examinées : 77073576 ; candidats optimisés : 67970 ; net attendu > 0 : 66 ; dernier cycle 1743.0 ms
- Rejets (moteur) : {'spread_below_threshold': 75233919, 'liquidity_below_min': 1039790, 'negative_expected_net': 67904, 'cycle_budget_exhausted': 7197, 'borrow_bound_too_small': 6810, 'unquotable': 4552}
- Enregistrements de la session : 25729 ; net attendu > 0 : 66 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 25729} ; motifs de rejet : {'below_safety_margin': 66, 'negative_expected_net': 25663, 'p_lower_below_threshold': 64, 'reliability_not_demonstrated': 2}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.210146 WETH | 0.000029 WETH | 0.000000 WETH | 0.000003 WETH | 0.000026 WETH (0.0343 €) | — | 1.23 | 0.292 (n=1762) | REJECTED | below_safety_margin(25868212394196<42029266671782), p_lower_below_threshold(0.29<0.75) |
| 67681286 | USDC→[uniswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 298.346936 USDC | 0.041664 USDC | 0.000000 USDC | 0.004383 USDC | 0.037281 USDC (0.0343 €) | — | 1.25 | 0.292 (n=1762) | REJECTED | below_safety_margin(37281<59669), p_lower_below_threshold(0.29<0.75) |
| 67681286 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.005857 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0340 €) | — | 1.33 | 0.292 (n=1762) | REJECTED | below_safety_margin(78<117), p_lower_below_threshold(0.29<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.181475 WETH | 0.000025 WETH | 0.000000 WETH | 0.000003 WETH | 0.000022 WETH (0.0295 €) | — | 1.22 | 0.377 (n=686) | REJECTED | below_safety_margin(22208972638027<36294915198048), p_lower_below_threshold(0.38<0.75) |
| 67681286 | USDC→[uniswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 258.518241 USDC | 0.036398 USDC | 0.000000 USDC | 0.004383 USDC | 0.032015 USDC (0.0295 €) | — | 1.24 | 0.377 (n=686) | REJECTED | below_safety_margin(32015<51703), p_lower_below_threshold(0.38<0.75) |
| 67681286 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.005632 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0292 €) | — | 1.19 | 0.377 (n=686) | REJECTED | below_safety_margin(67<112), p_lower_below_threshold(0.38<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→WETH | 0.201701 WETH | 0.000024 WETH | 0.000000 WETH | 0.000003 WETH | 0.000021 WETH (0.0282 €) | — | 1.05 | 0.377 (n=686) | REJECTED | below_safety_margin(21234105817761<40340269310043), p_lower_below_threshold(0.38<0.75) |
| 67681286 | USDC→[uniswap_v3]→cbBTC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 290.657193 USDC | 0.034889 USDC | 0.000000 USDC | 0.004383 USDC | 0.030506 USDC (0.0281 €) | — | 1.05 | 0.377 (n=686) | REJECTED | below_safety_margin(30506<58131), p_lower_below_threshold(0.38<0.75) |
| 67681286 | cbBTC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→cbBTC | 0.005395 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0279 €) | — | 1.19 | 0.377 (n=686) | REJECTED | below_safety_margin(64<107), p_lower_below_threshold(0.38<0.75) |
| 67681286 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 89.858672 USDC | 0.013481 USDC | 0.000000 USDC | 0.004383 USDC | 0.009098 USDC (0.0084 €) | — | 1.01 | 0.292 (n=1762) | REJECTED | below_safety_margin(9098<17971), p_lower_below_threshold(0.29<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.062159 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0083 €) | — | 1.01 | 0.292 (n=1762) | REJECTED | below_safety_margin(6288132767730<12431879575612), p_lower_below_threshold(0.29<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.065419 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0083 €) | — | 0.96 | 0.292 (n=1762) | REJECTED | below_safety_margin(6278146684835<13083731704094), p_lower_below_threshold(0.29<0.75) |
| 67681286 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.001789 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0083 €) | — | 1.06 | 0.292 (n=1762) | REJECTED | below_safety_margin(19<35), p_lower_below_threshold(0.29<0.75) |
| 67681286 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→cbBTC | 0.001857 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0083 €) | — | 1.02 | 0.292 (n=1762) | REJECTED | below_safety_margin(19<37), p_lower_below_threshold(0.29<0.75) |
| 67681286 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→USDC | 80.367942 USDC | 0.013118 USDC | 0.000000 USDC | 0.004383 USDC | 0.008735 USDC (0.0080 €) | — | 1.09 | 0.292 (n=1762) | REJECTED | below_safety_margin(8735<16073), p_lower_below_threshold(0.29<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→WETH | 0.064647 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0078 €) | — | 0.91 | 0.377 (n=686) | REJECTED | below_safety_margin(5885532951279<12929360705157), p_lower_below_threshold(0.38<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH | 0.065419 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0077 €) | — | 0.88 | 0.292 (n=1762) | REJECTED | below_safety_margin(5770784768895<13083731704094), p_lower_below_threshold(0.29<0.75) |
| 67681286 | USDC→[aerodrome_slipstream]→cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 104.453235 USDC | 0.012658 USDC | 0.000000 USDC | 0.004383 USDC | 0.008275 USDC (0.0076 €) | — | 0.79 | 0.377 (n=686) | REJECTED | below_safety_margin(8275<20890), p_lower_below_threshold(0.38<0.75) |
| 67681286 | USDC→[pancakeswap_v3]→cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC | 82.155978 USDC | 0.012617 USDC | 0.000000 USDC | 0.004383 USDC | 0.008234 USDC (0.0076 €) | — | 1.00 | 0.292 (n=1762) | REJECTED | below_safety_margin(8234<16431), p_lower_below_threshold(0.29<0.75) |
| 67681286 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→cbBTC | 0.001661 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0074 €) | — | 1.02 | 0.292 (n=1762) | REJECTED | below_safety_margin(17<33), p_lower_below_threshold(0.29<0.75) |
| 67681286 | cbBTC→[aerodrome_slipstream]→WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→cbBTC | 0.001627 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0074 €) | — | 1.04 | 0.377 (n=686) | REJECTED | below_safety_margin(17<32), p_lower_below_threshold(0.38<0.75) |
| 67669860 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.152182 WETH | 0.000007 WETH | 0.000000 WETH | 0.000002 WETH | 0.000005 WETH (0.0066 €) | — | 0.33 | 0.121 (n=402) | REJECTED | below_safety_margin(5002210556033<30436331492190), p_lower_below_threshold(0.12<0.75) |
| 67669860 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 216.325572 USDC | 0.010436 USDC | 0.000000 USDC | 0.003252 USDC | 0.007184 USDC (0.0066 €) | — | 0.33 | 0.121 (n=402) | REJECTED | below_safety_margin(7184<43265), p_lower_below_threshold(0.12<0.75) |
| 67681286 | WETH→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→cbBTC→[uniswap_v3]→WETH | 0.067667 WETH | 0.000008 WETH | 0.000000 WETH | 0.000003 WETH | 0.000005 WETH (0.0062 €) | — | 0.69 | 0.377 (n=686) | REJECTED | below_safety_margin(4690966582066<13533369165055), p_lower_below_threshold(0.38<0.75) |
| 67681286 | USDC→[aerodrome_slipstream]→cbBTC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 81.616811 USDC | 0.011054 USDC | 0.000000 USDC | 0.004383 USDC | 0.006671 USDC (0.0061 €) | — | 0.82 | 0.377 (n=686) | REJECTED | below_safety_margin(6671<16323), p_lower_below_threshold(0.38<0.75) |

## Fiabilité et décision
- Observations ghost : 9175 ; taux observé 0.249 ; borne inférieure crédible (0.9) 0.244 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.4% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
