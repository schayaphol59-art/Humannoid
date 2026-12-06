# Evidence Register Schema (v1.0, 2026-12-06)

All material facts in this project live in one of two registers. Every other document cites
claim IDs instead of restating unsourced facts.

| File | ID prefix | Scope |
|---|---|---|
| `01_sources/claims_register.csv` | `C-YYYY-NNNN` | Everything except Chinese policy/funding/procurement |
| `12_china_policy_intelligence/Policy_Evidence_Register.csv` | `P-YYYY-NNNN` | Chinese policy, guidance funds, procurement, SOE actions |

`YYYY` = year the claim was registered (not the event year).

## Columns (both registers)

| Column | Required | Allowed values / format |
|---|---|---|
| claim_id | yes | `C-2026-0001` / `P-2026-0001` |
| claim | yes | One falsifiable sentence, English |
| classification | yes | `VERIFIED_FACT` \| `COMPANY_CLAIM` \| `ESTIMATE` \| `HYPOTHESIS` \| `UNKNOWN` |
| domain | yes | `shipments` `capacity` `pricing` `components` `technology` `economics` `policy` `funding` `procurement` `company` `trade` `labor` `market` `other` |
| hypotheses | no | Semicolon list, e.g. `H0;H12` |
| entity | no | Company / agency / fund the claim is about |
| metric | no | e.g. `units_shipped_2025` |
| value | no | Number only (no commas) |
| unit | no | e.g. `units`, `CNY`, `USD`, `%` |
| event_date | yes | Date/period of the underlying event or measurement (`2025`, `2025-H1`, `2025-11-27`) |
| source_url | yes | Direct URL. `NONE` only for UNKNOWN rows |
| publisher | yes | |
| pub_date | yes | `YYYY-MM-DD` or `YYYY-MM` |
| source_tier | yes | `1` filings/official stats/standards/peer-review; `2` company calls/IR/tech docs; `3` reputable journalism/research-firm press releases; `4` social/podcast/promo |
| deployment_level | no | For unit claims only: `order` `loi` `capacity` `production` `shipment` `paid_deployment` `active_utilization` |
| evidence_excerpt | yes | Short quote or paraphrase of the evidence (≤300 chars) |
| confidence | yes | `high` \| `medium` \| `low` |
| contradicting_claims | no | Semicolon list of claim IDs |
| notes | no | Definitions, caveats, how accessed (e.g. "search snippet only") |
| last_verified | yes | `YYYY-MM-DD` |

### Policy register additional columns

| Column | Format |
|---|---|
| jurisdiction | `national` or province/city name in English |
| policy_stage | `S1`–`S8` (see CLAUDE.md) |
| chinese_title | Original Chinese document or fund name |

## Rules

1. Tier 4 alone can never support `VERIFIED_FACT`.
2. Research-firm estimates (Omdia, TrendForce, GGII, Counterpoint, IDC) = `ESTIMATE`, Tier 3, even if widely quoted.
3. Company-reported numbers that are not in audited filings = `COMPANY_CLAIM`.
4. A claim accessed only via a search snippet (page not read) gets `confidence` no higher than `medium` and a note `snippet-only`.
5. Never edit a claim's substance in place. If evidence changes, add a new claim and list the old ID in `contradicting_claims`; note the supersession in `11_decision_journal/CHANGELOG.md`.
6. Unit claims must state `deployment_level`. "Shipments" ≠ "deployed" ≠ "in productive use".
