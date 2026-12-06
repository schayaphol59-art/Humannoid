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
