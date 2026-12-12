# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-12T01:38:55+00:00 ; durée 124.65 min ; blocs 69208379 → 69245781 (10963 vus)

## Connexion
- Requêtes RPC : 91443 ; erreurs : 0 ; latence p50/p95 : 187.3/1,015.5 ms
- Rafraîchissements d'état : 10963 ; âge des données au dernier bloc : 4.27 s ; changements de frais LP observés (pools à frais dynamiques) : 3570
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 11533 ; cycles déclenchés par événement : 4207 ; avance médiane sur le rafraîchissement multicall : 202 ms
- Gaz : base fee 0.005000 gwei ; prix ETH (pool le plus profond) : 1,457.31 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 381 pools, 229 jetons, 10812 routes
- Par DEX : uniswap_v3 113, aerodrome 154, aerodrome_slipstream 78, pancakeswap_v3 27, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3504 (énumérés 231, par paires 0), mesurés 383, sous le plancher de 10000.0 $ : 2 → gardés 381 (max 1500) ; prix des hubs : {'USDC': 1.0, 'USDbC': 1.0, 'DAI': 1.0, 'WETH': 1443.120407, 'cbBTC': 46923.86266, 'AERO': 0.334098}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,800,217 | 1,457.306271 | 69245794 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,311,178 | 0.030710 | 69245794 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,103,651 | 65.583853 | 69245794 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,995,728 | 0.030762 | 69245794 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,578,937 | 0.000021 | 69245794 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 4,268,827 | 1,456.069175 | 69245794 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,020,287 | 0.030722 | 69245794 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,514,953 | 1,455.500785 | 69245794 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,497,129 | 0.998174 | 69245794 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,354,077 | 2.984012 | 69245794 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,162,890 | 42,471.175145 | 69245794 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 224 | 1,748,010 | 1,455.801547 | 69245794 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,644,576 | 0.000021 | 69245794 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,342,418 | 1,193,426.225196 | 69245794 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,340,053 | 0.030747 | 69245794 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,128,916 | 65.646178 | 69245794 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,095,778 | 14.892753 | 69245794 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | USDC/VVV | 3000 | 1,084,569 | 0.045055 | 69245794 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,048,341 | 0.000000 | 69245794 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,042,405 | 1,456.875814 | 69245794 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,041,338 | 89.609835 | 69245794 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 994,091 | 0.861365 | 69245794 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 960,722 | 0.000021 | 69245794 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 892,492 | 0.005394 | 69245794 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 871,015 | 458.779802 | 69245794 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 811,369 | 4,347.853214 | 69245794 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 802,206 | 14,927.701312 | 69245794 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 751,674 | 32,630,286.680526 | 69245794 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 716,553 | 0.000000 | 69245794 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 698,193 | 0.000021 | 69245794 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome | USDC/NOCK | 3000 | 685,064 | 74.269316 | 69245794 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/BRETT | 10000 | 670,274 | 549,075.830419 | 69245794 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | ELSA/USDC | 100 | 658,368 | 0.112705 | 69245794 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | WETH/TOSHI | 10000 | 651,315 | 22,596,284.888591 | 69245794 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome_slipstream | USDC/SAPIEN | 4575 | 636,515 | 30.203313 | 69245794 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | QUID/USDC | 100 | 630,813 | 0.036133 | 69245794 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 618,102 | 0.010767 | 69245794 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 611,271 | 0.001597 | 69245794 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | WETH/MORPHO | 3000 | 512,842 | 1,138.110502 | 69245794 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 493,355 | 4,204,782.447501 | 69245794 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/wstETH | 3000 | 492,390 | 0.801173 | 69245794 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v3 | TIG/USDC | 10000 | 479,446 | 0.282198 | 69245794 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | CRV/cbBTC | 3000 | 474,947 | 0.000003 | 69245794 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | WETH/USDC | 3000 | 454,568 | 1,459.820002 | 69245794 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| uniswap_v3 | FLOCK/USDC | 3000 | 450,122 | 0.025158 | 69245794 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome_slipstream | USDC/USDT | 11 | 440,100 | 1.001412 | 69245794 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| pancakeswap_v3 | WETH/USDC | 500 | 434,104 | 1,455.700270 | 69245794 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 423,011 | 4,328.461635 | 69245794 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 418,011 | 552,356.436833 | 69245794 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | WETH/cbZEC | 10000 | 364,033 | 2.021672 | 69245794 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 343,125 | 385.228348 | 69245794 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 339,839 | 0.000007 | 69245794 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 311,489 | 0.040345 | 69245794 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 301,370 | 1.001422 | 69245794 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | USDC/MAI (stable) | 3000 | 301,167 | 1.360992 | 69245794 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | WETH/SPX | 10000 | 292,218 | 6,083.477673 | 69245794 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 282,745 | 2,946,260.054194 | 69245794 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2733 | 262,083 | 65.617477 | 69245794 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 256,709 | 31.284737 | 69245794 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,892 | 0.701169 | 69245794 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |

## Recherche d'opportunités
- Cycles : 15169 ; routes examinées : 164007228 ; candidats optimisés : 153442 ; net attendu > 0 : 53 ; dernier cycle 202.9 ms
- Rejets (moteur) : {'spread_below_threshold': 158988584, 'liquidity_below_min': 3239539, 'negative_expected_net': 153389, 'borrow_bound_too_small': 15650, 'cycle_budget_exhausted': 4378, 'unquotable': 1434}
- Enregistrements de la session : 58393 ; net attendu > 0 : 53 ; simulés (eth_call de la vraie tx) : 11 (ok 7, échec 4) ; étiquettes ghost N+1 : 3/10 positives
- Décisions : {'REJECTED': 58393} ; motifs de rejet : {'below_safety_margin': 24, 'negative_expected_net': 58340, 'p_lower_below_threshold': 51, 'reliability_not_demonstrated': 2, 'sim_below_estimate': 6, 'simulated_net_nonpositive': 6, 'simulation_failed': 4}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 69208741 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 45.768155 USDC | 0.012255 USDC | 0.000000 USDC | 0.003043 USDC | 0.009212 USDC (0.0085 €) | — | 2.01 | 0.248 (n=35) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.25<0.75) |
| 69208757 | USDC→[uniswap_v3]→WETH→[aerodrome]→USDC | 45.768155 USDC | 0.012255 USDC | 0.000000 USDC | 0.003043 USDC | 0.009212 USDC (0.0085 €) | 0.009212 USDC | 2.01 | 0.241 (n=36) | REJECTED | p_lower_below_threshold(0.24<0.75) |
| 69208741 | WETH→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.031875 WETH | 0.000008 WETH | 0.000000 WETH | 0.000002 WETH | 0.000006 WETH (0.0085 €) | — | 2.00 | 0.248 (n=35) | REJECTED | below_safety_margin(6368890743960<6374923822575), p_lower_below_threshold(0.25<0.75) |
| 69208757 | WETH→[aerodrome]→USDC→[uniswap_v3]→WETH | 0.031875 WETH | 0.000008 WETH | 0.000000 WETH | 0.000002 WETH | 0.000006 WETH (0.0085 €) | — | 2.00 | 0.241 (n=36) | REJECTED | below_safety_margin(6368890743960<6374923822575), p_lower_below_threshold(0.24<0.75) |
| 69241124 | cbBTC→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH→[aerodrome]→cbBTC | 0.000326 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0048 €) | — | 3.37 | 0.334 (n=261) | REJECTED | p_lower_below_threshold(0.33<0.75) |
| 69216629 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 3.295296 USDC | 0.009475 USDC | 0.000000 USDC | 0.004346 USDC | 0.005129 USDC (0.0047 €) | — | 15.56 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.002294 WETH | 0.000007 WETH | 0.000000 WETH | 0.000003 WETH | 0.000004 WETH (0.0047 €) | -0.000002 WETH | 15.40 | 0.185 (n=264) | REJECTED | sim_below_estimate(742786119558<6538494789800), simulated_net_nonpositive, p_lower_below_threshold(0.19<0.75) |
| 69216629 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 3.263526 USDC | 0.009311 USDC | 0.000000 USDC | 0.004346 USDC | 0.004965 USDC (0.0046 €) | — | 15.21 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.002249 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0045 €) | -0.000002 WETH | 15.20 | 0.185 (n=264) | REJECTED | sim_below_estimate(759769429477<6424966420809), simulated_net_nonpositive, p_lower_below_threshold(0.19<0.75) |
| 69216629 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 3.239665 USDC | 0.009186 USDC | 0.000000 USDC | 0.004346 USDC | 0.004840 USDC (0.0045 €) | — | 14.94 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69241124 | WETH→[aerodrome]→cbBTC→[pancakeswap_v3]→USDC→[sushiswap_v3]→WETH | 0.012533 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0044 €) | — | 2.65 | 0.367 (n=174) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.37<0.75) |
| 69216629 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.002249 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0044 €) | -0.000002 WETH | 14.81 | 0.185 (n=264) | REJECTED | sim_below_estimate(655982795818<6338736993929), simulated_net_nonpositive, p_lower_below_threshold(0.19<0.75) |
| 69241124 | USDC→[sushiswap_v3]→WETH→[aerodrome]→cbBTC→[pancakeswap_v3]→USDC | 18.006083 USDC | 0.008978 USDC | 0.000000 USDC | 0.004167 USDC | 0.004811 USDC (0.0044 €) | — | 2.67 | 0.367 (n=174) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.37<0.75) |
| 69241124 | WETH→[aerodrome]→cbBTC→[pancakeswap_v3]→WETH | 0.012533 WETH | 0.000005 WETH | 0.000000 WETH | 0.000002 WETH | 0.000003 WETH (0.0040 €) | — | 2.41 | 0.110 (n=33) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.11<0.75) |
| 69216629 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 2.916572 USDC | 0.008714 USDC | 0.000000 USDC | 0.004346 USDC | 0.004368 USDC (0.0040 €) | — | 14.98 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[aerodrome_slipstream]→WETH | 0.002009 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0040 €) | — | 14.95 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69241124 | cbBTC→[pancakeswap_v3]→WETH→[aerodrome]→cbBTC | 0.000263 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0039 €) | — | 3.42 | 0.063 (n=57) | REJECTED | p_lower_below_threshold(0.06<0.75) |
| 69241124 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→AERO→[aerodrome_slipstream]→cbBTC | 0.000772 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0039 €) | — | 1.17 | 0.294 (n=1770) | REJECTED | below_safety_margin(9<15), p_lower_below_threshold(0.29<0.75) |
| 69241124 | USDC→[uniswap_v3]→AERO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 37.315255 USDC | 0.008553 USDC | 0.000000 USDC | 0.004367 USDC | 0.004186 USDC (0.0039 €) | — | 1.12 | 0.294 (n=1770) | REJECTED | below_safety_margin(4186<7463), p_lower_below_threshold(0.29<0.75) |
| 69216629 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 3.103423 USDC | 0.008322 USDC | 0.000000 USDC | 0.004346 USDC | 0.003976 USDC (0.0037 €) | — | 12.81 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[uniswap_v3]→WETH | 0.002140 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0036 €) | — | 12.78 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 3.103974 USDC | 0.008261 USDC | 0.000000 USDC | 0.004346 USDC | 0.003915 USDC (0.0036 €) | — | 12.61 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | USDC→[sushiswap_v3]→WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC | 3.053369 USDC | 0.008241 USDC | 0.000000 USDC | 0.004346 USDC | 0.003895 USDC (0.0036 €) | — | 12.76 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[pancakeswap_v3]→WETH | 0.002140 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0036 €) | — | 12.58 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |
| 69216629 | WETH→[pancakeswap_v3]→BIO→[aerodrome_slipstream]→USDC→[sushiswap_v3]→WETH | 0.002140 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0036 €) | — | 12.52 | 0.185 (n=264) | REJECTED | p_lower_below_threshold(0.19<0.75) |

## Fiabilité et décision
- Observations ghost : 9250 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
