# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-19T14:35:39+00:00 ; durée 146.52 min ; blocs 72458844 → 72502806 (11962 vus)

## Connexion
- Requêtes RPC : 120185 ; erreurs : 45 ; latence p50/p95 : 233.8/1,008.2 ms
- Rafraîchissements d'état : 11963 ; âge des données au dernier bloc : 3.43 s ; changements de frais LP observés (pools à frais dynamiques) : 3516
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 14134 ; cycles déclenchés par événement : 3766 ; avance médiane sur le rafraîchissement multicall : 140 ms
- Gaz : base fee 0.005019 gwei ; prix ETH (pool le plus profond) : 1,562.71 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 384 pools, 225 jetons, 11722 routes
- Par DEX : uniswap_v3 117, aerodrome 149, aerodrome_slipstream 81, pancakeswap_v3 27, uniswap_v2 8, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 128 (rejetés 2) → 533 jetons ; pools candidats 3497 (énumérés 228, par paires 0), mesurés 386, sous le plancher de 10000.0 $ : 2 → gardés 384 (max 1500) ; prix des hubs : {'USDbC': 1.0, 'USDC': 1.0, 'DAI': 1.0, 'WETH': 1562.797973, 'cbBTC': 47142.994929, 'AERO': 0.397151}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 71,451,345 | 1,562.711752 | 72502806 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 22,581,613 | 0.033062 | 72502806 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 8600 | 7,067,910 | 55.220003 | 72502806 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,717,544 | 0.033067 | 72502806 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,728,206 | 1,560.598109 | 72502806 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 4,358,595 | 0.000021 | 72502806 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,916,512 | 0.033051 | 72502806 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,715,477 | 1,560.905859 | 72502806 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,514,956 | 2.499633 | 72502806 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 221 | 2,391,256 | 1.000114 | 72502806 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,295,687 | 43,350.294890 | 72502806 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 123 | 1,889,301 | 1,560.795991 | 72502806 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,702,616 | 0.000021 | 72502806 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,397,007 | 1,267,149.758457 | 72502806 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,362,346 | 0.868100 | 72502806 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,320,469 | 0.033051 | 72502806 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| uniswap_v3 | WETH/VVV | 10000 | 1,319,209 | 55.341419 | 72502806 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v3 | USDC/VVV | 3000 | 1,278,774 | 0.035265 | 72502806 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,113,501 | 0.000000 | 72502806 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v2 | WETH/USDC | 3000 | 1,079,581 | 1,562.476733 | 72502806 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome | USDC/SEND | 3000 | 1,054,208 | 87.435323 | 72502806 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,033,296 | 17.398636 | 72502806 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome_slipstream | USDC/cbBTC | 400 | 1,005,335 | 0.000021 | 72502806 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 979,762 | 0.005571 | 72502806 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 927,123 | 475.706428 | 72502806 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| uniswap_v3 | WETH/AERO | 3000 | 856,506 | 3,903.373408 | 72502806 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 813,627 | 14,366.938140 | 72502806 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 811,461 | 32,083,153.574472 | 72502806 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | DRB/WETH | 10000 | 797,444 | 0.000000 | 72502806 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| aerodrome_slipstream | USDC/SAPIEN | 4500 | 791,484 | 23.064637 | 72502806 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| uniswap_v3 | WETH/BRETT | 10000 | 708,170 | 574,226.723927 | 72502806 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 689,107 | 0.000021 | 72502806 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/TOSHI | 10000 | 661,063 | 23,889,994.757342 | 72502806 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | WETH/MORPHO | 3000 | 649,376 | 921.385517 | 72502806 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| pancakeswap_v3 | ELSA/USDC | 100 | 634,677 | 0.104618 | 72502806 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 624,501 | 0.001680 | 72502806 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 623,919 | 0.035481 | 72502806 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| uniswap_v3 | XDP/USDC | 100 | 607,240 | 0.010329 | 72502806 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | CRV/cbBTC | 3000 | 604,023 | 0.000003 | 72502806 | `0x343170C0A52dF80311c5143dFEe06B17E2b1eb45` |
| aerodrome | USDC/NOCK | 3000 | 598,831 | 97.199463 | 72502806 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | USDC/USDT | 100 | 539,612 | 1.000719 | 72502806 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | WETH/wstETH | 3000 | 529,147 | 0.797715 | 72502806 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 522,086 | 4,323,751.847944 | 72502806 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 516,001 | 0.325740 | 72502806 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| uniswap_v3 | FLOCK/USDC | 3000 | 482,481 | 0.027746 | 72502806 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| aerodrome | WETH/AERO | 10000 | 469,822 | 3,931.555925 | 72502806 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| aerodrome_slipstream | WETH/BRETT | 4040 | 438,705 | 574,854.938293 | 72502806 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 436,168 | 1,560.683998 | 72502806 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| uniswap_v3 | WETH/UNI | 10000 | 388,229 | 348.215776 | 72502806 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome | WETH/USDC | 3000 | 377,230 | 1,565.410701 | 72502806 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/USDT | 8 | 372,561 | 1.000739 | 72502806 | `0xa41Bc0AFfbA7Fd420d186b84899d7ab2aC57fcD1` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 364,958 | 0.000008 | 72502806 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | WETH/cbZEC | 10000 | 344,482 | 2.331080 | 72502806 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | AWE/USDC | 3000 | 319,876 | 0.042547 | 72502806 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/MORPHO | 10000 | 308,778 | 0.593219 | 72502806 | `0x2043B296fFC6b2d3bf4A3F3167d2Afb3B0FBdbEE` |
| aerodrome | WETH/SPX | 10000 | 301,753 | 6,119.837045 | 72502806 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| aerodrome | USDC/MAI (stable) | 3000 | 300,493 | 1.357931 | 72502806 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/DEGEN | 3000 | 296,190 | 3,109,398.353033 | 72502806 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 8409 | 284,598 | 55.253961 | 72502806 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | WETH/AERO | 10000 | 277,902 | 3,930.510622 | 72502806 | `0x0D5959a52E7004b601f0bE70618D01aC3cDce976` |

## Recherche d'opportunités
- Cycles : 15728 ; routes examinées : 184363616 ; candidats optimisés : 138746 ; net attendu > 0 : 20 ; dernier cycle 1602.4 ms
- Rejets (moteur) : {'spread_below_threshold': 180063645, 'liquidity_below_min': 2625548, 'negative_expected_net': 138726, 'borrow_bound_too_small': 16082, 'cycle_budget_exhausted': 10549, 'unquotable': 6036}
- Enregistrements de la session : 40009 ; net attendu > 0 : 20 ; simulés (eth_call de la vraie tx) : 3 (ok 0, échec 3) ; étiquettes ghost N+1 : 3/3 positives
- Décisions : {'REJECTED': 40009} ; motifs de rejet : {'negative_expected_net': 39989, 'p_lower_below_threshold': 18, 'reliability_not_demonstrated': 2, 'simulation_failed': 3}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 72468923 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 26.955618 USDC | 0.073895 USDC | 0.000000 USDC | 0.004679 USDC | 0.069216 USDC (0.0637 €) | — | 25.68 | 0.129 (n=72) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 72468923 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.017307 WETH | 0.000047 WETH | 0.000000 WETH | 0.000003 WETH | 0.000044 WETH (0.0636 €) | — | 25.67 | 0.129 (n=72) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.13<0.75) |
| 72468923 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 26.365664 USDC | 0.071441 USDC | 0.000000 USDC | 0.004679 USDC | 0.066762 USDC (0.0614 €) | — | 25.32 | 0.069 (n=74) | REJECTED | p_lower_below_threshold(0.07<0.75) |
| 72468923 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.016950 WETH | 0.000046 WETH | 0.000000 WETH | 0.000003 WETH | 0.000043 WETH (0.0614 €) | — | 25.29 | 0.069 (n=74) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.07<0.75) |
| 72468923 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 25.268642 USDC | 0.064968 USDC | 0.000000 USDC | 0.004679 USDC | 0.060289 USDC (0.0555 €) | — | 23.86 | 0.069 (n=74) | REJECTED | p_lower_below_threshold(0.07<0.75) |
| 72468923 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.016244 WETH | 0.000042 WETH | 0.000000 WETH | 0.000003 WETH | 0.000039 WETH (0.0555 €) | — | 23.84 | 0.069 (n=74) | REJECTED | simulation_failed:FlashRepaymentImpossible, p_lower_below_threshold(0.07<0.75) |
| 72468923 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.014674 WETH | 0.000034 WETH | 0.000000 WETH | 0.000003 WETH | 0.000031 WETH (0.0441 €) | — | 21.00 | 0.069 (n=74) | REJECTED | p_lower_below_threshold(0.07<0.75) |
| 72468923 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 22.726290 USDC | 0.052630 USDC | 0.000000 USDC | 0.004679 USDC | 0.047951 USDC (0.0441 €) | — | 21.10 | 0.069 (n=74) | REJECTED | p_lower_below_threshold(0.07<0.75) |
| 72468923 | WETH→[pancakeswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.014405 WETH | 0.000033 WETH | 0.000000 WETH | 0.000003 WETH | 0.000030 WETH (0.0430 €) | — | 20.84 | 0.129 (n=72) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 72468923 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 22.400951 USDC | 0.051404 USDC | 0.000000 USDC | 0.004679 USDC | 0.046725 USDC (0.0430 €) | — | 20.86 | 0.129 (n=72) | REJECTED | p_lower_below_threshold(0.13<0.75) |
| 72468923 | WETH→[sushiswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.013627 WETH | 0.000031 WETH | 0.000000 WETH | 0.000003 WETH | 0.000028 WETH (0.0396 €) | — | 20.27 | 0.069 (n=74) | REJECTED | p_lower_below_threshold(0.07<0.75) |
| 72468923 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[sushiswap_v3]→USDC | 21.171332 USDC | 0.047641 USDC | 0.000000 USDC | 0.004679 USDC | 0.042962 USDC (0.0395 €) | — | 20.29 | 0.069 (n=74) | REJECTED | p_lower_below_threshold(0.07<0.75) |
| 72468923 | WETH→[aerodrome_slipstream]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.006929 WETH | 0.000018 WETH | 0.000000 WETH | 0.000003 WETH | 0.000015 WETH (0.0220 €) | — | 22.18 | 0.069 (n=74) | REJECTED | p_lower_below_threshold(0.07<0.75) |
| 72468923 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[aerodrome_slipstream]→USDC | 10.725882 USDC | 0.028528 USDC | 0.000000 USDC | 0.004679 USDC | 0.023849 USDC (0.0219 €) | — | 22.24 | 0.069 (n=74) | REJECTED | p_lower_below_threshold(0.07<0.75) |
| 72468923 | WETH→[aerodrome]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.008080 WETH | 0.000011 WETH | 0.000000 WETH | 0.000003 WETH | 0.000008 WETH (0.0113 €) | — | 9.80 | 0.079 (n=235) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 72468923 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[aerodrome]→USDC | 12.493655 USDC | 0.016747 USDC | 0.000000 USDC | 0.004464 USDC | 0.012283 USDC (0.0113 €) | — | 9.83 | 0.079 (n=235) | REJECTED | p_lower_below_threshold(0.08<0.75) |
| 72468923 | WETH→[uniswap_v2]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.006078 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0047 €) | — | 5.38 | 0.003 (n=2) | REJECTED | reliability_not_demonstrated |
| 72468923 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v2]→USDC | 9.383324 USDC | 0.009253 USDC | 0.000000 USDC | 0.004195 USDC | 0.005058 USDC (0.0047 €) | — | 5.39 | 0.003 (n=2) | REJECTED | reliability_not_demonstrated |
| 72468923 | WETH→[uniswap_v3]→USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH | 0.006049 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0039 €) | — | 4.54 | 0.358 (n=684) | REJECTED | p_lower_below_threshold(0.36<0.75) |
| 72468923 | USDC→[uniswap_v3]→SUP→[uniswap_v3]→WETH→[uniswap_v3]→USDC | 9.383324 USDC | 0.008923 USDC | 0.000000 USDC | 0.004679 USDC | 0.004244 USDC (0.0039 €) | — | 4.52 | 0.358 (n=684) | REJECTED | p_lower_below_threshold(0.36<0.75) |

## Fiabilité et décision
- Observations ghost : 9353 ; taux observé 0.251 ; borne inférieure crédible (0.9) 0.245 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.5% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
