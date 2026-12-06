# Batch A — Shipments, deployment and capacity (2026-12-06)

All numbers are search-snippet reads (WebFetch blocked), so confidence is capped at medium. IDs refer to `batch_A_shipments.csv`.

## (a) Shipment Truth Table (2025)

| OEM | 2025 units | Level | Tier | End-use mix known? | IDs |
|---|---|---|---|---|---|
| AgiBot | ~5,100–5,200 (includes wheeled; ~1,300 full-size) | shipment | 3 | No | 0126–0128 |
| Unitree | 5,215 sold / >5,500 shipped (company) / 4,200 (Omdia) | shipment | 1/2/3 | **Yes**: 73.6% research/education, 17.4% display, 9.0% industrial (revenue) | 0115–0120 |
| UBTech | 1,079 full-size | shipment (revenue recognised) | 1 | Partly (government data-collection orders) | 0130–0132 |
| Leju | 577 sold, 71 self-used | shipment | 1 | No | 0137 |
| Galbot | n/a (H1 2026 >1,100) | — | 3 | Retail/pharmacy | 0138–0139 |
| EngineAI | "hundreds" | shipment | 3 | No | 0140 |
| Kepler | "several thousand" framework agreements | loi | 3 | No | 0141 |
| Fourier | unknown | — | — | No | 0142 |
| Xiaomi | internal pilots | active_utilization | 3 | Internal | 0143 |
| Tesla | ~150 (Omdia) vs ~800 implied (Counterpoint) | production | 3 | Internal | 0101, 0105, 0144 |
| Figure | ~150 | shipment | 3 | BMW pilot | 0101, 0147 |
| Agility | ~150 | paid_deployment (GXO) | 3 | Logistics | 0101, 0148 |
| Apptronik / 1X / Boston Dynamics | undisclosed | capacity / order / loi | 2–3 | — | 0149–0151 |

**Market totals for 2025:**
- Omdia: 13,317 shipments, 87% made in China (0100, 0101)
- Counterpoint: ~16,000 installations, more than 80% in China (0104)
- IDC: ~18,000 shipments (0102)
- Interact Analysis: >20,000 produced, more than 90% in China (0106)

**2024 baseline:** about 2,000–3,000 units, derived from growth rates rather than published.

**2026 so far:**
- H1 2026: 19.1k (SAG), 22k (Counterpoint), 25k (IDC) (0108, 0110, 0111)
- Q1–Q3 2026: Counterpoint >38k (0112)

## (b) Where sources disagree

- **Different metrics.** Omdia counts shipments (partly from company data), Counterpoint counts installations and Interact counts production.
- **Form factor.** AgiBot and Galbot counts include wheeled robots; Unitree's figure covers pure humanoids only (0115).
- **UBTech's headline total.** Its H1 2026 "16,123 humanoids" includes small units; only 921 are full-size (0133).
- **China share.** 87% and 97% measure where robots are made; >80% and >85% measure where they are used.
- **Unitree.** Sold 5,215, shipped >5,500, produced >6,500 (0118). The gap is not explained.
- **Tesla.** Omdia and Counterpoint differ about fivefold, probably because Counterpoint counts internal units.
- **TrendForce.** Its forecast of +700% for 2026 implies a 2025 base of only ~6–7k units, so its definition is narrower (0113).

## (c) Share of 2025 units in productive paid work

Evidence:
- Interact Analysis: ~10% of units went to "real-world" use, mostly subsidised proofs of concept (0107).
- Unitree (Tier 1): 9% of humanoid revenue was industrial, and 50–70% of that was guided tours, leaving ~3–5% for real work (0119, 0120).
- IDC ranks industrial use last of five applications (0103).
- The largest orders went to government data-collection centres (0132) or came from strategic investors (0139).

**Best estimate:** ~5% of 2025 units were in paid industrial or logistics work (range 2–10%). Sustained productive use was probably below 3%. Adding paid reception and guided tours gives ~15–25%. Research, education, data collection and entertainment took ~60–75%. This supports H12 (medium confidence).

**Capacity versus 2026 actuals:**
- UBTech: target 5,000; H1 actual 921 (0133, 0134)
- Unitree: plans 75k a year of capacity; produced ~12k in 2026 through July (0122, 0123)
- Tesla: 1M-a-year line planned, no output disclosed (0145)
- Figure: 350+ shipped against 12k-a-year capacity (0146)

## (d) Access limitations

- WebFetch failed on every host tried (thepaper.cn, bjd.com.cn), so no primary page was read. All rows are snippet-only.
- I did not read the UBTech HKEX PDF, the Unitree prospectus, or the full Omdia, IDC and Counterpoint reports.
- I found no figures from GGII, Goldman Sachs or TrendForce (actuals). There is no AgiBot prospectus yet.
- The integrator should log these gaps in `01_sources/access_limitations.md`.
- Suggested follow-ups:
  - Agility's S-4 and 10-K, for fleet numbers
  - The Unitree prospectus application table
  - UBTech's annual report, for the customer mix
