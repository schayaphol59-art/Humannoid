# Batch D: Tier-1 OEM filings, 2026-12-06

Rows: `batch_D_oem_filings.csv` (C-2026-0300 to 0346, 47 rows; validator OK). Text extracts: `01_sources/raw/{ubtech_9880,swancor_688585,dobot_2432,horizon_9660}/`.

## Key Tier-1 metrics (FACT)

| Company (listing) | Metric | Value | Claim |
|---|---|---|---|
| UBTech 9880 HKEX (listed 2023-12-29) | FY25 revenue / full-size humanoid revenue | RMB 2,001.0m / 820.6m (41%) | 0301, 0302 |
| | FY25 full-size units sold | 1,079 (2024 ≈3) | 0303 |
| | FY25 group GM / humanoid GM | 37.7% / **not disclosed** (one segment) | 0306, 0307 |
| | FY25 net loss / OCF | −789.8m / −784.1m | 0308, 0309 |
| | 2025 placings | 71.78m H shares (+16.6%), RMB 5.78bn gross | 0311 |
| | Gross AR end-25 / aged >1 yr | 1,841.7m / 783.9m (provision 29.3%) | 0314 |
| | H1-26 revenue / GM / loss | 1,269.1m / 44.7% / −338.8m | 0320 |
| | H1-26 full-size units / revenue | 921 / 590.3m | 0321 |
| | H1-26 OCF / cash at 30 Jun | −749.5m / 2,325.6m | 0325, 0326 |
| Swancor 688585 SSE STAR (listed 2020-09-28); 58.6% held by AgiBot vehicle | Robot revenue to 30 Sep 26 | **nil**; 9M robot R&D RMB 359.6m | 0333–0335 |
| | Contract liabilities at 30 Sep 26 | RMB 200.1m | 0336 |
| Dobot 2432 HKEX (2024-12-23) | Embodied-AI revenue FY25 / H1-26 | RMB 20.0m (4%) / 45.2m (14.3%) | 0342, 0343 |
| Horizon 9660 HKEX (2024-10-24) | Non-auto revenue FY25 | RMB 201.1m (5.4%), no humanoid line | 0345 |
| Leju (unlisted; ChiNext IPO suspended 2026-09-30) | Prospectus data | **not obtained** | 0330, 0331 |
| AgiBot | HKEX application proof | **none** as of 2026-12-04 | 0340 |

## Customer type (INTERPRETATION)
- **UBTech uses:** its filings describe industrial "training" at auto plants (handling, sorting, QC), data-collection and testing centres, universities and training grounds, and guided-tour or expo duty.
- **UBTech revenue split:** humanoid revenue is never split by end use. 87% of FY25 full-size revenue, and 96% in H1-26, sits in an opaque "other sector-tailored" category (0305, 0323).
- **UBTech concentration:** one unnamed customer was 24% of H1-26 group revenue (RMB 308.5m; 0324). That size fits a large project-type buyer, not repeat factory orders. Unproven.
- **UBTech backlog:** the filings disclose no order backlog. Contract liabilities were RMB 91m at end-2025 and RMB 133m at mid-2026 (0318), against RMB 1–1.3bn of orders reported in the media.
- **Swancor:** its robots are consumer companion devices (an 88 cm humanoid and a transformable robot). 10,000 units have been produced, which is production level only, with no revenue recognised (0334, 0337). AgiBot's industrial business is not in the listed company.

## Margin pressure, dilution, receivables
- **Revenue per unit:** UBTech's full-size revenue per unit fell from about RMB 760k (FY25) to about RMB 641k (H1-26), down 16% (0304, 0322; ESTIMATE, mix and services included). Group GM rose on mix.
- **Cash burn:** H1-26 OCF was double H1-25. Cash halved after the RMB 1.67bn acquisition of Fenglong, a garden-machinery and auto-parts maker (0326).
- **Dilution:** UBTech issued +16.6% new shares in 2025 and has done no 2026 placings so far, leaving 505.4m shares (0312). Dobot raised RMB 1.71bn in 2025 placings (0344). Swancor took a CNY 450m related-party loan and trades at 1,767x P/E (0338, 0339).
- **Government receivables:** UBTech says its FY25 impairments are "primarily due to delayed payments from certain government-related customers" (0313). Government and SOE customers are 59% of collectively assessed AR (0316). AR is about 238 days net and about 336 days gross (0315). The 6–12-month AR bucket tripled to RMB 500m in H1-26 (0327).

## Contradictions with earlier claims
- **C-2026-0133:** "16,123 total humanoid units (+268.3%)" is absent from the English and Chinese H1-26 announcements and the Interim Report. Only 921 full-size units are verified. Its URL is eastmoney, so it should be tier 3, not tier 1. Media totals mix in small humanoids (12,759 in FY25; 0329).
- **C-2026-0221:** the "segment gross profit CNY 448m" is not in the filings.
- **C-2026-0130:** corroborated.
- **C-2026-0137** (Leju) is labelled tier 1 but sourced from 36kr and is unverified, so it should be tier 3. **C-2026-0126/0128/0129** (AgiBot) have no filing support.
- **UBTech 2024 OCF:** the results announcement says RMB 833.6m, while the audited statement says RMB 883.6m.

## Access limitations
- **Leju prospectus:** blocked. reportdocs.static.szse.cn is not allowlisted, listing.szse.cn returns 403, and https://www.szse.cn fails TLS. Leju's status comes from search snippets only (medium confidence).
- **AgiBot:** no HKEX prospectus exists.
- **Chinese HKEX PDFs:** they extract without CJK glyphs; numbers were cross-checked.
- Logged in `access_limitations.md`.
