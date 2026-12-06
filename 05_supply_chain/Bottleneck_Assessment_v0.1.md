# H5 Bottleneck Assessment v0.1 (2026-12-06)

Serves decision 2. Evidence: staging `batch_E_components.csv` (C-2026-0400–0453) + C-2026-0243–0258; map `component_map.csv`. IDs below drop the `C-2026-` prefix. H5 test: leader GM >40%, price decline <5%/yr, ≥5 years.

## 1. Ranking by durability of pricing power (most → least)

| # | Component | Type | Core reason |
|---|---|---|---|
| 1 | Edge AI compute | structural | No domestic "brain" SoC at parity; only input with rising prices (C-0446, C-0450). Tiny TAM (C-0449) |
| 2 | PRS-grade thread grinders | structural (fragile) | Few qualified makers, 12–24-month import lead times (C-0406); being localised fast (C-0407, C-0418–0421) |
| 3 | High-end bearings / encoders | unknown | Import-dependent at top grades (C-0452) but almost no data (C-0453) |
| 4 | Planetary roller screws | temporary | Low localisation today (C-0257); capacity overshoot announced (C-0414/0415) |
| 5 | Coreless motors | temporary | Domestic suppliers scaling (C-0438/0439) |
| 6 | Six-axis F/T sensors | temporary → resolved | Domestic vendors now dominate China robot segment (C-0433) |
| 7 | Tactile sensors | unknown | Price collapse (C-0255); technology not settled |
| 8 | Harmonic reducers | none | Under-used capacity, ~2x price gap, falling margins |
| 9 | Planetary/RV reducers, frameless motors, dexterous hands, batteries | none | Commoditised or made in-house by OEMs |

## 2. Best structural candidates — evidence for and against

**A. Edge AI compute (NVIDIA Jetson Thor class)**
- For: Thor module ~USD 3,000, roughly 10% of a USD 30k BOM (C-0258). Chinese robots still use NVIDIA for the "brain"; RK3588 is only 6 TOPS (C-0450). Unitree reports memory and chip prices rising while other inputs are flat (C-0446).
- Against: humanoid chip TAM only ~USD 48m by 2028 (C-0449), immaterial to NVIDIA; Horizon/Iluvatar alternatives (vendor claims); export controls may force a Chinese fork.
- Invalidation: a domestic SoC in volume at a top-5 Chinese OEM's main controller, or Thor-class pricing falling >20%/yr.

**B. Precision internal-thread grinding machines**
- For: Leaderdrive says only a few German/Japanese brands can grind PRS threads at micron level, with 12–24-month lead times (C-0406). Qinchuan says turning and whirl milling cannot reach C1, so there is no process substitute yet (C-0419). Grinder localisation is below 30% (C-0423, broker estimate).
- Against: SMS, a "global leading" thread-grinder maker, sold for only EUR 8.5m and had EUR 5.2m revenue (C-0420). Know-how is moving to China (C-0421). Domestic grinders sell for CNY 1.5–3.2m versus EUR 0.6–1.0m for imports, i.e. about 25–40% of the import price (C-0407). Qinchuan, Huachen and Juanji launched machines in 2025–26 (C-0418, C-0422). The "tens of millions CNY" import price is a self-serving related-party claim and conflicts with the same filing (C-0406).
- Invalidation: a Chinese grinder qualified at G1/C1 with yield ≥80% at two or more volume PRS makers (Leaderdrive already claims this for Juanji). Or OEMs dropping PRS designs.

**C. Planetary roller screws (included because the consensus calls them structural)**
- For: lowest localisation (20–30%, C-0257). Yield and consistency are hard: Wuzhou's 2025 robot parts ran at −9.33% GM (C-0413). Hiwin lead times have stretched to 6 months (C-0429).
- Against: announced Chinese capacity is about 1.8m sets/yr, enough for roughly 125k robots (C-0414/0415, derived). Price anchors are already CNY 400–500 (C-0256). Hiwin says it has no price-increase plans (C-0429). Designs can switch to ball screws or linkages, and Unitree avoids PRS (C-0445). Verdict: temporary — a qualification gate, not pricing power.

**D. High-precision bearings and encoders** stay as candidates only because evidence is missing (C-0452/0453). No score yet.

## 3. Why the "obvious" bottlenecks fail H5
- **Harmonic reducers:** Leaderdrive ran at only 42.7–67.8% utilisation and deferred a CNY 1.4bn project to 2028 (C-0402). Its GM fell from 41.1% to about 32.7% (C-0400, C-0404). Laifual prices at roughly half of Leaderdrive and is at 95% utilisation (C-0410–0412). HDS made near-zero operating profit in FY3/25 (C-0426).
- **F/T sensors:** domestic vendors hold >80% of the China robot segment, and Kunwei capacity (60k→120k) is about 5x 2025 humanoid shipments (C-0433/0434).
- **Vertical integration:** Unitree makes its own motors, reducers and hands and buys mainly machined parts (C-0445). Tuopu, Inovance and Tesla (reported) integrate actuators (C-0441, C-0442, C-0444).

## 4. Listed exposure relative to size (FACT: revenue shares)
Most "humanoid suppliers" show immaterial humanoid revenue: Tuopu 0.05% (C-0442), Leili 0.77% (C-0438), Wuzhou 0.48% at negative GM (C-0413), Fulai 0.18% (C-0447), Inovance "tens of millions" against CNY 45bn (C-0441), HDS humanoid orders about 4% of sales (C-0427).

Largest exposure *relative to size* (INTERPRETATION):
- **Laifual (3952.HK):** pure-play harmonic reducers, mix moving to humanoid-size units (C-0410). But this is a no-moat segment.
- **Leaderdrive (688017.SH, H-share pending):** robot parts are 74% of revenue, but mostly industrial robots (C-0401, C-0408).
- **Hengerda (300946.SZ):** CNY 661m revenue, owns SMS grinders plus its own PRS; the cleanest small-cap link to the grinder candidate (C-0420/0421). Still loss-making at SMS.
- **Huachen (300809.SZ):** CNY 543m revenue; thread grinders are a small part of a roll-grinder business (C-0422).
- **Keli (603662.SH):** robot force sensors are small but scaling, and it invests in tactile startups (C-0435).

No listed company combines a structural candidate, material humanoid revenue and margin evidence.

## 5. Confidence and gaps
- H5 prior 45% → suggested ~35% ↓ (integrator decides). Chinese suppliers Tier-1; Japan/EU/US snippet-only.
- Missing: per-robot reducer/encoder/bearing counts, import PRS prices, Nabtesco/NSK/IKO humanoid data, Optimus in-house scope.
