# Phase 1 Report — Fact Base v0.2 (2026-12-06)

Supersedes v0.1 (kept unchanged). Registers: 231 C-claims + 118 P-claims = **349** · Tier 1–2 = **45%** · high-confidence = 120.
Batch summaries: `01_sources/staging/batch_[A–F]_summary.md` · Components: `05_supply_chain/` · Valuation: `07_valuation/reverse_dcf/`

---

## 1. Bottom line (Thai)

1. **อุตสาหกรรมอยู่ในช่วง "supply-push + policy-pull" — ยังไม่ใช่ demand-pull** ตลาดหลักในปัจจุบันคือการวิจัย การศึกษา งานแสดง และ training/data centres ที่รัฐสร้าง นโยบาย 256号 ถึงขั้นกำหนด quota ของ scenario (≥20 ต่อมณฑล, ≥10 ต่อ central SOE) → demand S5 ถูก "ผลิต" โดยนโยบาย ยังไม่พบ S7 [P-2026-0100+, H12 = 90%]
2. **Commoditization เกิดเร็วทั้ง OEM และชิ้นส่วน** — ไม่ได้เกิดแค่ที่ OEM อย่างที่คาด
   - Harmonic reducer: Leaderdrive gross margin 41.1% → ~32.7% และ utilisation แค่ 43–68% ขณะที่ Laifual ขายราคาครึ่งหนึ่ง [C-2026-0400–0412]
   - Roller screw: capacity ที่ประกาศ ~1.8M sets/ปี พอสำหรับหุ่น ~125k ตัว และผู้ผลิตยังมี gross margin ติดลบ [C-2026-0413–0415]
   - F/T sensor: ผู้ผลิตจีนครองเกิน 80% แล้ว [C-2026-0433]
3. **OEMs จาก filings (Tier 1)**
   - **Unitree:** มีกำไร แต่ margin กำลังลด และ inventory +177% เทียบกับ revenue +56% ราคาหุ้นสะท้อนผลลัพธ์ระดับเกือบผูกขาด (ดู §4)
   - **UBTech:** ขาดทุน −RMB 790m (2025), operating cash flow −RMB 750m ในครึ่งปีแรก 2026, บริษัทระบุเองว่าลูกค้าที่เกี่ยวข้องกับรัฐ **จ่ายเงินล่าช้า** และ receivables ≈ 238 วันของ revenue [batch D]
   - **AgiBot:** บริษัทจดทะเบียนที่ควบคุม (Swancor 688585) **ยังไม่มีรายได้จากหุ่นยนต์** แต่ P/E 1,767x [batch D]
4. **"Concept stocks" ฝั่ง supplier มี humanoid revenue แค่ 0.05–0.8%** (Tuopu, Leili, Wuzhou, Fulai, Inovance) → ถ้าราคาหุ้นสะท้อน narrative humanoid ก็เป็นการ price option มากกว่า cash flow [C-2026-0413, 0438, 0441, 0442, 0447]
5. **ข้อสรุปเชิงลงทุน (เบื้องต้น):** ยังไม่มีจุดที่ "ธุรกิจดี + มี moat + ราคาไม่แพง" มาเจอกัน → **ถือเงินสด** กรอบที่น่าสนใจกว่าคือ **timing**: เตรียมพร้อมสำหรับช่วงหลัง capital-cycle shake-out โดยมีเงื่อนไขว่า Gate A ต้องเริ่มผ่าน

## 2. What changed vs v0.1

| Topic | v0.1 | v0.2 | Why |
|---|---|---|---|
| Component bottlenecks (H5) | Roller screws = ผู้สมัคร structural ที่ชัดที่สุด | **Temporary** — capacity เกินแล้ว; มีแค่ edge compute ที่ structural (แต่ TAM เล็กมาก) และ thread grinders (เปราะบาง) | Filings: C-2026-0402, 0411–0415, 0420, 0449 |
| Variant view | "ตลาด price ผิด layer → components" | ขาด้าน components **อ่อนลง** | ดู Hypothesis Register update #2 |
| Production vs shipments gap | 40k vs 19–25k ยังอธิบายไม่ได้ | ส่วนใหญ่ต่างกันที่ **นิยาม** (รวมรุ่นเล็ก/การศึกษา/wheeled); ส่วนน้อยเป็น inventory build (Unitree, UBTech) | batch F (medium confidence) |
| UBTech 16,123 units | อ้างใน v0.1 | **ไม่พบใน filings** → low confidence; full-size = 921 | C-2026-0133 vs C-2026-0321 |
| China policy chain | S1–S3 จาก snippets | S1–S3 **ยืนยันจากต้นฉบับ** (MIIT, gov.cn, NDRC); entry/exit rules ยังไม่มีผลบังคับ | batch F |

## 3. Policy transmission chain — updated

| Stage | Status | Key evidence |
|---|---|---|
| S1–S2 | ✅ ยืนยันจากต้นฉบับ (Tier 1) | MIIT 2023 guidance; GWR 2025/26; 15th FYP Outline (final, 2026-03-13); 256号 training action; 5 industry standards SJ/T 12353–12357 |
| S3 | ✅ | National VC Guidance Fund: central money CNY 100bn, cap ต่อ deal CNY 50m |
| S4 | 🟡 บาง | ไม่มีกองทุนไหนเปิดเผยยอดที่ลงทุนแล้ว; financing รวมช่วง H1 2026 ~CNY 46–104bn ขึ้นกับแหล่ง (ใช้เป็น range เท่านั้น) |
| S5 | ✅ **policy-manufactured** | scenario quotas, training grounds 70+ แห่ง, procurement ส่วนใหญ่เป็น schools/SOE/data centres |
| S6 | 🟡 production เท่านั้น | MIIT production >40k (H1 2026), ยืนยันจาก transcript ต้นฉบับ |
| S7–S8 | ❌ ไม่พบ | ลูกค้ารัฐของ UBTech จ่ายเงินช้า (เป็นสัญญาณตรงข้าม) |

## 4. Gate C — Unitree reverse DCF (preliminary)
ที่ market cap ~CNY 200bn และ cost of equity 12% ปี 2035 ต้องมี net income ~CNY 30bn, revenue ~CNY 200bn และขาย humanoid ~2.3M ตัว/ปี ที่ ASP CNY 60k ≈ **89% ของ shipment ทั้งโลกที่ Omdia คาดไว้** — ราคานี้สะท้อนผลลัพธ์ระดับเกือบผูกขาดในอุตสาหกรรมที่มีคู่แข่ง 150+ ราย [07_valuation/reverse_dcf/Unitree_Reverse_DCF_v0.1.md; C-2026-0002, 0014, 0015, 0016]

## 5. Phase 1 acceptance status

| Criterion | Status |
|---|---|
| ≥100 claims | ✅ 349 |
| ≥60% Tier 1–2 | ❌ 45% — **เสนอปรับเกณฑ์** (ดูด้านล่าง) |
| Truth table ≥8 OEMs | 🟡 8 OEMs; ระดับ paid deployment/utilization ยังแทบไม่มีข้อมูล (ซึ่งตัวมันเองคือ finding) |
| S1–S3 national + 9 cities | ✅ national (Tier 1) · 🟡 cities (ส่วนใหญ่ snippet; เว็บรัฐบาลท้องถิ่นยังเข้าไม่ได้) |
| Transcript claims | ❌ ยังไม่ได้รับ transcript (ตรวจตามประเภท claim แล้ว) |

**ข้อเสนอปรับเกณฑ์ (รอท่านอนุมัติ):** ข้อมูล market size และ shipments เป็น Tier 3 โดยธรรมชาติ เพราะมาจาก research firms เกณฑ์ "60% ของ claims ทั้งหมด" จึงวัดผิดเป้า เสนอให้ใช้เกณฑ์ใหม่แทน: "**material financial fact ทุกข้อที่ใช้ในข้อสรุปต้องเป็น Tier 1–2 หรือติด label ESTIMATE ชัดเจน**" — ข้อสรุปใน v0.2 นี้ผ่านเกณฑ์ใหม่แล้ว

## 6. Known gaps (สำคัญต่อการตัดสินใจ)
1. **ฝั่งตะวันตกยังวิจัยน้อยเกินไป**: Tesla Optimus (narrative ด้าน humanoid ที่ใหญ่ที่สุดในตลาดหุ้น), Figure/BMW, Agility/GXO, NVIDIA robotics, foundation-model labs (H11)
2. **Gate A ยังไม่ได้เริ่ม** (unit economics model) — คำถามที่สำคัญที่สุดของทั้งโครงการ
3. Leju/AgiBot filings ยังเข้าถึงไม่ได้; Japanese/EU supplier filings (HDS, THK, Nabtesco, Schaeffler) ยังไม่ได้อ่าน
4. H14 event study ยังไม่ได้รัน (มี event dates แล้ว)

## 7. Next: Phase 1.5 Red-team pre-mortem → Phase 2 (Gate A unit economics, Western ecosystem, H14 event study, historical backtest)
