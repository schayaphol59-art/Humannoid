# Batch B: Prices, BOM and components (claims C-2026-0200 to 0261)

All evidence comes from search snippets because WebFetch was blocked. Confidence is medium at most.

## (a) Price erosion (list prices unless noted)
| Model / metric | Earlier | Later | Change |
|---|---|---|---|
| Unitree G1 base | CNY 99k / USD 16k (2024-05) | ~CNY 85k (2026) | -14% |
| Unitree R1 | CNY 39.9k (2025-07) | CNY 29.9k (2026-06-24) | -25% |
| Unitree humanoid ASP (prospectus) | CNY 593k (2023, 5 units) | CNY 260k (2024), ~CNY 167k (2025) | -72% (mostly product mix) |
| Unitree H1 → H2 | USD 90k (2024) | H2 base ~USD 29.9k with dummy hands; EDU ~USD 69k | n/a |
| AgiBot X2 | CNY 100k-400k (2025-05) | Youth Edition CNY 98k (2025-08) | — |
| AgiBot A2 Youth | CNY 198k list, CNY 168k promo (2025-08) | — | — |
| Leju Kuavo ASP | — | ~CNY 308k implied (2025) | -25.6% YoY |
| UBTech full-size (implied revenue per unit) | — | ~CNY 761k (2025, includes solutions) | — |
| UBTech U1 | — | CNY 119.8k-990k (2026-06) | — |
| Galbot consumer | — | CNY 79k-179k (2026-10) | — |
| Noetix Bumi | — | CNY 9,998 (2025-10); CNY 9,418 after subsidy (2026-06) | — |
| EngineAI PM01 | CNY 88k promotional price (to 2025-03) | — | — |
| Agility Digit | RaaS USD 8.5k/month + USD 25k fee; or purchase ~USD 200k | — | — |
| 1X NEO | USD 20k or USD 499/month (2025-10) | — | — |
| Tesla Optimus | Target USD 20-30k at scale; no sale price | — | — |
| Figure 03 | No public price (UNKNOWN) | — | — |
| China rental, G1 per day | CNY 15-20k (early 2025; peak ~30k) | ~CNY 2k (2026-10), some listings CNY 289 | about -90% |

## (b) BOM estimates
| Source (year) | Total | Breakdown |
|---|---|---|
| Goldman Sachs (2024) | USD 30-150k, down from 50-250k | Cost fell 40% in one year, against an expected 15-20% |
| BofA Institute (2025) | USD 35k (China-built), below USD 17k by 2030 | 2030 split from a secondary summary: actuators 51%, hands 19%, control/vision/sensors 14% |
| Morgan Stanley Almanac v3 (~2025) | Optimus Gen2: USD 46k with China supply, 131k without | Actuators USD 22k vs 58k; chips and software USD 3k vs 7k |
| McKinsey (2026-04) | USD 30-150k | Actuators 40-60%, sensing 10-20%, compute 10-15% |
| Qianzhan (2026) | ~CNY 140k at scale | Linear actuators 31%, rotary actuators 24%, hands 23% |
| Media (2026) | Unitree G1 base BOM CNY 41.6k | Joints CNY 27.5k (~66%) |
| Unitree prospectus (media) | Unit cost CNY 73k (2023) → 62k (9M2025) | — |

## (c) Component prices
| Component | Import / earlier | Domestic / latest |
|---|---|---|
| Harmonic reducer | Leaderdrive is said to price at 40-60% of HDS (one unverified source) | Leaderdrive ASP CNY 1,900 (2017) → 1,100 (2024); media table CNY 3-5k → 1.3-2k |
| Planetary roller screw | GSA/Rexroth reported to supply ~85% of Optimus screws; no import price found | ~CNY 2k (2024 estimate) → CNY 400-500 per set (2026 fundraising model, not a realised price) |
| Servo / frameless motor | CNY 2,000 | CNY 500 (weak source); no Kollmorgen price comparison found |
| Six-axis F/T sensor | ATI CNY 30k-105k (2023) | Domestic CNY 3k-10k, or "<CNY 5k" |
| Dexterous hand | Inspire CNY 50k (2023) | CNY 18-20k (2026); 6-DoF hands CNY 6-8k; CNY 9,999 for 20 DoF |
| Tactile sensor | Up to CNY 100k | "Hundred-yuan level" (company claim) |
| Jetson AGX Thor | Dev kit USD 3,499; T5000 module ~USD 2,999 (2025-08) | — |

## (d) What the evidence says about the hypotheses
- **H2 (rapid hardware cost reduction): strongly supported on price, less so on cost.** Entry prices fell from about CNY 99k to CNY 10-30k in two years. Prices for reducers, hands and sensors fell 40-90%. Goldman's estimates show a 40% one-year cost drop. The one cost series from a filing, though, shows Unitree's unit cost falling only ~15% while its ASP fell ~72%. Much of the "price erosion" is mix shift toward smaller, cheaper robots.
- **H4 (commoditisation hurts OEM profits): mixed.** Unitree kept ~60% gross margin and UBTech's full-size segment ran ~55%. Against that, Leju cut ASP 26% while its margin declined and losses widened. Leaderdrive's ASP and share both fell. Rental prices fell about 90%. Prototype robots are being cleared at CNY 50k per truckload. An insider attributes 50-60% of the 2026 price cuts to OEMs choosing to sacrifice margin. Chinese media widely call it a price war (价格战), though some suppliers dispute that. So far the margin pressure shows up in components and second-tier OEMs, not yet in the leader.
- **H5 (persistent bottlenecks): partly supported.** Planetary roller screws are the clearest bottleneck: under 20-30% domestic share and import dependence for Optimus. High-end six-axis F/T sensors are a partial one. McKinsey flags actuators and sensing. Harmonic reducers and hands look commoditised.
- **H0:** The rental collapse shows that exhibition and event demand is saturating.

## (e) Access limitations
- WebFetch failed for every host, including scmp, aol, ehangzhou and grabarobot, so every row rests on a search snippet.
- Several rows give pub_date as a year only, or a month inferred from context. Their notes say so.
- No UBTech contract discloses unit counts, so price per contract unit cannot be derived.
- Not found:
  - official price lists for Fourier, Booster, Galbot G1 or AgiBot A2
  - import prices for roller screws or Kollmorgen motors
  - original Chinese broker reports from 中信, 东吴 or 国泰君安
  - Shuanglin's "CNY 499" roller-screw price
