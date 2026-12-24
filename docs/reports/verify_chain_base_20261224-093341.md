# Vérification du réseau `base` (chain id 8453) — 2026-12-24 09:33:41

RPC : `base-rpc.publicnode.com` · verdict : **TOUTES LES VÉRIFICATIONS BLOQUANTES PASSENT**

## Réseau
- block : 74572229
- block_time_measured_s : 0.2
- block_time_config_s : 2.0
- base_fee_gwei : 0.005117825
- priority_fee_gwei : 0.001
- latency_p50_ms : 66.2
- latency_max_ms : 73.9
- head_age_s : 1.2
- l1_fee_900B_eth : 8.65886304e-09
- native_price_usd : 1567.99745760769

## Vérifications
- ✅ `rpc_reachable` — base-rpc.publicnode.com in 111 ms
- ✅ `chain_id` — rpc=8453 config=8453
- ✅ `block_time` — measured 0.20 s vs config 2.0 s
- ✅ `head_fresh` — head age 1.2 s
- ✅ `rpc_latency` — p50 66 ms, max 74 ms
- ✅ `multicall3` — 0xcA11bde05977b3631167028862bE2a173976CA11 aggregate3 ok=True
- ✅ `eth_call_state_override` — supported
- ⚠️ `debug_traceTransaction` — unavailable (rpc failed after retries: unexpected character, expected a JSON value: line 1 column 1 (char 0)) → revert reasons come from eth_call replay
- ✅ `code:multicall3` — 0xcA11bde05977b3631167028862bE2a173976CA11 (3808 bytes) — source: mds1/multicall Multicall3 (same address on all chains)
- ✅ `code:wrapped_native` — 0x4200000000000000000000000000000000000006 (2041 bytes) — source: OP-stack WETH predeploy; bgd-labs/aave-address-book AaveV3Base WETH_UNDERLYING
- ✅ `code:dex:uniswap_v3` — 0x33128a8fC17869897dcE68Ed026d694621f6FDfD (24535 bytes) — source: @uniswap/sdk-core 7.19 BASE_ADDRESSES.v3CoreFactoryAddress
- ✅ `code:dex:uniswap_v2` — 0x8909Dc15e40173Ff4699343b6eB8132c65e18eC6 (13859 bytes) — source: @uniswap/sdk-core 7.19 V2_FACTORY_ADDRESSES[BASE]
- ✅ `code:dex:sushiswap_v2` — 0x71524B4f93c58fcbF659783284E38825f0622859 (11264 bytes) — source: sushi npm package evm/config/features/sushiswap-v2 (BASE factory)
- ✅ `code:dex:sushiswap_v3` — 0xc35DADB65012eC5796536bD9864eD8773aBc74C4 (24535 bytes) — source: sushi npm package: SushiSwap V3 factory on BASE / V2 factory on ARBITRUM
- ✅ `code:dex:pancakeswap_v3` — 0x0BFbCF9fa4f9C56B0F40a671Ad40E0805A091865 (5151 bytes) — source: @pancakeswap/v3-sdk FACTORY_ADDRESSES (BASE, ARBITRUM_ONE)
- ✅ `code:dex:pancakeswap_v2` — 0x02a84c1b3BBD7401a5f7fa98a384EBC70bB5749E (14075 bytes) — source: @pancakeswap/v2-sdk FACTORY_ADDRESS_MAP (BASE, ARBITRUM_ONE)
- ✅ `code:dex:aerodrome` — 0x420DD381b31aEf6683db6B902084cB0FFECe40Da (3516 bytes) — source: aerodrome-finance/contracts README (PoolFactory)
- ✅ `code:dex:aerodrome_slipstream` — 0x5e7BB104d84c7CB9B682AaC2F3d509f5F406809A (4958 bytes) — source: aerodrome-finance/slipstream README (CL PoolFactory, Base)
- ✅ `code:flash:MORPHO` — 0xBBBBBbbBBb9cC5e90e3b3Af64bdAF62C37EEFFCb (15623 bytes) — source: @morpho-org/morpho-ts addresses (BaseMainnet.blue / EthMainnet.blue)
- ✅ `code:flash:BALANCER_V2` — 0xBA12222222228d8Ba445958a75a0704d566BF2C8 (24512 bytes) — source: balancer/balancer-deployments addresses/base.json 20210418-vault
- ✅ `code:flash:AAVE_V3` — 0xA238Dd80C259a72e81d7e4664a9801593F98d1c5 (1933 bytes) — source: bgd-labs/aave-address-book AaveV3Base.POOL
- ✅ `code:token:WETH` — 0x4200000000000000000000000000000000000006 (2041 bytes) — source: OP-stack WETH predeploy; bgd-labs/aave-address-book AaveV3Base WETH_UNDERLYING
- ✅ `code:token:USDC` — 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913 (1852 bytes) — source: bgd-labs/aave-address-book AaveV3Base USDC_UNDERLYING (Circle native USDC)
- ✅ `code:token:USDbC` — 0xd9aAEc86B65D86f6A7B5B1b0c42FFA531710b6CA (2096 bytes) — source: bgd-labs/aave-address-book AaveV3Base USDbC_UNDERLYING; sushi npm tokens/base/USDbC
- ✅ `code:token:DAI` — 0x50c5725949A6F0c72E6C4a641F24049A917DB0Cb (5835 bytes) — source: sushi npm package evm/config/tokens/DAI (BASE)
- ✅ `code:token:cbETH` — 0x2Ae3F1Ec7F1F5012CFEab0185bfc7aa3cf0DEc22 (2096 bytes) — source: bgd-labs/aave-address-book AaveV3Base cbETH_UNDERLYING
- ✅ `code:token:cbBTC` — 0xcbB7C0000aB88B473b1f5aFd9ef808440eed33Bf (1550 bytes) — source: bgd-labs/aave-address-book AaveV3Base cbBTC_UNDERLYING
- ✅ `code:token:AERO` — 0x940181a94A35A4569E4529A3CDfB74e38FD98631 (4736 bytes) — source: sushi npm package evm/config/tokens/AERO (BASE)
- ✅ `code:opstack_gas_oracle` — 0x420000000000000000000000000000000000000F (2055 bytes) — source: OP-stack GasPriceOracle predeploy
- ✅ `token:WETH` — on-chain symbol=WETH decimals=18 / config WETH/18
- ✅ `token:USDC` — on-chain symbol=USDC decimals=6 / config USDC/6
- ✅ `token:USDbC` — on-chain symbol=USDbC decimals=6 / config USDbC/6
- ✅ `token:DAI` — on-chain symbol=DAI decimals=18 / config DAI/18
- ✅ `token:cbETH` — on-chain symbol=cbETH decimals=18 / config cbETH/18
- ✅ `token:cbBTC` — on-chain symbol=cbBTC decimals=8 / config cbBTC/8
- ✅ `token:AERO` — on-chain symbol=AERO decimals=18 / config AERO/18
- ✅ `factory:uniswap_v3` — V3 feeAmountTickSpacing(3000)=60
- ✅ `factory:uniswap_v2` — V2 allPairsLength=3096495
- ✅ `factory:sushiswap_v2` — V2 allPairsLength=6204
- ✅ `factory:sushiswap_v3` — V3 feeAmountTickSpacing(3000)=60
- ✅ `factory:pancakeswap_v3` — V3 feeAmountTickSpacing(2500)=50
- ✅ `factory:pancakeswap_v2` — V2 allPairsLength=67243
- ✅ `factory:aerodrome` — Solidly allPoolsLength=30149
- ✅ `factory:aerodrome_slipstream` — Slipstream tickSpacingToFee(100)=500
- ✅ `l1_fee_oracle` — getL1FeeUpperBound(900 B) = 0.000000009 ETH
- ✅ `pool_discovery` — 379 pools: {'uniswap_v3': 117, 'aerodrome': 148, 'aerodrome_slipstream': 78, 'pancakeswap_v3': 26, 'uniswap_v2': 8, 'sushiswap_v2': 1, 'sushiswap_v3': 1}
- ✅ `pools_with_depth` — 294 pools ≥ 20 000 $ (deepest: WETH/USDC uniswap_v3 73178765.44 $)
- ✅ `native_price` — ETH ≈ 1567.99745760769 $ (from the deepest WETH/stable pool)
- ✅ `flash:MORPHO` — fee 0.0 bps, capacity WETH 92,371.27, USDC 211,781,175.03, cbBTC 39,442.45
- ✅ `flash:BALANCER_V2` — fee 0.0 bps, capacity WETH 20.66, USDC 52,856.09, cbBTC 0.02
- ✅ `flash:AAVE_V3` — fee 5.0 bps, capacity WETH 18,291.20, USDC 24,514,515.74, cbBTC 3,374.66
- ✅ `flash_any_capacity` — at least one provider can lend a borrowable token

## Fournisseurs de flash loan (capacité en direct)
- MORPHO `0xBBBBBbbBBb9cC5e90e3b3Af64bdAF62C37EEFFCb` : frais 0.0 bps, vérifié=True, capacité {'WETH': 92371.26694908433, 'USDC': 211781175.0294, 'cbBTC': 39442.45085732}
- BALANCER_V2 `0xBA12222222228d8Ba445958a75a0704d566BF2C8` : frais 0.0 bps, vérifié=True, capacité {'WETH': 20.655898214779338, 'USDC': 52856.086707, 'cbBTC': 0.01666377}
- AAVE_V3 `0xA238Dd80C259a72e81d7e4664a9801593F98d1c5` : frais 5.0 bps, vérifié=True, capacité {'WETH': 18291.203072125532, 'USDC': 24514515.737482, 'cbBTC': 3374.66329062}

## Pools découverts (profondeur en USD, 30 premiers)

| pool | DEX | paire | frais (ppm) | profondeur $ |
|---|---|---|---|---|
| `0x6c561B44…` | uniswap_v3 | WETH/USDC | 3000 | 73178765.44 |
| `0x7AeA2E8A…` | uniswap_v3 | WETH/cbBTC | 500 | 23970160.8 |
| `0x01784ef3…` | aerodrome | WETH/VVV | 8600 | 7748955.07 |
| `0x8c708056…` | uniswap_v3 | WETH/cbBTC | 3000 | 6545011.19 |
| `0xd0b53D92…` | uniswap_v3 | WETH/USDC | 500 | 4928356.5 |
| `0xfBB6Eed8…` | uniswap_v3 | USDC/cbBTC | 500 | 4655673.16 |
| `0x72AB388E…` | pancakeswap_v3 | WETH/USDC | 100 | 2759879.11 |
| `0xC211e1f8…` | pancakeswap_v3 | WETH/cbBTC | 100 | 2635955.39 |
| `0x6cDcb1C4…` | aerodrome | USDC/AERO | 3000 | 2424166.72 |
| `0xd9eDC75a…` | aerodrome | WETH/KTA | 3000 | 2229497.33 |
| `0xb2cc224c…` | aerodrome_slipstream | WETH/USDC | 107 | 1860908.09 |
| `0xeC558e48…` | uniswap_v3 | USDC/cbBTC | 3000 | 1734583.35 |
| `0x1D2bdB71…` | uniswap_v3 | WETH/VVV | 10000 | 1374894.6 |
| `0x67A11022…` | uniswap_v3 | USDC/VVV | 3000 | 1364112.97 |
| `0x70aCDF2A…` | aerodrome_slipstream | WETH/cbBTC | 2500 | 1321273.31 |
| `0x5447F7FE…` | aerodrome | WETH/FAI | 10000 | 1316231.07 |
| `0x88A43bbD…` | uniswap_v2 | WETH/USDC | 3000 | 1082189.92 |
| `0x69bc1d35…` | aerodrome | USDC/SEND | 3000 | 1061019.67 |
| `0x6b0F53cb…` | aerodrome_slipstream | USDC/VELVET | 100 | 1060724.18 |
| `0xAEC085E5…` | uniswap_v3 | BNKR/WETH | 10000 | 1055713.19 |
| `0xC1a6FBeD…` | uniswap_v3 | CLANKER/WETH | 10000 | 981157.67 |
| `0x4e962BB3…` | aerodrome_slipstream | USDC/cbBTC | 544 | 980475.07 |
| `0x0392B12a…` | aerodrome_slipstream | WETH/ZEN | 1500 | 925839.73 |
| `0x80891885…` | aerodrome_slipstream | USDC/ZCHF | 500 | 898538.44 |
| `0x5116773e…` | uniswap_v3 | DRB/WETH | 10000 | 888268.67 |
| `0x3d5D1433…` | uniswap_v3 | WETH/AERO | 3000 | 850403.67 |
| `0x47f9e291…` | aerodrome_slipstream | cbBTC/ZEN | 2500 | 823252.9 |
| `0xADE9BcD4…` | uniswap_v3 | WETH/doginme | 10000 | 822374.05 |
| `0x80Cc0871…` | aerodrome_slipstream | USDC/SAPIEN | 4500 | 789802.74 |
| `0xb94b2233…` | pancakeswap_v3 | USDC/cbBTC | 100 | 711474.07 |

Empreinte de configuration : `5ac48b43cfe8a100` (toute modification des adresses exige une nouvelle vérification).