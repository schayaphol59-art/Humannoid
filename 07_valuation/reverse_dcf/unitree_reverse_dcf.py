#!/usr/bin/env python3
"""Reverse DCF (simplified exit-multiple form) for Unitree (688836.SS).

Question: what 2035 net income / revenue / humanoid units does today's market cap require,
if an investor wants to earn the cost of equity to 2035 and exit at a mature P/E?
Ignores interim dividends and dilution (both would raise the requirement modestly).
Inputs: unitree_assumptions.csv (every input traceable to a claim ID or labelled ESTIMATE).
"""
import csv
from pathlib import Path

A = {r["parameter"]: r["value"] for r in csv.DictReader(open(Path(__file__).with_name("unitree_assumptions.csv")))}
grid = lambda k: [float(x) for x in A[k].split(";")]
net_cash = float(A["net_cash"])
years = int(A["horizon_year"]) - 2025
exit_pe = float(A["exit_pe"])
hum_share = float(A["humanoid_rev_share_2035"])
ref_units = float(A["industry_reference_2035_units"])

print(f"Horizon {years}y, exit P/E {exit_pe:.0f}x, net cash CNY {net_cash}bn, humanoid share of revenue {hum_share:.0%}\n")
print("mktcap  CoE   req_NI_2035  | revenue needed (bn) @ net margin 10/15/20% | Unitree humanoid units needed @15% margin, ASP 40k/60k/100k | as % of 2.6m industry @60k")
for mc in grid("market_cap_grid"):
    for r in grid("cost_of_equity_grid"):
        ev = mc - net_cash
        ni = ev * (1 + r) ** years / exit_pe                     # CNY bn required net income in 2035
        revs = [ni / m for m in grid("net_margin_grid")]
        rev15 = ni / 0.15
        units = [rev15 * hum_share * 1e9 / asp for asp in grid("humanoid_asp_2035_grid")]
        share = units[1] / ref_units
        print(f"{mc:5.0f}  {r:4.0%}  {ni:7.1f}bn   | " + " / ".join(f"{x:6.0f}" for x in revs)
              + "   | " + " / ".join(f"{u/1e6:5.2f}m" for u in units) + f"   | {share:5.0%}")
print(f"\nFY2025 reference: revenue CNY {A['fy2025_revenue']}bn, recurring NI CNY {A['fy2025_recurring_np']}bn, humanoid units sold 5,215.")
