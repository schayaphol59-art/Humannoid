# PROJECT HUMANOID — Operating Rules

Global humanoid robotics & physical-AI investment research system. Charter: `00_strategy/Research_Charter_v0.1.md` (approved 2026-12-06).
This is a **decision-quality system, not a stock-recommendation engine**. Cash is always an acceptable answer.

## 1. Decisions this system serves
1. Does the humanoid / physical-AI theme deserve any capital at all, and when?
2. If yes, which securities (and which layer of the value chain)?
3. At what price / under what conditions (entry, sizing input, exit, invalidation)?
Any work that does not move one of these decisions is deprioritized.

## 2. Hard prohibitions (no exceptions without explicit investor authorization in chat)
- Never execute trades, access brokerage accounts, or handle credentials.
- Never use paid data services or incur costs.
- Never publish research externally (artifacts, public repos, posts).
- Never fabricate sources, numbers, customers, shipments, market shares, URLs or dates.
- Never simulate research results when a source cannot be accessed — log it in `01_sources/access_limitations.md`.

## 3. Language
- Research files, registers, models: **English** (precision, traceability).
- Executive summaries, memos' summary section, monthly briefs, chat reports to the investor: **Thai**, keeping English technical/financial terms.
- Always separate: FACT (cite claim ID) / INTERPRETATION / SPECULATION / INVESTMENT JUDGMENT.

## 4. Evidence protocol
- Schema: `01_sources/schema.md`. Registers: `01_sources/claims_register.csv` (C-IDs), `12_china_policy_intelligence/Policy_Evidence_Register.csv` (P-IDs).
- **No claim ID → not a fact.** Material numbers in any document must cite a claim ID.
- Source tiers: 1 filings/official stats/standards/peer-review · 2 company calls/IR/tech docs · 3 reputable journalism & research-firm press releases · 4 social/podcast/promo (hypothesis generation only).
- Classifications: VERIFIED_FACT · COMPANY_CLAIM · ESTIMATE · HYPOTHESIS · UNKNOWN.
- Unit ladder — always state which: order → LOI → capacity → production → shipment → paid deployment → active utilization.
- New research lands in `01_sources/staging/` first; it is reviewed, de-duplicated and merged by the integrator. Run `python3 tools/validate_registers.py` after every merge.
- Network: the shell can reach official filing/government hosts on the environment allowlist (cninfo, SSE, SZSE, HKEX, gov.cn, MIIT, NDRC, MOF, MOST; SEC and ccgp return 403). Other sites only via the WebSearch tool (WebFetch fails). See `01_sources/access_limitations.md`. Record every failure.
- Raw PDFs stay out of the repo (keep them in the scratchpad); commit only short text extracts of key tables under `01_sources/raw/<company>/`.

## 5. China policy protocol (P0 workstream)
Stages: S1 strategic intent · S2 formal industrial policy · S3 budget/fund established · S4 capital actually deployed · S5 government/SOE procurement · S6 real-world industrial deployment · S7 repeat unsubsidized commercial demand · S8 sustainable profit/FCF.
- Announced fund size ≠ raised ≠ invested. Unknown ≠ zero (leave blank).
- Flag companies whose demand stays at S5 without S7 evidence.
- Keyword list: `12_china_policy_intelligence/China_Policy_Master_Thesis.md` §Keywords.

## 6. Hypotheses
Live register: `00_strategy/Hypothesis_Register.md` (H0–H14). H0 (humanoids lose to alternative automation) is the null and is tested first (Gate A).
Research sequence: Gate A unit economics → Gate B profit pool → Gate C what is priced in.

## 7. Versioning — never silently rewrite
- Conclusions live in versioned files (`*_v0.1.md`, `*_v0.2.md`); old versions are kept.
- `11_decision_journal/journal.md` is append-only. `11_decision_journal/CHANGELOG.md` records every assumption change.
- Every update answers: What changed? Which hypothesis? Confidence ↑/↓? Valuation impact? Further work needed?
- Commit after every working session (container is ephemeral).

## 8. Company evaluation
1. **Gate (pass/fail):** governance & accounting red flags · investable by the investor (see `00_strategy/Investor_Constraints.md`) · sanctions/delisting/VIE risk acceptable · verified robotics exposure OR clearly identifiable option value.
2. **Business Quality Score** (0–100, excludes valuation): competitive advantage 20 · structural demand 15 · verified robotics exposure 15 · bottleneck/pricing power 20 · financial quality & capital efficiency 20 · risk resilience 10.
3. **Expected return:** probability-weighted IRR from bear/base/bull vs hurdle rate; reverse DCF states what the price implies.
4. **Evidence confidence:** A (Tier-1 dominated) · B · C · D (mostly Tier 3–4). No score when critical evidence is missing.
A high score is never an automatic buy.

## 9. Valuation standards
- Value the whole company (existing business + robotics), never hypothetical robotics revenue alone.
- Robotics revenue = industry production × content per robot × share, adjusted for price erosion, capacity, customer concentration, revenue-recognition timing.
- Bear/base/bull + reverse DCF mandatory; every input traceable to a claim ID or labeled ESTIMATE in the model's assumptions CSV.
- Python only in `03_economics/`, `07_valuation/` and `tools/` (standard library, pandas/numpy). No databases, dashboards or APIs.

## 10. Agents
Main session = CIO/integrator (owns hypotheses, economics, game theory, scenarios, valuation, synthesis).
Subagents only for bounded, parallel evidence collection (China policy, supply chain, technology, company verification, non-China geopolitics) and for the Red Team.
- Subagents must return register-format CSV rows + a short summary into `01_sources/staging/`.
- Red Team runs in a fresh context and receives only the thesis + registers, never the bullish reasoning chain.

## 11. Templates
- Company memo: `06_companies/memo_template.md`
- Monitoring indicators: `10_monitoring/indicators.csv`

## 12. Session start checklist
1. Read `11_decision_journal/CHANGELOG.md` (latest entries) and `journal.md` tail.
2. Check open questions in `00_strategy/Hypothesis_Register.md`.
3. Check `01_sources/staging/` for unmerged research.
4. State the decision this session serves before doing research.
