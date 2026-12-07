# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-07T23:50:40+00:00 ; durée 186.83 min ; blocs 67429248 → 67485280 (11374 vus)

## Connexion
- Requêtes RPC : 113333 ; erreurs : 0 ; latence p50/p95 : 421.1/1,207.3 ms
- Rafraîchissements d'état : 11374 ; âge des données au dernier bloc : 8.02 s ; changements de frais LP observés (pools à frais dynamiques) : 6043
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 16950 ; cycles déclenchés par événement : 6568 ; avance médiane sur le rafraîchissement multicall : 357 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,451.94 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 230 jetons, 11432 routes
- Par DEX : uniswap_v3 113, aerodrome 155, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3535 (énumérés 234, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1457.456073, 'cbBTC': 47718.479989, 'AERO': 0.320324}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,601,862 | 1,451.937321 | 67485303 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,323,097 | 0.030429 | 67485303 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,797,485 | 0.030469 | 67485303 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,333,182 | 60.603862 | 67485303 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,372,726 | 0.000021 | 67485303 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,207,942 | 1,448.435438 | 67485303 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,967,389 | 0.030442 | 67485303 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,516,742 | 0.996911 | 67485303 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,507,549 | 1,448.110844 | 67485303 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,346,619 | 3.170346 | 67485303 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,145,905 | 42,830.726266 | 67485303 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 231 | 1,848,140 | 1,448.235140 | 67485303 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,539,266 | 0.000021 | 67485303 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,565 | 0.853280 | 67485303 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,353,767 | 1,164,870.008324 | 67485303 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,344,851 | 0.030454 | 67485303 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,129,606 | 13.789497 | 67485303 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,102,462 | 60.201755 | 67485303 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,091,207 | 0.000000 | 67485303 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 1,079,652 | 0.041843 | 67485303 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,039,754 | 1,452.234997 | 67485303 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,035,219 | 90.672389 | 67485303 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/cbBTC | 568 | 1,034,576 | 0.000021 | 67485303 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 912,708 | 0.005579 | 67485303 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 877,123 | 434.650974 | 67485303 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 820,787 | 14,294.144776 | 67485303 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 771,705 | 4,595.174757 | 67485303 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 752,439 | 32,208,330.483055 | 67485303 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 724,727 | 0.014670 | 67485303 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 708,692 | 0.000021 | 67485303 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 691,997 | 496,947.643972 | 67485303 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 677,639 | 0.000000 | 67485303 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome | USDC/NOCK | 3000 | 650,668 | 82.328911 | 67485303 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/TOSHI | 10000 | 649,284 | 22,559,675.589414 | 67485303 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| pancakeswap_v3 | ELSA/USDC | 100 | 645,121 | 0.108609 | 67485303 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 622,462 | 0.001638 | 67485303 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 607,094 | 0.034002 | 67485303 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 567,127 | 34.391747 | 67485303 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 501,503 | 1,130.142613 | 67485303 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 491,340 | 0.802267 | 67485303 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 488,563 | 0.293780 | 67485303 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 474,622 | 4,501,274.363063 | 67485303 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 472,619 | 1,452.636887 | 67485303 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | WETH/BRETT | 4223 | 438,036 | 497,952.331895 | 67485303 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | FLOCK/USDC | 3000 | 430,146 | 0.023531 | 67485303 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| pancakeswap_v3 | WETH/USDC | 500 | 429,774 | 1,448.435438 | 67485303 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 422,163 | 4,561.190632 | 67485303 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 361,774 | 370.685785 | 67485303 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 346,272 | 1.939002 | 67485303 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,879 | 1.348427 | 67485303 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 326,837 | 0.000007 | 67485303 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 308,246 | 0.039509 | 67485303 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 300,999 | 5,691.577091 | 67485303 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/USDT | 100 | 291,130 | 1.002503 | 67485303 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/DEGEN | 3000 | 287,890 | 2,820,432.303559 | 67485303 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2772 | 283,513 | 60.633625 | 67485303 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,408 | 31.358236 | 67485303 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,829 | 0.002844 | 67485303 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67485303 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| pancakeswap_v3 | WETH/cbBTC | 500 | 235,897 | 0.030428 | 67485303 | `0xd974D59e30054cf1aBedeD0C9947B0D8Baf90029` |

## Recherche d'opportunités
- Cycles : 17941 ; routes examinées : 154286272 ; candidats optimisés : 365881 ; net attendu > 0 : 219 ; dernier cycle 268.3 ms
- Rejets (moteur) : {'spread_below_threshold': 149355657, 'liquidity_below_min': 3132096, 'negative_expected_net': 365662, 'unquotable': 287506, 'borrow_bound_too_small': 26003, 'cycle_budget_exhausted': 728}
- Enregistrements de la session : 211650 ; net attendu > 0 : 219 ; simulés (eth_call de la vraie tx) : 3 (ok 0, échec 3) ; étiquettes ghost N+1 : 0/3 positives
- Décisions : {'REJECTED': 211650} ; motifs de rejet : {'below_safety_margin': 211, 'negative_expected_net': 211431, 'p_lower_below_threshold': 194, 'reliability_not_demonstrated': 25, 'simulation_failed': 3}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 67464584 | USDC→[aerodrome_slipstream]→WETH→[uniswap_v3]→USDC | 502.416600 USDC | 0.125895 USDC | 0.000000 USDC | 0.003277 USDC | 0.122618 USDC (0.1128 €) | — | 2.44 | 0.104 (n=129) | REJECTED | p_lower_below_threshold(0.10<0.75) |
| 67464584 | WETH→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.345495 WETH | 0.000086 WETH | 0.000000 WETH | 0.000002 WETH | 0.000084 WETH (0.1126 €) | — | 2.44 | 0.104 (n=129) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.10<0.75) |
| 67464584 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 373.702455 USDC | 0.094642 USDC | 0.000000 USDC | 0.003497 USDC | 0.091145 USDC (0.0839 €) | — | 2.44 | 0.122 (n=398) | REJECTED | p_lower_below_threshold(0.12<0.75) |
| 67464584 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.257209 WETH | 0.000065 WETH | 0.000000 WETH | 0.000002 WETH | 0.000063 WETH (0.0837 €) | — | 2.43 | 0.122 (n=398) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.12<0.75) |
| 67464584 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 350.373572 USDC | 0.063049 USDC | 0.000000 USDC | 0.004384 USDC | 0.058665 USDC (0.0540 €) | — | 1.67 | 0.291 (n=1757) | REJECTED | below_safety_margin(58665<70074), p_lower_below_threshold(0.29<0.75) |
| 67464584 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.248492 WETH | 0.000043 WETH | 0.000000 WETH | 0.000003 WETH | 0.000040 WETH (0.0539 €) | — | 1.62 | 0.291 (n=1757) | REJECTED | below_safety_margin(40315636868121<49698422477275), p_lower_below_threshold(0.29<0.75) |
| 67464584 | cbBTC→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.007993 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0537 €) | — | 1.53 | 0.291 (n=1757) | REJECTED | below_safety_margin(122<159), p_lower_below_threshold(0.29<0.75) |
| 67464584 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 148.159510 USDC | 0.036045 USDC | 0.000000 USDC | 0.003497 USDC | 0.032548 USDC (0.0299 €) | — | 2.20 | 0.122 (n=398) | REJECTED | p_lower_below_threshold(0.12<0.75) |
| 67464584 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.102350 WETH | 0.000025 WETH | 0.000000 WETH | 0.000002 WETH | 0.000022 WETH (0.0299 €) | — | 2.18 | 0.122 (n=398) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.12<0.75) |
| 67464584 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.136049 WETH | 0.000020 WETH | 0.000000 WETH | 0.000003 WETH | 0.000017 WETH (0.0223 €) | — | 1.22 | 0.291 (n=1757) | REJECTED | below_safety_margin(16665560701312<27209790493888), p_lower_below_threshold(0.29<0.75) |
| 67464584 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 226.847607 USDC | 0.028472 USDC | 0.000000 USDC | 0.004384 USDC | 0.024088 USDC (0.0222 €) | — | 1.06 | 0.291 (n=1757) | REJECTED | below_safety_margin(24088<45369), p_lower_below_threshold(0.29<0.75) |
| 67464584 | cbBTC→[uniswap_v3]→USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→cbBTC | 0.003927 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0220 €) | — | 1.27 | 0.291 (n=1757) | REJECTED | below_safety_margin(50<78), p_lower_below_threshold(0.29<0.75) |
| 67437700 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.327736 WETH | 0.000019 WETH | 0.000000 WETH | 0.000003 WETH | 0.000016 WETH (0.0211 €) | — | 0.48 | 0.291 (n=1757) | REJECTED | below_safety_margin(15743512497194<65547127819611), p_lower_below_threshold(0.29<0.75) |
| 67437700 | WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→WETH | 0.327736 WETH | 0.000019 WETH | 0.000000 WETH | 0.000003 WETH | 0.000016 WETH (0.0211 €) | — | 0.48 | 0.291 (n=1757) | REJECTED | below_safety_margin(15743512497194<65547127819611), p_lower_below_threshold(0.29<0.75) |
| 67437700 | cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.009974 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0210 €) | — | 0.48 | 0.291 (n=1757) | REJECTED | below_safety_margin(48<199), p_lower_below_threshold(0.29<0.75) |
| 67437700 | cbBTC→[uniswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.009974 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0210 €) | — | 0.48 | 0.291 (n=1757) | REJECTED | below_safety_margin(48<199), p_lower_below_threshold(0.29<0.75) |
| 67437700 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 537.031621 USDC | 0.027040 USDC | 0.000000 USDC | 0.004387 USDC | 0.022653 USDC (0.0208 €) | — | 0.42 | 0.291 (n=1757) | REJECTED | below_safety_margin(22653<107406), p_lower_below_threshold(0.29<0.75) |
| 67437700 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 537.031621 USDC | 0.027040 USDC | 0.000000 USDC | 0.004387 USDC | 0.022653 USDC (0.0208 €) | — | 0.42 | 0.291 (n=1757) | REJECTED | below_safety_margin(22653<107406), p_lower_below_threshold(0.29<0.75) |
| 67465705 | USDC→[aerodrome]→AERO→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 129.740648 USDC | 0.025601 USDC | 0.000000 USDC | 0.004229 USDC | 0.021372 USDC (0.0197 €) | — | 1.65 | 0.366 (n=172) | REJECTED | below_safety_margin(21372<25948), p_lower_below_threshold(0.37<0.75) |
| 67465705 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→AERO→[uniswap_v3]→WETH | 0.089028 WETH | 0.000018 WETH | 0.000000 WETH | 0.000003 WETH | 0.000015 WETH (0.0196 €) | — | 1.64 | 0.366 (n=172) | REJECTED | below_safety_margin(14625717870651<17805683791213), p_lower_below_threshold(0.37<0.75) |
| 67437700 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.172742 WETH | 0.000016 WETH | 0.000000 WETH | 0.000002 WETH | 0.000014 WETH (0.0183 €) | — | 0.79 | 0.104 (n=129) | REJECTED | below_safety_margin(13682481167295<34548386046689), p_lower_below_threshold(0.10<0.75) |
| 67437700 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.172742 WETH | 0.000016 WETH | 0.000000 WETH | 0.000002 WETH | 0.000014 WETH (0.0183 €) | — | 0.79 | 0.104 (n=129) | REJECTED | below_safety_margin(13682481167295<34548386046689), p_lower_below_threshold(0.10<0.75) |
| 67437701 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.172740 WETH | 0.000016 WETH | 0.000000 WETH | 0.000002 WETH | 0.000014 WETH (0.0183 €) | — | 0.79 | 0.104 (n=129) | REJECTED | below_safety_margin(13682364795024<34548080430167), p_lower_below_threshold(0.10<0.75) |
| 67437701 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.172740 WETH | 0.000016 WETH | 0.000000 WETH | 0.000002 WETH | 0.000014 WETH (0.0183 €) | — | 0.79 | 0.104 (n=129) | REJECTED | below_safety_margin(13682364795024<34548080430167), p_lower_below_threshold(0.10<0.75) |
| 67437700 | USDC→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 248.633820 USDC | 0.023133 USDC | 0.000000 USDC | 0.003279 USDC | 0.019854 USDC (0.0183 €) | — | 0.80 | 0.104 (n=129) | REJECTED | below_safety_margin(19854<49726), p_lower_below_threshold(0.10<0.75) |

## Fiabilité et décision
- Observations ghost : 9164 ; taux observé 0.249 ; borne inférieure crédible (0.9) 0.243 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.3% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
