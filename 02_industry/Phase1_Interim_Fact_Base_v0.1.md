# Phase 1 Interim Report — Fact Base v0.1 (2026-12-06)

สถานะ: **Interim (batch 1 จาก 2)** — ยังไม่ผ่าน acceptance criteria ของ Phase 1 (ดู §7)
Registers: `01_sources/claims_register.csv` (128 claims) · `12_china_policy_intelligence/Policy_Evidence_Register.csv` (71 claims) · Fund tracker (19) · Procurement tracker (11)
ข้อจำกัดสำคัญ: claims ส่วนใหญ่มาจาก search snippets (ดู §7) — ตัวเลขที่ระบุ "Tier 1" ด้านล่างอ่านจากเอกสารต้นฉบับโดยตรงแล้ว

---

## 1. Bottom line

1. **"จีนชนะเชิงปริมาณ" แข็งแรงขึ้น แต่ "ผู้ถือหุ้นได้กำไร" อ่อนลง** — สองเรื่องนี้เริ่มแยกทางกันเหมือน pattern ของ solar/EV
2. **Demand ปัจจุบันส่วนใหญ่ยังไม่ใช่งาน productive** — research/education, display/entertainment, และ data-collection centres ที่ภาครัฐ/SOE ซื้อ ผมประเมินว่า paid industrial/logistics work ≈ **~5% ของ units ปี 2025 (ช่วง 2–10%)** [ESTIMATE, C-2026-0107, C-2026-0119, P-2026-0061/0062]
3. **สัญญาณ capital cycle ช่วงปลายเริ่มชัด**: NDRC เตือนเรื่อง 150+ บริษัทและการ "扎堆上市" (Tier 1, อ่านต้นฉบับแล้ว), ค่าเช่า G1 ลดลง ~90%, production ของจีน H1 2026 (>40k) ≈ 2 เท่าของ shipment estimates (19–25k), และ **ผู้นำตลาดเองเริ่ม margin ลด**
4. **Unitree (688836.SS) — ข้อมูล Tier 1 ชิ้นแรกที่สำคัญที่สุด**: revenue โต แต่ gross margin และ recurring profit ลดลง ขณะที่ตลาดให้ market cap ~CNY 190–280bn → ราคาสะท้อน expectations ที่สูงมาก (ยังต้องทำ reverse DCF)
5. **Gate A (H0) ยังไม่มีหลักฐานว่าผ่านใน use case ใด** — ยังไม่พบ repeat order สำหรับงาน productive ที่มีขนาดมีนัยสำคัญ

## 2. Shipments & deployment truth table (2025)

| OEM | 2025 units | Deployment level | Evidence | Claim IDs |
|---|---|---|---|---|
| Unitree | prod 5,716 / ship 5,511 / **sold 5,215** | shipment (revenue recognised) | **Tier 1 prospectus** | C-2026-0004 |
| AgiBot | ~5,100–5,200 (รวม wheeled; full-size ~1,300) | shipment | Tier 3 estimates | C-2026-0126–0128 |
| UBTech | 1,079 full-size (rev CNY 821m) | shipment | Tier 1 (HKEX, snippet) | C-2026-0130 |
| Leju | 577 sold, 71 ใช้เอง, 860 produced | shipment | Tier 1 prospectus (snippet) | C-2026-0137 |
| Tesla | ~150 (Omdia) vs ~800 (Counterpoint implied) | internal production | Tier 3 | C-2026-0101, 0105 |
| Figure / Agility | ~150 each | pilot / paid deployment (GXO) | Tier 3 | C-2026-0101, 0147–0148 |
| Galbot / EngineAI / Fourier / Kepler | ไม่มีตัวเลขเชื่อถือได้ / LOI | — | Tier 3 | C-2026-0138–0142 |

**ตลาดรวม 2025:** Omdia 13.3k shipments (87% ผลิตในจีน) · Counterpoint ~16k installations · IDC ~18k · Interact >20k production · MIIT: China production ~20k [ESTIMATE ทั้งหมด; ต่างกันเพราะนิยาม]
**2026:** MIIT — production H1 >40k, ทั้งปีคาด >100k [P-2026-0019/0020, ยืนยันจาก 2 official statements] vs research-firm H1 shipments 19–25k → **production ≈ 2× shipments** (definitional gap หรือ inventory build — ต้องตรวจ)

## 3. Unitree — Tier 1 facts (prospectus + Q3 2026 report)

| Metric | 2023 | 2024 | 2025 | 9M 2026 |
|---|---|---|---|---|
| Humanoid units sold | 5 | 412 | 5,215 | n/a |
| Humanoid ASP (CNY) | 593,400 | 260,400 | **166,400** (−36%) | n/a |
| Humanoid gross margin | 87.7% | 69.3% | **63.2%** | n/a |
| Company gross margin | 44.2% | 56.7% | 60.1% (main business) | **54.0%** (vs 59.7% 9M25) |
| Revenue (CNY m) | 159 | — | 1,699 | 1,817 (+56%) |
| Recurring net profit (CNY m) | −18 | — | 591 | 349 (**−19% YoY**) |

- Prospectus ระบุเองว่า Q1 2026 recurring profit **−52.6% YoY** และ "行业热度逐步缓和" (ความร้อนแรงของอุตสาหกรรมเริ่มลดลง) และเตือนว่าการลดลงของ rental demand อาจทำให้เกิด price competition [C-2026-0009]
- Overseas revenue 43.7% · distributors 38.2% · top-5 customers แค่ 12.1% (ลูกค้ากระจายตัว เป็น research/education/developer เป็นหลัก) [C-2026-0007, 0008]
- Implied humanoid unit cost ≈ CNY 61k (derived) — **ราคาลดเร็วกว่าต้นทุน** → H4 pressure กำลังมา [C-2026-0006]
- ตัวเลข end-use split 73.6/17.4/9.0 ที่สื่ออ้าง **ไม่พบใน final prospectus** — ลด confidence เป็น low [C-2026-0010]

## 4. Prices & components (Tier 2–3, snippet)

- Entry price erosion: Unitree R1 CNY 39.9k → 29.9k (มิ.ย. 2026); Noetix Bumi CNY 9,998; G1 99k → ~85k [C-2026-0204/0205, 0203]
- Industrial/Western ยังแพงกว่ามาก: UBTech implied ~CNY 761k/full-size unit (รวม solutions); Agility Digit RaaS; 1X NEO USD 20k [C-2026-0200–0236]
- Rental: G1 CNY 15–30k/วัน (ต้น 2025) → ~CNY 2k (ต.ค. 2026) → demand ด้าน exhibition อิ่มตัว [C-2026-0237/0238]
- BOM: Goldman USD 30–150k (2024); BofA USD 35k (China-built, 2025) → <17k by 2030; MS: Optimus Gen2 USD 46k (China supply chain) vs 131k (ไม่ใช้จีน) [ESTIMATE]
- Components: dexterous hands CNY 50k → <10k; 6-axis F/T sensor domestic CNY 3–10k vs ATI 30–105k; harmonic reducer (Leaderdrive) ASP 1.9k → 1.1k (2017→2024); **planetary roller screws localisation <20–30%** → ผู้สมัคร structural bottleneck ที่ชัดที่สุดตอนนี้ (H5) [C-2026-0243–0258]

## 5. China policy — capital transmission chain (S1→S8)

| Stage | สถานะหลักฐาน | สรุป |
|---|---|---|
| S1–S2 | **แข็งแรง** (Tier 1) | MIIT Guiding Opinions 2023; 具身智能 ใน GWR 2025/2026 และ 15th FYP; standards committee (ธ.ค. 2025) + 5 standards แรก (พ.ย. 2026); MIIT–SASAC real-scene training action (มิ.ย. 2026) |
| S3 | **แข็งแรง** | National VC Guidance Fund (เป้าดึงทุน ~CNY 1tn; 3 regional funds >50bn), National AI Fund 60bn, local funds ประกาศรวม >CNY 70bn |
| S4 | **บาง** | ไม่มี fund ใดเปิดเผยเงินที่ลงทุนจริง; เห็นแค่ deal รายตัว (Galbot, Noetix, Booster ฯลฯ); Beijing innovation center ระดมได้ >CNY 700m |
| S5 | **มีจริง แต่ policy-induced** | 11 awards ~CNY 1.2bn; 69% เป็น UBTech data-collection centres ที่ local SOE/รัฐซื้อ; schools ~68% ของโครงการ, private firms ~7% ของมูลค่า; **ไม่มี production-line purchase** |
| S6 | production เท่านั้น | MIIT production >40k (H1 2026) — ไม่ใช่ productive deployment |
| S7–S8 | **ไม่พบหลักฐาน** | — |

ข้อสังเกตเชิงโครงสร้าง: data-collection/training grounds (70+ แห่งภายใน มิ.ย. 2026) ซื้อหุ่นเพื่อผลิต data ที่ OEM อาจซื้อกลับ → **demand บางส่วนเป็นวงจรที่รัฐสร้างขึ้น (circular)** — ไม่ได้แปลว่าไร้ค่า (data มีมูลค่าจริงต่อ H1b) แต่ไม่ใช่ S7

## 6. Interpretation & investment judgment (preliminary — ไม่ใช่ recommendation)

- **FACT:** จีนผลิตและส่งมอบมากที่สุด; ราคากำลังลดเร็ว; ผู้นำมี margin สูงแต่เริ่มลด; demand เป็น research/education/government เป็นหลัก
- **INTERPRETATION:** อุตสาหกรรมอยู่ในช่วง "supply-push + policy-pull" ก่อน productive demand จะพิสูจน์ตัว — นี่คือ setup คลาสสิกของ overcapacity → price war (ตรงกับ CP1/CP3 ใน China Policy Master Thesis)
- **SPECULATION:** ถ้า Gate A ยังไม่ผ่านภายใน 2027–28 จะมี consolidation รุนแรงในกลุ่ม OEM จีน 150+ ราย; ผู้รอดคือผู้มี central backing หรือลูกค้าจริง
- **INVESTMENT JUDGMENT (เบื้องต้น):** สำหรับ Chinese humanoid OEMs ที่ราคาปัจจุบัน หลักฐานเอียงไปทาง **ไม่น่าสนใจ** (ราคาสะท้อน national-success narrative ขณะที่ S7 ยังไม่มี และ margin เริ่มลด) — variant perception ที่เป็นไปได้คือ **"ตลาดกำลัง price ผิด layer"**: ควรมองหา (ก) ชิ้นส่วนที่เป็น structural bottleneck (roller screws, precision grinding equipment, high-end sensors) (ข) ผู้ได้ประโยชน์จากราคาฮาร์ดแวร์ที่ลดลง — ยังต้องพิสูจน์ใน Phase 2–4
- **Cash** ยังเป็น default position

## 7. Phase 1 acceptance status

| Criterion | Status |
|---|---|
| ≥100 claims | ✅ 199 |
| ≥60% Tier 1–2 | ❌ 23% (46/199) — subagents อ่านเว็บไม่ได้; ตอนนี้ปลดล็อก cninfo/SSE/HKEX/gov.cn แล้ว |
| Truth table ≥8 OEMs ครบ 7 levels | 🟡 8 OEMs มีตัวเลข แต่ levels ไม่ครบ (ขาด paid deployment/utilization เกือบทั้งหมด) |
| S1–S3 national + 9 cities จากต้นฉบับภาษาจีน | 🟡 ครอบคลุมครบ แต่ส่วนใหญ่เป็น snippet |
| Transcript claims ทุกข้อมีสถานะ | ❌ ยังไม่ได้รับ transcript — ตรวจ "ประเภท claim" แทน (ดู §8) |

## 8. Transcript claim categories — สถานะ

| Claim category | Status |
|---|---|
| China share of 2025 shipments | **Supported with caveats** — 80–90% ตาม production location (ESTIMATE, Omdia/Counterpoint/Interact); ไม่ใช่ share ของ productive deployment |
| 2026 production capacity | **Partly supported** — MIIT คาด production >100k (official); company capacity plans (Unitree, UBTech, Tesla) เกิน demand จริงมาก |
| Robot prices | **Supported** — entry models CNY 10–30k; full-size industrial ยังหลักแสน–หลายแสน CNY |
| Government funding figures | **Misleading if quoted as deployed** — ตัวเลขใหญ่ (CNY 1tn, 60bn, 70bn+) เป็น S3 announced/target; S4 ที่ยืนยันได้น้อยมาก |
| Beijing innovation center / open-source data | **Supported** — ก่อตั้ง 2023, national-local center 2024, Tiangong, RoboMIND (50M downloads = claim) |

## 9. Next steps (Phase 1 batch 2)

1. **Tier-1 upgrade pass** (ตอนนี้ทำได้แล้ว): UBTech 2025 annual + 2026 interim (HKEX); Leju/AgiBot filings; policy originals บน gov.cn/miit.gov.cn; Unitree SSE inquiry responses (end-use split)
2. **Reconcile production vs shipments 2026** (MIIT >40k vs 19–25k)
3. **Supply-chain batch** (roller screws, grinding equipment, F/T sensors, reducers) → H5 candidates + listed suppliers
4. Phase 1.5 **Red-team pre-mortem**
