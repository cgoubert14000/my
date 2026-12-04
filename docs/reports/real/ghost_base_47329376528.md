# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-04T16:01:02+00:00 ; durée 232.99 min ; blocs 65978517 → 66048404 (20554 vus)

## Connexion
- Requêtes RPC : 173838 ; erreurs : 278 ; latence p50/p95 : 455.2/1,277.7 ms
- Rafraîchissements d'état : 20554 ; âge des données au dernier bloc : 5.54 s ; changements de frais LP observés (pools à frais dynamiques) : 14053
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 54290 ; cycles déclenchés par événement : 12829 ; avance médiane sur le rafraîchissement multicall : 287 ms
- Gaz : base fee 0.005021 gwei ; prix ETH (pool le plus profond) : 1,559.39 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 392 pools, 237 jetons, 11064 routes
- Par DEX : uniswap_v3 114, aerodrome 161, aerodrome_slipstream 80, pancakeswap_v3 26, uniswap_v2 9, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 138 (rejetés 2) → 543 jetons ; pools candidats 3557 (énumérés 240, par paires 0), mesurés 394, sous le plancher de 10000.0 $ : 2 → gardés 392 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1564.700023, 'cbBTC': 51064.075234, 'AERO': 0.354851}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 98,861,817 | 1,559.296552 | 66048424 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 24,207,794 | 0.030445 | 66048424 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,664,167 | 0.030492 | 66048424 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| aerodrome | WETH/VVV | 3000 | 6,306,381 | 70.549100 | 66048424 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/USDC | 500 | 5,352,398 | 1,555.433585 | 66048424 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,916,745 | 0.000020 | 66048424 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 3,604,444 | 0.030455 | 66048424 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,869,155 | 1,554.835642 | 66048424 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,699,464 | 0.997212 | 66048424 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | USDC/AERO | 3000 | 2,622,519 | 2.819576 | 66048424 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome | WETH/KTA | 3000 | 2,201,389 | 46,947.066719 | 66048424 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| uniswap_v3 | USDC/cbBTC | 3000 | 2,081,547 | 0.000020 | 66048424 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome_slipstream | WETH/USDC | 293 | 1,994,491 | 1,554.857868 | 66048424 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,647,327 | 0.030481 | 66048424 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,458,886 | 0.851775 | 66048424 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,396,776 | 1,262,183.984335 | 66048424 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,200,224 | 11.911199 | 66048424 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 1,159,286 | 0.000020 | 66048424 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,154,800 | 0.000000 | 66048424 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,109,474 | 70.130070 | 66048424 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,047,245 | 88.601887 | 66048424 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/VVV | 3000 | 1,033,090 | 0.045297 | 66048424 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | CLANKER/WETH | 10000 | 1,012,581 | 0.005775 | 66048424 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 952,418 | 0.000020 | 66048424 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 950,010 | 409.478981 | 66048424 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v2 | WETH/USDC | 3000 | 940,990 | 1,559.264040 | 66048424 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 897,862 | 13,441.270430 | 66048424 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 879,047 | 4,386.797505 | 66048424 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | WETH/doginme | 10000 | 819,502 | 30,927,290.069660 | 66048424 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 734,012 | 0.000000 | 66048424 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 723,418 | 536,118.250815 | 66048424 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 699,943 | 22,364,126.238319 | 66048424 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 691,429 | 89.631137 | 66048424 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | WETH/MORPHO | 3000 | 686,216 | 988.473140 | 66048424 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 670,718 | 0.001651 | 66048424 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| uniswap_v3 | XDP/USDC | 100 | 637,598 | 0.011486 | 66048424 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| pancakeswap_v3 | QUID/USDC | 100 | 634,274 | 0.036483 | 66048424 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 623,374 | 1,557.132810 | 66048424 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/SAPIEN | 4515 | 578,375 | 33.085079 | 66048424 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| pancakeswap_v3 | WETH/USDC | 500 | 559,126 | 1,555.324206 | 66048424 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| pancakeswap_v3 | ELSA/USDC | 100 | 555,166 | 0.082964 | 66048424 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/wstETH | 3000 | 527,876 | 0.803131 | 66048424 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 502,049 | 4,611,525.622903 | 66048424 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| aerodrome | WETH/AERO | 10000 | 465,336 | 4,362.975422 | 66048424 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4052 | 451,353 | 539,264.176985 | 66048424 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | FLOCK/USDC | 3000 | 451,341 | 0.025266 | 66048424 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/USDC | 10000 | 446,509 | 1,564.512954 | 66048424 | `0x0b1C2DCbBfA744ebD3fC17fF1A96A1E1Eb4B2d69` |
| uniswap_v3 | TIG/USDC | 10000 | 428,500 | 0.234401 | 66048424 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v2 | WETH/NPC | 3000 | 426,817 | 171,510.801471 | 66048424 | `0x3F413FcCAEa59b8053d605AEa7ae847C02ed5D95` |
| uniswap_v3 | WETH/cbZEC | 10000 | 376,092 | 1.727294 | 66048424 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome_slipstream | WETH/MORPHO | 3187 | 372,310 | 988.378733 | 66048424 | `0xB5F0b4aE66C14F7EFaA9aA1468E8FC536A3E288c` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 357,215 | 0.000007 | 66048424 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/UNI | 10000 | 342,176 | 372.713513 | 66048424 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/USDC | 100 | 340,193 | 1,554.643652 | 66048424 | `0xb4CB800910B228ED3d0834cF79D697127BBB00e5` |
| aerodrome | USDC/MAI (stable) | 3000 | 329,540 | 1.500333 | 66048424 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome | AWE/USDC | 3000 | 323,386 | 0.043446 | 66048424 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 316,285 | 5,945.853089 | 66048424 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 311,930 | 2,629,768.115942 | 66048424 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| uniswap_v3 | USDC/REPPO | 3000 | 306,147 | 131.603379 | 66048424 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome_slipstream | WETH/VVV | 2712 | 280,908 | 70.513060 | 66048424 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |

## Recherche d'opportunités
- Cycles : 33382 ; routes examinées : 369338448 ; candidats optimisés : 458028 ; net attendu > 0 : 900 ; dernier cycle 48.7 ms
- Rejets (moteur) : {'spread_below_threshold': 359881081, 'liquidity_below_min': 5510240, 'negative_expected_net': 457128, 'borrow_bound_too_small': 73700, 'cycle_budget_exhausted': 3723}
- Enregistrements de la session : 163248 ; net attendu > 0 : 900 ; simulés (eth_call de la vraie tx) : 46 (ok 29, échec 17) ; étiquettes ghost N+1 : 26/43 positives
- Décisions : {'REJECTED': 163248} ; motifs de rejet : {'below_safety_margin': 675, 'negative_expected_net': 162348, 'p_lower_below_threshold': 862, 'reliability_not_demonstrated': 38, 'sim_below_estimate': 3, 'simulation_failed': 17, 'stale_data': 8}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66026098 | WETH→[uniswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.400364 WETH | 0.000177 WETH | 0.000000 WETH | 0.000004 WETH | 0.000172 WETH (0.2470 €) | 0.000172 WETH | 4.30 | 0.079 (n=517) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 66026098 | USDC→[pancakeswap_v3]→WETH→[uniswap_v3]→USDC | 621.834924 USDC | 0.275026 USDC | 0.000000 USDC | 0.006800 USDC | 0.268226 USDC (0.2468 €) | 0.268226 USDC | 4.31 | 0.079 (n=517) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 66023333 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.008464 cbBTC | 0.000003 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000003 cbBTC (0.1223 €) | — | 3.05 | 0.151 (n=10) | REJECTED | reliability_not_demonstrated |
| 66023333 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 447.078289 USDC | 0.140655 USDC | 0.000000 USDC | 0.007762 USDC | 0.132893 USDC (0.1223 €) | — | 2.97 | 0.153 (n=50) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.15<0.75) |
| 66023333 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.289270 WETH | 0.000089 WETH | 0.000000 WETH | 0.000005 WETH | 0.000084 WETH (0.1219 €) | — | 2.91 | 0.153 (n=50) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.15<0.75) |
| 66031000 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 539.047481 USDC | 0.132190 USDC | 0.000000 USDC | 0.006415 USDC | 0.125775 USDC (0.1157 €) | 0.067718 USDC | 2.33 | 0.112 (n=384) | REJECTED | sim_below_estimate(74133<132190), p_lower_below_threshold(0.11<0.75) |
| 66031000 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.344009 WETH | 0.000084 WETH | 0.000000 WETH | 0.000004 WETH | 0.000080 WETH (0.1154 €) | 0.000043 WETH | 2.33 | 0.112 (n=384) | REJECTED | sim_below_estimate(47289351948976<84333105101178), p_lower_below_threshold(0.11<0.75) |
| 66023002 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.006920 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0968 €) | — | 2.95 | 0.160 (n=48) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66023002 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.234518 WETH | 0.000071 WETH | 0.000000 WETH | 0.000005 WETH | 0.000067 WETH (0.0968 €) | 0.000067 WETH | 2.84 | 0.160 (n=48) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66023002 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 369.350567 USDC | 0.112077 USDC | 0.000000 USDC | 0.007119 USDC | 0.104958 USDC (0.0966 €) | — | 2.84 | 0.160 (n=48) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66047538 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH | 0.271824 WETH | 0.000068 WETH | 0.000000 WETH | 0.000003 WETH | 0.000065 WETH (0.0934 €) | — | 2.39 | 0.282 (n=1703) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.28<0.75) |
| 66047538 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→cbBTC | 0.008035 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0933 €) | — | 2.46 | 0.282 (n=1703) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.28<0.75) |
| 66047538 | USDC→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 423.459992 USDC | 0.106261 USDC | 0.000000 USDC | 0.004861 USDC | 0.101400 USDC (0.0933 €) | — | 2.39 | 0.282 (n=1703) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.28<0.75) |
| 66023002 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.237741 WETH | 0.000063 WETH | 0.000000 WETH | 0.000005 WETH | 0.000059 WETH (0.0855 €) | 0.000059 WETH | 2.47 | 0.160 (n=48) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66023002 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.007031 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0854 €) | — | 2.56 | 0.160 (n=48) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66023002 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 375.313031 USDC | 0.099873 USDC | 0.000000 USDC | 0.007119 USDC | 0.092754 USDC (0.0853 €) | — | 2.47 | 0.160 (n=48) | REJECTED | p_lower_below_threshold(0.16<0.75) |
| 66032424 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.006648 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0778 €) | — | 2.48 | 0.147 (n=52) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 66032424 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.219224 WETH | 0.000059 WETH | 0.000000 WETH | 0.000005 WETH | 0.000054 WETH (0.0776 €) | 0.000054 WETH | 2.47 | 0.147 (n=52) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 66032424 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 342.508345 USDC | 0.091860 USDC | 0.000000 USDC | 0.007519 USDC | 0.084341 USDC (0.0776 €) | — | 2.46 | 0.147 (n=52) | REJECTED | p_lower_below_threshold(0.15<0.75) |
| 66027885 | cbBTC→[uniswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.007634 cbBTC | 0.000002 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000002 cbBTC (0.0765 €) | 0.000002 cbBTC | 2.12 | 0.113 (n=382) | REJECTED | p_lower_below_threshold(0.11<0.75) |
| 66027885 | USDC→[pancakeswap_v3]→cbBTC→[uniswap_v3]→USDC | 376.165881 USDC | 0.091539 USDC | 0.000000 USDC | 0.008527 USDC | 0.083012 USDC (0.0764 €) | 0.083012 USDC | 2.21 | 0.113 (n=382) | REJECTED | p_lower_below_threshold(0.11<0.75) |
| 66031000 | USDC→[aerodrome_slipstream]→WETH→[pancakeswap_v3]→USDC | 432.437289 USDC | 0.085146 USDC | 0.000000 USDC | 0.006024 USDC | 0.079122 USDC (0.0728 €) | — | 1.83 | 0.112 (n=384) | REJECTED | below_safety_margin(79122<86487), p_lower_below_threshold(0.11<0.75) |
| 66031000 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.276197 WETH | 0.000054 WETH | 0.000000 WETH | 0.000004 WETH | 0.000050 WETH (0.0726 €) | — | 1.83 | 0.112 (n=384) | REJECTED | below_safety_margin(50471838583194<55239427892560), p_lower_below_threshold(0.11<0.75) |
| 66023002 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→WETH | 0.192810 WETH | 0.000049 WETH | 0.000000 WETH | 0.000004 WETH | 0.000045 WETH (0.0653 €) | 0.000045 WETH | 2.33 | 0.282 (n=1697) | REJECTED | p_lower_below_threshold(0.28<0.75) |
| 66031000 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 327.885424 USDC | 0.077283 USDC | 0.000000 USDC | 0.006415 USDC | 0.070868 USDC (0.0652 €) | — | 2.16 | 0.196 (n=19) | REJECTED | reliability_not_demonstrated |

## Fiabilité et décision
- Observations ghost : 8863 ; taux observé 0.236 ; borne inférieure crédible (0.9) 0.230 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.0% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ✅ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
