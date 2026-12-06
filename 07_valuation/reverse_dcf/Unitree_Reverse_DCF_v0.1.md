# Unitree (688836.SS) — Reverse DCF v0.1 (2026-12-06) · Gate C first pass

Model: `unitree_reverse_dcf.py` · inputs: `unitree_assumptions.csv` · output: `unitree_reverse_dcf_output.txt`
Status: **preliminary**. Current share price is NOT verified (observed range CNY ~190–280bn market cap, Sep–Nov 2026, C-2026-0014), so results are shown across a market-cap grid.

## สรุป (Thai)
ที่ market cap ~CNY 200bn และ cost of equity 12% ราคาหุ้นต้องการให้ Unitree มี **net income ~CNY 30bn ในปี 2035** (≈50× recurring NI ปี 2025) → ที่ net margin 15% คือ **revenue ~CNY 200bn** (≈117× ปี 2025) และ **ขาย humanoid ~2.3 ล้านตัว/ปี** ที่ ASP CNY 60k — เท่ากับ **~89% ของ shipment ทั้งโลกปี 2035 ตามที่ Omdia คาด** (2.6m) ราคาปัจจุบันจึงไม่ใช่แค่ "จีนชนะ" แต่ต้องการให้ **Unitree บริษัทเดียวกินตลาดเกือบทั้งโลก พร้อม margin ที่สูงกว่าผู้ผลิตฮาร์ดแวร์ทั่วไป** ในอุตสาหกรรมที่มีคู่แข่ง 150+ ราย

## Method
Required 2035 net income = (market cap − net cash) × (1 + cost of equity)^10 ÷ exit P/E (20x). Back-solve revenue at 10/15/20% net margin; humanoid units at 70% humanoid revenue share and 2035 ASP of CNY 40k/60k/100k. Ignores interim dividends and future dilution (both make the requirement higher).

## Key results (net margin 15%, ASP CNY 60k)
| Market cap (CNY bn) | CoE 10% | CoE 12% | CoE 15% |
|---|---|---|---|
| 150 | 1.44m units (55% of 2035 industry) | 1.72m (66%) | 2.24m (86%) |
| 200 | 1.94m (75%) | 2.32m (89%) | 3.03m (116%) |
| 250 | 2.44m (94%) | 2.93m (113%) | 3.81m (147%) |
| 300 | 2.95m (113%) | 3.53m (136%) | 4.60m (177%) |

## What would make the price reasonable (the bull case must believe most of these)
1. The industry is far larger than Omdia's 2.6m units by 2035 (e.g., household humanoids at scale).
2. Unitree keeps a dominant share (FY2025 ~40% of global shipments) despite 150+ domestic competitors, Tesla, and state-backed rivals.
3. Net margin stays ≥15–20% while ASP falls ~60–75% from CNY 166k (FY2025) — the 9M2026 trend (gross margin 59.7%→54.0%, recurring NI −19%) points the other way.
4. Exit multiple stays high (a 30x exit P/E lowers requirements by one-third; the conclusion survives).

## Caveats
- Non-humanoid revenue (quadrupeds, components) is captured only via the 70% humanoid share; a larger non-humanoid business lowers required humanoid units proportionally.
- Simplified model (no explicit FCF path). A full DCF with bear/base/bull follows in Phase 4.
- Omdia's 2035 forecast is a single Tier-3 estimate (C-2026-0016); more long-range forecasts are needed.

## Investment judgment (preliminary)
At observed prices, Unitree is a **high-quality business priced for near-monopoly outcomes** — the classic gap between a great company and a great investment. Not a candidate for capital at these levels; it is, however, the key **sentiment gauge** for the Chinese humanoid equity complex (H13/H14) and a monitoring priority.
