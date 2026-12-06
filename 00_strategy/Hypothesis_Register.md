# Hypothesis Register — v0.1 (2026-12-06)

Status vocabulary: OPEN · STRENGTHENED · WEAKENED · INVALIDATED · CONFIRMED.
Confidence = probability the hypothesis is true over the stated horizon. "Prior" = before Phase 1 evidence; updates are logged in `11_decision_journal/CHANGELOG.md` and never overwrite the prior.
Evidence columns cite claim IDs only.

Renumbering note: original H8 ("humanoids may fail vs alternatives") is promoted to **H0 (null hypothesis)**. H8 is retired as an ID to avoid confusion. H2 and H4 are tested jointly (cost-down → who keeps the savings). H11–H14 are new (added in Phase 0 critique).

---

## H0 — NULL: Humanoids fail to beat alternatives on cost per productive hour (to 2030)
- **Statement:** Through 2030, in no use case with >100k addressable workers per year does a humanoid deliver lower fully-loaded cost per productive hour than (a) human labor in that market AND (b) the best alternative automation (fixed automation, AMRs, wheeled mobile manipulators, cobots).
- **Why it matters:** If true, the investable thesis collapses to component optionality and narrative trading.
- **Prior confidence (CIO):** 55% true for 2030 horizon; ~25% true for 2035.
- **Supporting evidence:** —
- **Opposing evidence:** —
- **Key unknowns:** real uptime, task-success rate, supervision ratio (robots per human supervisor), useful life, maintenance cost.
- **Milestones that would reject H0:** a named customer reporting repeat orders ≥100 units for productive work with disclosed or inferable payback <3 years; humanoid ASP <USD 30k with >90% task success in a production setting; supervisor ratio ≥10:1.
- **Invalidation of H0:** two independent Tier 1–2 disclosures of humanoid fleets ≥500 units in productive (non-demo) use with repeat orders.

## H1 — China replicates its EV/solar manufacturing advantage in humanoids
- **Split:** H1a China wins on hardware cost and scale (production share). H1b China's deployment scale creates a data flywheel that makes its robots *more capable* (autonomy lead).
- **Prior:** H1a 75% · H1b 30%.
- **Key unknowns:** Is 2025 unit leadership productive deployment or research/education/demo (see H12)? Does deployment data transfer into model capability?
- **Milestones:** H1a — Chinese ASP for comparable spec <50% of Western peers sustained 2+ years; export share. H1b — Chinese models top independent manipulation benchmarks; foreign OEMs license Chinese datasets/models.
- **Invalidation:** H1a — Western OEM reaches cost parity at scale. H1b — Chinese fleets remain teleop/demo-heavy while Western labs lead on autonomous task benchmarks through 2028.

## H2 + H4 — Hardware costs fall fast; OEMs fail to keep the savings
- **Statement:** H2 humanoid BOM falls ≥15%/yr through 2030. H4 consequently most OEMs earn sub-cost-of-capital returns; savings pass to customers or to non-commoditized layers.
- **Prior:** H2 70% · H4 70%.
- **Milestones:** list/transaction price series; OEM gross margins in filings (UBTech, Unitree prospectus, others); number of OEMs (consolidation vs proliferation).
- **Invalidation of H4:** a leading OEM sustains >35% gross margin and positive FCF at >10k units/yr while prices fall.

## H3 — Open-source models, shared data and simulation accelerate development
- **Note:** Not China-specific; benefits all; erodes moats (links to H9).
- **Prior:** 70% (that it accelerates); impact on *who profits* is the real question.
- **Milestones:** capability of open VLA models vs closed; adoption of open datasets (e.g., Open X-Embodiment, AgiBot World, RoboMIND) in commercial stacks.
- **Invalidation:** closed models show a widening, durable lead on real-world task benchmarks.

## H5 — Some components become persistent (structural) bottlenecks
- **Statement:** At least one component category retains pricing power (>40% gross margin for leaders, price decline <5%/yr) for ≥5 years despite Chinese competition.
- **Candidates to test:** precision grinding/manufacturing equipment for roller screws & reducers, high-end bearings, edge AI compute, tactile sensing, high-torque-density actuators.
- **Prior:** 45%. (Chinese scale-ups historically turn bottlenecks temporary.)
- **Invalidation per component:** domestic Chinese supplier reaches spec parity with price <60% of incumbent and wins share at top OEMs.

## H6 — US and others respond with tariffs, export controls, subsidies, local-content rules
- **Prior:** 80% that meaningful restrictions on Chinese humanoids/components occur in the US by 2028.
- **Investment relevance:** ambiguous — protects Western OEMs' margins but raises their costs; fragments markets (Scenario C).
- **Milestones:** Federal Register / BIS / Commerce ICTS actions; EU measures; bills naming humanoids.
- **Invalidation:** No restrictive action by end-2028 despite Chinese export growth.

## H7 — Industrial adopters are the largest beneficiaries (rewritten)
- **Rewritten statement:** Adopters with *structural moats and high labor-cost-to-revenue ratios* capture durable benefit; adopters in competitive industries pass savings to consumers.
- **Prior:** 50%. Hard to make investable before Gate A passes.
- **Invalidation:** adopter margins do not improve vs non-adopting peers 3+ years after scaled deployment.

## H9 — AI progress shortens the durability of IP and engineering moats
- **Prior:** 60%.
- **Milestones:** time from frontier demo to open replication; patent litigation outcomes; price of "brain" licenses.
- **Invalidation:** a hardware/IP leader maintains share and margin through multiple AI generations.

## H10 — Alpha lies in underfollowed second-order beneficiaries (rewritten)
- **Rewritten statement:** Mispricing is more likely in (a) non-Chinese incumbents whose robotics option is priced near zero, or (b) beneficiaries of falling hardware cost, than in Chinese A-share humanoid concept stocks, which are likely over-followed.
- **Prior:** 55%.
- **Test:** reverse DCF of concept-stock baskets vs incumbents; analyst coverage counts.
- **Invalidation:** concept-stock valuations imply only conservative volumes (i.e., not over-discounted optimism).

## H11 — NEW: The "brain" layer (foundation models + compute) captures a disproportionate share of profit
- **Prior:** 45%.
- **Milestones:** software/licensing revenue per robot; OEMs paying third parties for models; Nvidia robotics revenue disclosure.
- **Invalidation:** OEMs vertically integrate models successfully and open-source models make the layer free.

## H12 — NEW: Current (2025–26) humanoid demand is mostly research, education, exhibition and government demonstration
- **Prior:** 70% that >60% of 2025 units went to non-productive uses.
- **Why it matters:** Determines how to read "China shipment share" claims and whether S5 demand converts to S7.
- **Test:** IPO prospectus revenue breakdowns; procurement records; rental-market evidence.
- **Invalidation:** Tier-1 evidence that >50% of a top-3 OEM's 2025 units went to productive paid deployment.

## H13 — NEW: Timing / capital cycle — equities peak before adoption
- **Statement:** Capital inflow into humanoids (company formation, funding, IPOs) in 2025–27 exceeds what near-term demand supports; listed humanoid-concept equities experience a ≥50% drawdown from peak before scaled adoption.
- **Prior:** 60%.
- **Milestones:** count of OEMs, funding rounds, IPO pipeline, regulators' warnings, price wars, OEM failures.
- **Invalidation:** consolidation happens without a sector-wide drawdown, with revenue growth matching valuation.

## H14 — NEW: A-shares overreact to S1–S3 policy signals and underreact to S6–S8
- **Statement:** Market prices policy announcements quickly and fully, but under-prices verified deployment and cash-flow evidence.
- **Prior:** 50% (testable).
- **Test:** event study on solar/EV/battery and 2023–26 humanoid policy events (Historical_Policy_Backtest.md).
- **Invalidation:** no significant post-announcement drift difference between S1–S3 and S6–S8 events.

---

## Investor pre-registration (to be completed by the investor before Phase 2)
For each hypothesis the investor states: own confidence (%), and "the evidence that would change my mind is ___".
| ID | Investor confidence | Evidence that would change my mind |
|---|---|---|
| H0 | | |
| H1a | | |
| H1b | | |
| H2/H4 | | |
| H5 | | |
| H6 | | |
| H7 | | |
| H9 | | |
| H10 | | |
| H11 | | |
| H12 | | |
| H13 | | |
| H14 | | |
| China government–industry alignment creates an investable edge | | |

---

## Evidence update #1 — 2026-12-06 (Phase 1 batch 1; priors above are preserved)

| ID | Prior | Updated | Direction | Key evidence (claim IDs) | Note |
|---|---|---|---|---|---|
| H0 | 55% | 60% | ↑ | C-2026-0107, C-2026-0010, P-2026-0062 | No repeat productive-use orders found; partly absence-of-evidence at an early stage |
| H1a | 75% | 80% | ↑ | C-2026-0004, C-2026-0100/0101, P-2026-0019/0020 | China dominates production & shipments under every definition |
| H1b | 30% | 30% | = | P-2026-0034 | Data infrastructure exists (training grounds, RoboMIND); no evidence yet of capability lead |
| H2 | 70% | 75% | ↑ | C-2026-0005, C-2026-0204/0205, C-2026-0248–0254 | Prices falling fast; costs falling slower |
| H4 | 70% | 75% | ↑ | C-2026-0009, C-2026-0011, C-2026-0012 | Leader's gross margin 59.7%→54.0% and recurring profit −19% YoY while revenue +56% |
| H5 | 45% | 45% | = | C-2026-0257, C-2026-0251/0252, C-2026-0248 | Reducers commoditising; roller screws & high-end F/T sensors remain candidates |
| H12 | 70% | 85% | ↑ | P-2026-0061/0062, C-2026-0008, C-2026-0237/0238, C-2026-0107 | ~5% of 2025 units in paid productive work (range 2–10%) |
| H13 | 60% | 70% | ↑ | P-2026-0008 (Tier 1), C-2026-0009, P-2026-0019 vs C-2026-0108/0110, C-2026-0014 | Regulator bubble warning; production ≈2× shipments; rental −90%; listing-day +629% |
| H10 | 55% | 60% | ↑ | C-2026-0014, C-2026-0002 | A-share leader at ~CNY 190–280bn vs FY25 revenue CNY 1.7bn (reverse DCF pending) |
| H14 | 50% | 50% | = | — | Not yet tested |
| Others | — | unchanged | | | No material new evidence |

Investor-level read-across: the **national-success thesis strengthened; the shareholder-return thesis for Chinese humanoid OEMs at current prices weakened.**

---

## Evidence update #2 — 2026-12-06 (Phase 1 batch 2: OEM filings, components, policy originals)

| ID | #1 | Updated | Direction | Key evidence (claim IDs) | Note |
|---|---|---|---|---|---|
| H0 | 60% | 60% | = | C-2026-0147 (counter: BMW/Figure company claim), batch D customer data | Still no Tier-1 evidence of repeat productive orders; one Western company claim of production support |
| H2 | 75% | 80% | ↑ | C-2026-0407, 0411, 0414/0415, 0433/0434 | Price collapse and capacity overshoot across almost every mechanical component |
| H4 | 75% | 80% | ↑ | C-2026-0400/0404 (Leaderdrive GM 41.1%→~32.7%), UBTech losses & receivables (batch D), C-2026-0012 | Margin pressure now visible at OEM and component level in filings |
| H5 | 45% | **35%** | ↓ | C-2026-0402, 0411–0415, 0420, 0433, 0445 | Mechanical "bottlenecks" are temporary; only edge compute looks structural and its TAM is tiny (C-2026-0449); thread grinders a fragile candidate |
| H10 | 60% | 55% | ↓ | C-2026-0413, 0438, 0441, 0442, 0427 | "Concept" suppliers have immaterial humanoid revenue (0.05–0.8%); bottleneck route to second-order alpha weakened |
| H11 | 45% | 45% | = | C-2026-0446, 0449, 0450 | Compute is the only rising-price input but small in absolute value near-term |
| H12 | 85% | **90%** | ↑ | P-2026-0100+ (256号 scenario quotas: ≥20 per province, ≥10 per central SOE), batch F (up to 70% of H1 output to training centres, snippet), UBTech government receivables (batch D) | Policy is manufacturing S5 demand |
| H13 | 70% | **75%** | ↑ | batch F financing & IPO queue; Unitree inventory +177% vs revenue +56%; Swancor 1,767x P/E (batch D) | Late-cycle capital signals strengthening |
| H14 | 50% | 50% | = | batch F policy-event dates | Event study ready to run (Phase 2) |
| Others | — | unchanged | | | |

**Variant-view revision:** Phase 1 v0.1 suggested the market may be "pricing the wrong layer" with value accruing to component bottlenecks. Batch E evidence **weakens that leg**: China's scale-up is commoditising components as fast as OEMs. Remaining candidate value pools: edge compute (small), thread-grinding equipment (fragile), and — conditional on Gate A — adopters with moats. This is recorded as a change of view, not a rewrite.
