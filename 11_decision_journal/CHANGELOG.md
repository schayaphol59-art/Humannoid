# CHANGELOG — assumptions, hypotheses, conclusions

Each entry: date · what changed · hypothesis affected · confidence ↑/↓/= · valuation impact · further work.

## 2026-12-06 — v0.1 initialization
- Created project structure, CLAUDE.md, evidence schema, registers, Hypothesis Register v0.1 (CIO priors recorded).
- Decided to not keep a separate source_log.csv: source metadata lives in the claims registers (simpler, one backbone).
- Phase 1 batch 1 research launched: shipments/capacity truth table (C-0100…), pricing/BOM (C-0200…), China policy/funds/procurement (P-0001…).

## 2026-12-06 — Phase 1 batch 1 merged
- **What changed:** 199 claims registered (128 C, 71 P), fund tracker (19), procurement tracker (11). First Tier-1 documents read directly: Unitree final prospectus + Q3 2026 report; NDRC 2025-11-27 transcript.
- **Corrections:** C-2026-0117 revenue (1,708m → audited 1,699.27m, see C-2026-0002); C-2026-0119 end-use split not found in final prospectus → confidence low (C-2026-0010); C-2026-0116 Omdia Unitree estimate understates Tier-1 shipments (C-2026-0004).
- **Hypotheses:** H0 ↑, H1a ↑, H2 ↑, H4 ↑, H10 ↑, H12 ↑↑, H13 ↑ (see Hypothesis_Register evidence update #1).
- **Valuation impact:** none computed yet; Unitree flagged as Gate C/reverse-DCF priority (implied expectations appear extreme).
- **Environment:** investor's Default environment network allowlist extended (2026-12-06) with official filing/government hosts; SEC and ccgp.gov.cn still return 403.
- **Further work:** Tier-1 upgrade pass; production-vs-shipments reconciliation; supply-chain batch; red-team pre-mortem.

## 2026-12-06 — Phase 1 batch 2 merged
- **What changed:** +103 claims (D: 47 OEM filings, E: 54 components, T2: 2 valuation inputs) and +47 policy claims (F). Totals: 231 C + 118 P = 349 claims; Tier 1–2 = 45% (from 23%); 120 high-confidence.
- **Corrections:** C-2026-0133 (UBTech "16,123 units" not in filings → low, see C-2026-0321); C-2026-0221 (UBTech humanoid gross profit not disclosed → low); C-2026-0137 (Leju prospectus unobtainable → low, effective tier 3).
- **Hypotheses:** H2 ↑, H4 ↑, H5 ↓ (45→35), H10 ↓ (60→55), H12 ↑ (85→90), H13 ↑ (70→75). See Hypothesis_Register update #2.
- **View change:** component-bottleneck variant view weakened (see register note).
- **Valuation:** Unitree reverse DCF v0.1 added (07_valuation/reverse_dcf): at ~CNY 200bn mkt cap / 12% CoE the price requires ~2.3m humanoid units/yr in 2035 at CNY 60k ASP ≈ 89% of Omdia's 2035 global forecast.
- **Acceptance criterion issue:** "≥60% Tier 1–2" is structurally hard because market-size and shipment data are inherently Tier-3 research-firm estimates. Proposed (for investor approval, NOT applied): "every material financial fact cited in a conclusion is Tier 1–2 or explicitly labelled ESTIMATE".
