# Session ghost — Base (chain id 8453)

**Réseau réel** — RPC `base-rpc.publicnode.com` — adresses vérifiées en direct : True
Généré le 2026-12-05T17:21:12+00:00 ; durée 21.23 min ; blocs 66498083 → 66504442 (1230 vus)

## Connexion
- Requêtes RPC : 12201 ; erreurs : 0 ; latence p50/p95 : 392.6/1,485.3 ms
- Rafraîchissements d'état : 1230 ; âge des données au dernier bloc : 8.56 s ; changements de frais LP observés (pools à frais dynamiques) : 1684
- Flux d'événements (WebSocket Swap/Sync) : connecté ; événements appliqués : 3526 ; cycles déclenchés par événement : 797 ; avance médiane sur le rafraîchissement multicall : 303 ms
- Gaz : base fee 0.005001 gwei ; prix ETH (pool le plus profond) : 1,310.90 $
- Fournisseurs de flash loan : MORPHO 0.0 bps (vérifié=True), BALANCER_V2 0.0 bps (vérifié=True), AAVE_V3 5.0 bps (vérifié=True)

## Univers suivi : 364 pools, 218 jetons, 11282 routes
- Par DEX : uniswap_v3 108, aerodrome 147, aerodrome_slipstream 76, pancakeswap_v3 25, uniswap_v2 7, sushiswap_v3 1
- Découverte : jetons config 7 + listes publiques 400 + énumération des factories 125 (rejetés 2) → 530 jetons ; pools candidats 3479 (énumérés 223, par paires 0), mesurés 366, sous le plancher de 10000.0 $ : 2 → gardés 364 (max 1500) ; prix des hubs : {'DAI': 1.0, 'USDbC': 1.0, 'USDC': 1.0, 'WETH': 1309.965849, 'cbBTC': 43337.446352, 'AERO': 0.294726}
- Pools en quarantaine : 0

## Pools les plus profonds (150 affichés) — état au bloc indiqué

| DEX | Paire | Frais (ppm) | Profondeur ($) | Prix (token1 par token0) | Bloc | Adresse |
|---|---|---:|---:|---:|---:|---|
| uniswap_v3 | WETH/USDC | 3000 | 65,940,087 | 1,310.895146 | 66504468 | `0x6c561B446416E1A00E8E93E221854d6eA4171372` |
| uniswap_v3 | WETH/cbBTC | 500 | 20,345,918 | 0.030284 | 66504468 | `0x7AeA2E8A3843516afa07293a10Ac8E49906dabD1` |
| aerodrome | WETH/VVV | 3000 | 5,955,173 | 55.911893 | 66504468 | `0x01784ef301D79e4B2DF3a21ad9a536d4cF09A5Ce` |
| uniswap_v3 | WETH/cbBTC | 3000 | 5,530,107 | 0.030357 | 66504468 | `0x8c7080564B5A792A33Ef2FD473fbA6364d5495e5` |
| uniswap_v3 | USDC/cbBTC | 500 | 3,951,506 | 0.000023 | 66504468 | `0xfBB6Eed8e7aa03B138556eeDaF5D271A5E1e43ef` |
| uniswap_v3 | WETH/USDC | 500 | 3,880,367 | 1,312.082745 | 66504468 | `0xd0b53D9277642d899DF5C87A3966A349A798F224` |
| pancakeswap_v3 | WETH/cbBTC | 100 | 2,693,871 | 0.030293 | 66504468 | `0xC211e1f853A898Bd1302385CCdE55f33a8C4B3f3` |
| aerodrome | USDC/AERO | 3000 | 2,334,187 | 3.369724 | 66504468 | `0x6cDcb1C4A4D1C3C6d054b27AC5B77e89eAFb971d` |
| aerodrome_slipstream | cbBTC/LBTC | 200 | 2,245,986 | 1.000040 | 66504468 | `0xA44D3Bb767d953711EA4Bce8C0F01f4d7D299aF6` |
| pancakeswap_v3 | WETH/USDC | 100 | 2,195,982 | 1,312.873052 | 66504468 | `0x72AB388E2E2F6FaceF59E3C3FA2C4E29011c2D38` |
| aerodrome | WETH/KTA | 3000 | 1,929,296 | 43,194.968420 | 66504468 | `0xd9eDC75a3a797Ec92Ca370F19051BAbebfb2edEe` |
| aerodrome_slipstream | WETH/USDC | 317 | 1,660,149 | 1,312.285565 | 66504468 | `0xb2cc224c1c9feE385f8ad6a55b4d94E92359DC59` |
| aerodrome_slipstream | USDC/ZCHF | 500 | 1,465,922 | 0.853660 | 66504468 | `0x80891885537e20E240987385490017Fc03D9d7Ed` |
| aerodrome | WETH/FAI | 10000 | 1,239,597 | 1,132,516.276065 | 66504468 | `0x5447F7FE76894d98753A0A6d69B9cb840037c13D` |
| aerodrome_slipstream | WETH/cbBTC | 2590 | 1,227,773 | 0.030341 | 66504468 | `0x70aCDF2Ad0bf2402C957154f944c19Ef4e1cbAE1` |
| aerodrome_slipstream | USDC/VELVET | 100 | 1,089,847 | 15.089881 | 66504468 | `0x6b0F53cbD9272D8117e9535FE25371dedF39a1bE` |
| aerodrome | USDC/SEND | 3000 | 1,040,786 | 89.705056 | 66504468 | `0x69bc1d350fE13F499c6AedEd2C5eA9471b2a599A` |
| uniswap_v3 | USDC/VVV | 3000 | 1,024,203 | 0.042604 | 66504468 | `0x67A11022B7B6ed66f81233F6C8Ed6e48F7826530` |
| uniswap_v3 | BNKR/WETH | 10000 | 1,015,590 | 0.000000 | 66504468 | `0xAEC085E5A5CE8d96A7bDd3eB3A62445d4f6CE703` |
| uniswap_v3 | WETH/VVV | 10000 | 995,400 | 56.266418 | 66504468 | `0x1D2bdB7117a5A7D7fE4c1d95681a92e4Df13bB69` |
| uniswap_v2 | WETH/USDC | 3000 | 992,053 | 1,310.966087 | 66504468 | `0x88A43bbDF9D098eEC7bCEda4e2494615dfD9bB9C` |
| aerodrome_slipstream | USDC/cbBTC | 600 | 936,382 | 0.000023 | 66504468 | `0x4e962BB3889Bf030368F56810A9c96B83CB3E778` |
| uniswap_v3 | USDC/cbBTC | 3000 | 873,936 | 0.000023 | 66504468 | `0xeC558e484cC9f2210714E345298fdc53B253c27D` |
| uniswap_v3 | CLANKER/WETH | 10000 | 843,374 | 0.005697 | 66504468 | `0xC1a6FBeDAe68E1472DbB91FE29B51F7a0Bd44F97` |
| aerodrome_slipstream | WETH/ZEN | 1500 | 794,488 | 425.882353 | 66504468 | `0x0392B12a1cEb0cd13af5Ea448CF5586EA609852D` |
| aerodrome_slipstream | cbBTC/ZEN | 2500 | 748,286 | 14,046.631899 | 66504468 | `0x47f9e291bb766Fc307Ad7BBa4f29f3Eab6A97101` |
| uniswap_v3 | WETH/AERO | 3000 | 720,338 | 4,416.813806 | 66504468 | `0x3d5D143381916280ff91407FeBEB52f2b60f33Cf` |
| pancakeswap_v3 | USDC/cbBTC | 100 | 703,242 | 0.000023 | 66504468 | `0xb94b22332ABf5f89877A14Cc88f2aBC48c34B3Df` |
| uniswap_v3 | WETH/doginme | 10000 | 700,775 | 29,716,248.726477 | 66504468 | `0xADE9BcD4b968EE26Bed102dd43A55f6A8c2416df` |
| aerodrome | USDC/NOCK | 3000 | 649,150 | 101.686784 | 66504468 | `0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626` |
| uniswap_v3 | DRB/WETH | 10000 | 634,795 | 0.000000 | 66504468 | `0x5116773e18A9C7bB03EBB961b38678E45E238923` |
| uniswap_v3 | XDP/USDC | 100 | 615,309 | 0.010802 | 66504468 | `0x2dF380544B88AdB3ad0A94100dcC45fd705aAE2d` |
| uniswap_v3 | WETH/BRETT | 10000 | 612,151 | 525,828.023573 | 66504468 | `0xBA3F945812a83471d709BCe9C3CA699A19FB46f7` |
| uniswap_v3 | WETH/TOSHI | 10000 | 597,417 | 21,839,063.681121 | 66504468 | `0x4b0Aaf3EBb163dd45F663b38b6d93f6093EBC2d3` |
| uniswap_v3 | JITOSOL/cbBTC | 100 | 572,456 | 0.001684 | 66504468 | `0xe2B8c33AE97658ceaD06AfD47c7F3857e5851871` |
| pancakeswap_v3 | QUID/USDC | 100 | 568,118 | 0.030798 | 66504468 | `0x07C4bc0F5fb6Cb069124DF3e1aE0B8fD8148ccC4` |
| aerodrome | WETH/USDC | 3000 | 543,107 | 1,310.823182 | 66504468 | `0xcDAC0d6c6C59727a65F871236188350531885C43` |
| pancakeswap_v3 | ELSA/USDC | 100 | 535,430 | 0.078550 | 66504468 | `0x83f3ACa29Bc79B048B99C56013475570acc97ccF` |
| aerodrome_slipstream | USDC/SAPIEN | 4580 | 495,984 | 40.076194 | 66504468 | `0x80Cc08712Aa61cE9dc7604F9cE7560A25094B862` |
| aerodrome | WETH/wstETH | 3000 | 443,639 | 0.803115 | 66504468 | `0xA6385c73961dd9C58db2EF0c4EB98cE4B60651e8` |
| uniswap_v2 | WETH/KEYCAT | 3000 | 430,183 | 4,446,852.211760 | 66504468 | `0x377FeeeD4820B3B28D1ab429509e7A0789824fCA` |
| pancakeswap_v3 | WETH/USDC | 500 | 392,749 | 1,312.082745 | 66504468 | `0xB775272E537cc670C65DC852908aD47015244EaF` |
| aerodrome | WETH/AERO | 10000 | 389,892 | 4,453.412208 | 66504468 | `0x7f670f78B17dEC44d5Ef68a48740b6f8849cc2e6` |
| uniswap_v3 | TIG/USDC | 10000 | 385,420 | 0.187285 | 66504468 | `0x5280d5E63b416277d0F81FAe54Bb1e0444cAbDAA` |
| aerodrome_slipstream | WETH/BRETT | 4037 | 383,811 | 523,365.922469 | 66504468 | `0x4e829F8A5213c42535AB84AA40BD4aDCCE9cBa02` |
| uniswap_v3 | FLOCK/USDC | 3000 | 383,280 | 0.020029 | 66504468 | `0x7AF45dfaF2fDEA139B2295f37fFea2E16e6Fd8BA` |
| uniswap_v3 | WETH/MORPHO | 3000 | 378,932 | 1,018.857815 | 66504468 | `0x2F42Df4aF5312B492E9d7F7b2110D9c7bf2D9e4F` |
| aerodrome | USDC/MAI (stable) | 3000 | 345,761 | 1.346844 | 66504468 | `0x2a1463CeBE85315224c536AfD389b381B43F3206` |
| uniswap_v3 | WETH/cbZEC | 10000 | 312,632 | 1.626047 | 66504468 | `0x00278697f1264852eF465b6CAC9183639db22AA7` |
| uniswap_v3 | WETH/UNI | 10000 | 303,284 | 359.293797 | 66504468 | `0xAb365f161Dd501473a1ff0D2ef0dCE94E7398839` |
| aerodrome_slipstream | AERO/cbBTC | 1025 | 301,926 | 0.000007 | 66504468 | `0xdFe5F275020def30993f042174Fc2D335678b626` |
| aerodrome | AWE/USDC | 3000 | 295,462 | 0.036300 | 66504468 | `0xcb7f520d18141E36956fE0b3A6Bc3D4F11245521` |
| uniswap_v3 | USDC/USDT | 100 | 292,441 | 1.002358 | 66504468 | `0xD56da2B74bA826f19015E6B7Dd9Dae1903E85DA1` |
| uniswap_v3 | USDC/REPPO | 3000 | 268,889 | 155.719759 | 66504468 | `0xdf7470b0Fc66F216aD687416958C115e72AaD1fb` |
| aerodrome | WETH/SPX | 10000 | 263,407 | 6,058.254426 | 66504468 | `0xe96a4E9EA3a2C6Db214174738a19Eb7Dbb8A3069` |
| uniswap_v3 | WETH/DEGEN | 3000 | 258,229 | 2,715,871.718583 | 66504468 | `0xc9034c3E7F58003E6ae0C8438e7c8f4598d5ACAA` |
| aerodrome_slipstream | WETH/VVV | 2766 | 257,590 | 55.897001 | 66504468 | `0x7eC6C9D993D9832Aa654593f2Dbc21303650Bc6c` |
| aerodrome | USDC/TALNT | 3000 | 257,221 | 31.160352 | 66504468 | `0x58d93b2276043557425FfCC6f31b5DBc9DDA0862` |
| aerodrome | DOLA/USDC (stable) | 3000 | 252,680 | 0.699769 | 66504468 | `0xf213F2D02837012dC0236cC105061e121bB03e37` |
| aerodrome_slipstream | SPS/USDC | 3000 | 246,425 | 0.002681 | 66504468 | `0x726962F81eE8eFdC83266858B5bCf2146713A8Cf` |

## Recherche d'opportunités
- Cycles : 2026 ; routes examinées : 22857332 ; candidats optimisés : 19993 ; net attendu > 0 : 17 ; dernier cycle 194.3 ms
- Rejets (moteur) : {'spread_below_threshold': 21659857, 'liquidity_below_min': 890035, 'negative_expected_net': 19976, 'borrow_bound_too_small': 2564}
- Enregistrements de la session : 5886 ; net attendu > 0 : 17 ; simulés (eth_call de la vraie tx) : 3 (ok 3, échec 0) ; étiquettes ghost N+1 : 0/3 positives
- Décisions : {'REJECTED': 5886} ; motifs de rejet : {'below_safety_margin': 14, 'negative_expected_net': 5869, 'p_lower_below_threshold': 17}

## Meilleures opportunités de la session (net attendu, toutes charges déduites)

| Bloc | Route | Montant emprunté | Brut | Frais flash | Gaz (dont L1) | Net attendu | Net simulé | Marge (bps) | p (borne inf.) | Décision | Motifs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 66498282 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.124217 WETH | 0.000029 WETH | 0.000000 WETH | 0.000003 WETH | 0.000026 WETH (0.0312 €) | 0.000026 WETH | 2.08 | 0.145 (n=53) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66498282 | USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 161.907071 USDC | 0.038198 USDC | 0.000000 USDC | 0.004392 USDC | 0.033806 USDC (0.0311 €) | 0.033806 USDC | 2.09 | 0.145 (n=53) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66498282 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.003628 cbBTC | 0.000001 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000001 cbBTC (0.0310 €) | 0.000001 cbBTC | 2.15 | 0.145 (n=53) | REJECTED | p_lower_below_threshold(0.14<0.75) |
| 66498282 | USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC | 64.308553 USDC | 0.012042 USDC | 0.000000 USDC | 0.004392 USDC | 0.007650 USDC (0.0070 €) | — | 1.19 | 0.288 (n=1741) | REJECTED | below_safety_margin(7650<12861), p_lower_below_threshold(0.29<0.75) |
| 66498282 | cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH→[pancakeswap_v3]→cbBTC | 0.001699 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0068 €) | — | 1.00 | 0.288 (n=1741) | REJECTED | below_safety_margin(17<33), p_lower_below_threshold(0.29<0.75) |
| 66498282 | WETH→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→USDC→[uniswap_v3]→WETH | 0.053349 WETH | 0.000009 WETH | 0.000000 WETH | 0.000003 WETH | 0.000006 WETH (0.0066 €) | — | 1.03 | 0.288 (n=1741) | REJECTED | below_safety_margin(5503159083858<10669883099928), p_lower_below_threshold(0.29<0.75) |
| 66503181 | USDC→[pancakeswap_v3]→ICNT→[uniswap_v3]→USDC | 22.219549 USDC | 0.007341 USDC | 0.000000 USDC | 0.003038 USDC | 0.004303 USDC (0.0040 €) | — | 1.94 | 0.117 (n=392) | REJECTED | below_safety_margin(4303<4443), p_lower_below_threshold(0.12<0.75) |
| 66503181 | USDC→[pancakeswap_v3]→ICNT→[uniswap_v3]→USDC | 22.219549 USDC | 0.007341 USDC | 0.000000 USDC | 0.003038 USDC | 0.004303 USDC (0.0040 €) | — | 1.94 | 0.117 (n=392) | REJECTED | below_safety_margin(4303<4443), p_lower_below_threshold(0.12<0.75) |
| 66503896 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.062449 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0034 €) | — | 0.45 | 0.137 (n=56) | REJECTED | below_safety_margin(2797276032065<12489736524175), p_lower_below_threshold(0.14<0.75) |
| 66503896 | WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH | 0.062449 WETH | 0.000006 WETH | 0.000000 WETH | 0.000003 WETH | 0.000003 WETH (0.0034 €) | — | 0.45 | 0.137 (n=56) | REJECTED | below_safety_margin(2797276032065<12489736524175), p_lower_below_threshold(0.14<0.75) |
| 66503896 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 81.251468 USDC | 0.007687 USDC | 0.000000 USDC | 0.004053 USDC | 0.003634 USDC (0.0033 €) | — | 0.45 | 0.137 (n=56) | REJECTED | below_safety_margin(3634<16250), p_lower_below_threshold(0.14<0.75) |
| 66503896 | USDC→[pancakeswap_v3]→cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC | 81.251468 USDC | 0.007687 USDC | 0.000000 USDC | 0.004053 USDC | 0.003634 USDC (0.0033 €) | — | 0.45 | 0.137 (n=56) | REJECTED | below_safety_margin(3634<16250), p_lower_below_threshold(0.14<0.75) |
| 66503896 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.001580 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0032 €) | — | 0.51 | 0.137 (n=56) | REJECTED | below_safety_margin(8<31), p_lower_below_threshold(0.14<0.75) |
| 66503896 | cbBTC→[pancakeswap_v3]→WETH→[pancakeswap_v3]→USDC→[pancakeswap_v3]→cbBTC | 0.001580 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0032 €) | — | 0.51 | 0.137 (n=56) | REJECTED | below_safety_margin(8<31), p_lower_below_threshold(0.14<0.75) |
| 66498282 | WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH | 0.022729 WETH | 0.000004 WETH | 0.000000 WETH | 0.000003 WETH | 0.000001 WETH (0.0014 €) | — | 0.50 | 0.288 (n=1741) | REJECTED | below_safety_margin(1129238581071<4545748938834), p_lower_below_threshold(0.29<0.75) |
| 66498282 | USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC→[pancakeswap_v3]→USDC | 29.142739 USDC | 0.005789 USDC | 0.000000 USDC | 0.004392 USDC | 0.001397 USDC (0.0013 €) | — | 0.48 | 0.288 (n=1741) | REJECTED | below_safety_margin(1397<5828), p_lower_below_threshold(0.29<0.75) |
| 66498282 | cbBTC→[pancakeswap_v3]→USDC→[pancakeswap_v3]→WETH→[aerodrome_slipstream]→cbBTC | 0.000640 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC | 0.000000 cbBTC (0.0012 €) | — | 0.47 | 0.288 (n=1741) | REJECTED | below_safety_margin(3<12), p_lower_below_threshold(0.29<0.75) |

## Fiabilité et décision
- Observations ghost : 9041 ; taux observé 0.244 ; borne inférieure crédible (0.9) 0.239 ; seuil 0.75 → **FIABILITÉ INSUFFISANTE**
- Statut de maturité : **FIABILITÉ INSUFFISANTE** — borne inférieure 23.9% < 75%
- Critères : ✅ chain_verified; ❌ tests_passed; ❌ contract_tested; ❌ financial_math_validated; ✅ no_critical_issues; ❌ simulations_realistic; ✅ reliability_documented; ❌ p_success_ge_threshold; ✅ emergency_stop_ok; ❌ budget_and_limits_configured; ❌ signer_available; ✅ data_fresh; ✅ model_calibrated

Fichiers : `*.json` (tout l'état), `*_opportunities.csv.gz` (candidats avec toutes les colonnes de coût : tous les positifs/simulés/étiquetés, puis les meilleurs négatifs, 30 000 lignes max — l'intégralité reste dans la base SQLite de la session).

Aucune transaction n'a été signée ni envoyée pendant cette session (mode ghost, lecture seule).
