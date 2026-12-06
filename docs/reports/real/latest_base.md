# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-06T10:01:49+00:00 ; durée 330.04 min ; blocs 66705635 → 66804638 (31470 vus)

## Connexion
- Requêtes RPC : 226644 ; erreurs : 0 ; latence p50/p95 : 129.9/1,299.9 ms
- Rafraîchissements d'état : 31470 ; âge des données au dernier bloc : 6.48 s ; changements de frais LP observés (pools à frais dynamiques) : 12841
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 0 ; cycles déclenchés par événement : 0 ; avance médiane sur le rafraîchissement multicall : — ms
- Gaz : base fee 0.005200 gwei ; prix ETH (pool le plus profond) : 1,409.67 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 373 pools, 225 jetons, 11324 routes
- Par DEX : uniswap_v3 108, aerodrome 154, aerodrome_slipstream 76, pancakeswap_v3 26, uniswap_v2 7, sushiswap_v2 1, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 131 (rejetés 2) → 536 jetons ; pools candidats 3528 (énumérés 230, par paires 0), mesurés 376, sous le plancher de 10000.0 $ : 3 → gardés 373 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDC': 1.0, 'USDbC': 1.0, 'WETH': 1396.270305, 'cbBTC': 44268.134786, 'AERO': 0.317221}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 70,729,328 | 1,409.670822 | 66804658 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 18,184,589 | 0.031603 | 66804658 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 6,157,097 | 60.515905 | 66804658 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 6,110,360 | 0.031589 | 66804658 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | WETH/USDC | 500 | 4,215,927 | 1,412.150880 | 66804658 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,999,199 | 0.000022 | 66804658 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,806,068 | 0.031613 | 66804658 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,370,155 | 1,412.290491 | 66804658 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | USDC/AERO | 3000 | 2,364,616 | 3.150653 | 66804658 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,348,019 | 0.997945 | 66804658 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| aerodrome | WETH/KTA | 3000 | 2,079,238 | 43,005.245008 | 66804658 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 348 | 1,774,127 | 1,412.165607 | 66804658 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,462,823 | 0.855181 | 66804658 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| uniswap_v3 | USDC/cbBTC | 3000 | 1,365,842 | 0.000022 | 66804658 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| aerodrome | WETH/FAI | 10000 | 1,300,012 | 1,190,720.655208 | 66804658 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2500 | 1,288,099 | 0.031579 | 66804658 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,104,302 | 14.593488 | 66804658 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,088,286 | 0.000000 | 66804658 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 1,054,001 | 60.092093 | 66804658 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| aerodrome | USDC/SEND | 3000 | 1,035,632 | 90.600048 | 66804658 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/VVV | 3000 | 1,032,378 | 0.043037 | 66804658 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v2 | WETH/USDC | 3000 | 1,028,484 | 1,409.792159 | 66804658 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 532 | 959,295 | 0.000022 | 66804658 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | CLANKER/WETH | 10000 | 897,251 | 0.005700 | 66804658 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 852,612 | 431.381595 | 66804658 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 780,602 | 13,645.722966 | 66804658 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/doginme | 10000 | 751,027 | 29,899,275.834095 | 66804658 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| uniswap_v3 | WETH/AERO | 3000 | 743,929 | 4,426.031764 | 66804658 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| uniswap_v3 | XDP/USDC | 100 | 711,218 | 0.012902 | 66804658 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | DRB/WETH | 10000 | 682,256 | 0.000000 | 66804658 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | WETH/BRETT | 10000 | 672,398 | 495,882.830444 | 66804658 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 672,055 | 0.000022 | 66804658 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/TOSHI | 10000 | 632,896 | 22,426,982.371278 | 66804658 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| aerodrome | USDC/NOCK | 3000 | 631,797 | 107.349514 | 66804658 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 601,097 | 0.001748 | 66804658 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 582,582 | 0.031945 | 66804658 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| pancakeswap_v3 | ELSA/USDC | 100 | 579,042 | 0.088897 | 66804658 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome | WETH/USDC | 3000 | 527,156 | 1,409.158679 | 66804658 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| aerodrome_slipstream | USDC/SAPIEN | 4510 | 509,630 | 38.799114 | 66804658 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 476,524 | 0.804946 | 66804658 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 465,016 | 4,406,896.369668 | 66804658 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| uniswap_v3 | TIG/USDC | 10000 | 450,116 | 0.255364 | 66804658 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome_slipstream | WETH/BRETT | 4043 | 425,714 | 492,879.178859 | 66804658 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| pancakeswap_v3 | WETH/USDC | 500 | 420,975 | 1,412.177889 | 66804658 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 418,131 | 4,420.245963 | 66804658 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | FLOCK/USDC | 3000 | 406,926 | 0.021776 | 66804658 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 404,657 | 1,126.012745 | 66804658 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| uniswap_v3 | WETH/UNI | 10000 | 356,408 | 363.116698 | 66804658 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| uniswap_v3 | WETH/cbZEC | 10000 | 342,989 | 1.722645 | 66804658 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| aerodrome | USDC/MAI (stable) | 3000 | 338,033 | 1.355806 | 66804658 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 317,583 | 0.000007 | 66804658 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| uniswap_v3 | USDC/USDT | 100 | 313,972 | 1.002229 | 66804658 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| aerodrome | AWE/USDC | 3000 | 302,376 | 0.038019 | 66804658 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| aerodrome | WETH/SPX | 10000 | 284,206 | 6,017.768122 | 66804658 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 281,184 | 2,800,374.517031 | 66804658 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2739 | 275,912 | 60.532416 | 66804658 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| uniswap_v3 | USDC/REPPO | 3000 | 272,736 | 152.827111 | 66804658 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome | USDC/TALNT | 3000 | 257,335 | 31.132766 | 66804658 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,788 | 0.700282 | 66804658 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 249,802 | 0.002755 | 66804658 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 31469 ; routes examinées : 232979976 ; candidats optimisés : 170515 ; net attendu > 0 : 12 ; dernier cycle 1887.7 ms
- Rejets (moteur) : {'spread_below_threshold': 226020308, 'liquidity_below_min': 4040637, 'borrow_bound_too_small': 438254, 'negative_expected_net': 170503, 'cycle_budget_exhausted': 10016}
- Enregistrements de la session : 14769 ; net attendu > 0 : 12 ; simulés (eth_call de la vraie tx) : 0 (ok 0, échec 0) ; étiquettes ghost N+1 : 0/0 positives
- Décisions : {'REJECTED': 14769} ; motifs de rejet : {'below_safety_margin': 12, 'negative_expected_net': 14757, 'p_lower_below_threshold': 12}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66720827 | USDC→[aerodrome]→WETH→[pancakeswap_v3]→USDC | 49.149991 USDC | 0.009278 USDC | 0.000000 USDC | 0.002928 USDC | 0.006350 USDC (0.0058 €) | — | 1.29 | 0.110 (n=33) | REJECTED | below_safety_margin(6350<9829), p_lower_below_threshold(0.11<0.75) |
| 66720827 | WETH→[pancakeswap_v3]→USDC→[aerodrome]→WETH | 0.035515 WETH | 0.000007 WETH | 0.000000 WETH | 0.000002 WETH | 0.000005 WETH (0.0058 €) | — | 1.28 | 0.110 (n=33) | REJECTED | below_safety_margin(4559720456978<7102905734598), p_lower_below_threshold(0.11<0.75) |
| 66802282 | USDC→[aerodrome_slipstream]→DIEM→[uniswap_v3]→WETH→[pancakeswap_v3]→USDC | 34.129452 USDC | 0.007772 USDC | 0.000000 USDC | 0.004588 USDC | 0.003184 USDC (0.0029 €) | — | 0.93 | 0.290 (n=1746) | REJECTED | below_safety_margin(3184<6825), p_lower_below_threshold(0.29<0.75) |
| 66802282 | WETH→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→DIEM→[uniswap_v3]→WETH | 0.024491 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000002 WETH (0.0029 €) | — | 0.92 | 0.290 (n=1746) | REJECTED | below_safety_margin(2254877894311<4898210323741), p_lower_below_threshold(0.29<0.75) |
| 66800835 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.000181 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 0.55 | 0.290 (n=1746) | REJECTED | below_safety_margin(1<3), p_lower_below_threshold(0.29<0.75) |
| 66800836 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.000181 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 0.55 | 0.290 (n=1746) | REJECTED | below_safety_margin(1<3), p_lower_below_threshold(0.29<0.75) |
| 66800837 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.000181 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 0.55 | 0.290 (n=1746) | REJECTED | below_safety_margin(1<3), p_lower_below_threshold(0.29<0.75) |
| 66800838 | cbBTC→[pancakeswap_v3]→USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC | 0.000181 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0004 €) | — | 0.55 | 0.290 (n=1746) | REJECTED | below_safety_margin(1<3), p_lower_below_threshold(0.29<0.75) |
| 66800836 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 11.441535 USDC | 0.004408 USDC | 0.000000 USDC | 0.004221 USDC | 0.000187 USDC (0.0002 €) | — | 0.16 | 0.290 (n=1746) | REJECTED | below_safety_margin(187<2288), p_lower_below_threshold(0.29<0.75) |
| 66800837 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 11.441535 USDC | 0.004408 USDC | 0.000000 USDC | 0.004221 USDC | 0.000187 USDC (0.0002 €) | — | 0.16 | 0.290 (n=1746) | REJECTED | below_safety_margin(187<2288), p_lower_below_threshold(0.29<0.75) |
| 66800838 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 11.441535 USDC | 0.004408 USDC | 0.000000 USDC | 0.004221 USDC | 0.000187 USDC (0.0002 €) | — | 0.16 | 0.290 (n=1746) | REJECTED | below_safety_margin(187<2288), p_lower_below_threshold(0.29<0.75) |
| 66800835 | USDC→[aerodrome_slipstream]→MAMO→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 11.441535 USDC | 0.004408 USDC | 0.000000 USDC | 0.004222 USDC | 0.000186 USDC (0.0002 €) | — | 0.16 | 0.290 (n=1746) | REJECTED | below_safety_margin(186<2288), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9070 ; taux observé 0.246 ; borne inférieure crédible (0.9) 0.241 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 24.1% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
