# Batch E — Components / H5 bottlenecks (2026-12-06)

Rows: `batch_E_components.csv` C-2026-0400–0453 (54 rows; 32 Tier-1/2 from CNINFO/HKEX filings & IR records, rest WebSearch snippet-only). Validated with `tools/validate_registers.py` (OK). Outputs: `05_supply_chain/component_map.csv` (14 components), `05_supply_chain/Bottleneck_Assessment_v0.1.md`.

Key findings (FACT → claim IDs):
- Harmonic reducers are not a bottleneck: Leaderdrive utilisation 42.7% (2024) / 67.8% (2025), CNY 1.4bn project deferred to 2028 (0402); GM 41.1%→36.9%→~32.7% 9M26 (0400, 0404); Laifual (3952.HK) ~half the price per unit, 95% utilisation (0410–0412); HDS near-zero FY3/25 OP (0426).
- Roller screws: tiny realised revenue at negative GM (Wuzhou −9.33%, 0413) vs ~1.8m sets/yr announced capacity (0414, 0415); Hiwin 6-month lead time but no price rise (0429) → temporary.
- Thread grinders: scarce & long lead times (0406) but SMS bought for EUR 8.5m (0420); domestic machines at ~25–40% of import price (0407); Qinchuan/Huachen/Hengerda entering (0418–0422) → structural but fragile.
- Six-axis F/T already domestic-dominated (0433, 0434). Unitree is vertically integrated (0445). Only chips/memory show rising input prices (0446).
- Humanoid revenue immaterial at Tuopu 0.05%, Leili 0.77%, Wuzhou 0.48%, Fulai 0.18%, Inovance "tens of millions" (0441, 0442, 0438, 0413, 0447).

Dedup notes: builds on C-2026-0248–0258 (no duplicates; 0411 contradicts/refines 0248; 0413 contrasts 0256's 36.25% GM model). Conflicts flagged: snippet claiming Leaderdrive Q1-26 revenue CNY 487m contradicts filed H1-26 CNY 348.5m (not registered); claimed Sanhua–Leaderdrive Mexico JV not found in filings (noted in 0444).
Suggested H5 update: 45% → ~35% (integrator decision).
