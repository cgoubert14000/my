# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-07T22:55:19+00:00 ; durée 131.47 min ; blocs 67429248 → 67468689 (7944 vus)

## Connexion
- Requêtes RPC : 82591 ; erreurs : 0 ; latence p50/p95 : 413.8/1,254.5 ms
- Rafraîchissements d'état : 7944 ; âge des données au dernier bloc : 4.38 s ; changements de frais LP observés (pools à frais dynamiques) : 4085
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 11517 ; cycles déclenchés par événement : 4595 ; avance médiane sur le rafraîchissement multicall : 361 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,456.75 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 383 pools, 230 jetons, 11432 routes
- Par DEX : uniswap_v3 113, aerodrome 155, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 134 (rejetés 2) → 539 jetons ; pools candidats 3535 (énumérés 234, par paires 0), mesurés 385, sous le plancher de 10000.0 $ : 2 → gardés 383 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1457.456073, 'cbBTC': 47718.479989, 'AERO': 0.320324}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 72,774,701 | 1,456.752466 | 67468689 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 19,354,524 | 0.030456 | 67468689 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 7,819,144 | 0.030469 | 67468689 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,384,336 | 60.033361 | 67468689 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,381,429 | 0.000021 | 67468689 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,221,119 | 1,455.285906 | 67468689 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,975,408 | 0.030461 | 67468689 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,522,141 | 0.996942 | 67468689 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,498,227 | 1,454.704623 | 67468689 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,364,266 | 3.131174 | 67468689 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,157,399 | 42,657.107544 | 67468689 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 239 | 1,853,886 | 1,454.896854 | 67468689 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,536,908 | 0.000021 | 67468689 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,359,565 | 0.853279 | 67468689 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,358,256 | 1,164,870.008324 | 67468689 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,348,605 | 0.030454 | 67468689 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,127,502 | 13.853407 | 67468689 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | WETH/VVV | 10000 | 1,100,995 | 59.610265 | 67468689 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,094,826 | 0.000000 | 67468689 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | USDC/VVV | 3000 | 1,090,852 | 0.041208 | 67468689 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,041,468 | 1,456.394746 | 67468689 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,036,545 | 0.000021 | 67468689 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| aerodrome | USDC/SEND | 3000 | 1,035,219 | 90.672389 | 67468689 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | CLANKER/WETH | 10000 | 903,667 | 0.005528 | 67468689 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 880,021 | 434.660137 | 67468689 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 822,945 | 14,266.044258 | 67468689 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 780,031 | 4,547.377750 | 67468689 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 750,313 | 32,393,067.427845 | 67468689 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | XDP/USDC | 100 | 727,417 | 0.014777 | 67468689 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 710,087 | 0.000021 | 67468689 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/BRETT | 10000 | 694,713 | 496,125.404896 | 67468689 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | DRB/WETH | 10000 | 684,139 | 0.000000 | 67468689 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/TOSHI | 10000 | 651,438 | 22,559,658.377449 | 67468689 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 648,388 | 82.909015 | 67468689 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| pancakeswap_v3 | ELSA/USDC | 100 | 648,187 | 0.109629 | 67468689 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 622,457 | 0.001631 | 67468689 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 605,346 | 0.033850 | 67468689 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome_slipstream | USDC/SAPIEN | 4540 | 567,214 | 34.384055 | 67468689 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/MORPHO | 3000 | 503,968 | 1,127.255398 | 67468689 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | WETH/wstETH | 3000 | 492,969 | 0.802267 | 67468689 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 489,822 | 0.295290 | 67468689 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 476,198 | 4,501,206.775261 | 67468689 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/USDC | 3000 | 473,402 | 1,459.057623 | 67468689 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 439,865 | 499,164.191733 | 67468689 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 431,046 | 1,455.132017 | 67468689 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | FLOCK/USDC | 3000 | 430,109 | 0.023528 | 67468689 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 425,500 | 4,517.834658 | 67468689 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | WETH/UNI | 10000 | 362,974 | 370.685705 | 67468689 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 345,471 | 1.955570 | 67468689 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 329,911 | 0.000007 | 67468689 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,879 | 1.348427 | 67468689 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 308,430 | 0.039556 | 67468689 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 301,997 | 5,691.577091 | 67468689 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | USDC/USDT | 100 | 300,467 | 1.002504 | 67468689 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | WETH/DEGEN | 3000 | 288,416 | 2,828,463.084034 | 67468689 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2721 | 285,331 | 60.059508 | 67468689 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,408 | 31.358236 | 67468689 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome_slipstream | SPS/USDC | 3000 | 253,916 | 0.002846 | 67468689 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,755 | 0.700521 | 67468689 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| uniswap_v3 | WETH/ADS | 3000 | 236,609 | 5,218.430585 | 67468689 | `0x16793Ae3a82C0F492baEF15F6c5312D06Da83D94` |

## Recherche d'opportunités
- Cycles : 12538 ; routes examinées : 143334416 ; candidats optimisés : 344248 ; net attendu > 0 : 203 ; dernier cycle 326.6 ms
- Rejets (moteur) : {'spread_below_threshold': 138759377, 'liquidity_below_min': 2896959, 'negative_expected_net': 344045, 'unquotable': 266430, 'borrow_bound_too_small': 24887, 'cycle_budget_exhausted': 728}
- Enregistrements de la session : 196730 ; net attendu > 0 : 203 ; simulés (eth_call de la vraie tx) : 3 (ok 0, échec 3) ; étiquettes ghost N+1 : 0/3 positives
- Décisions : {'REJECTED': 196730} ; motifs de rejet : {'below_safety_margin': 195, 'negative_expected_net': 196527, 'p_lower_below_threshold': 178, 'reliability_not_demonstrated': 25, 'simulation_failed': 3}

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
