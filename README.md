# Open U.S. Military Pay (2026–2027) & Construction Yardage Reference Formulas

A clean, verified, zero-dependency reference repository of public-domain formulas, statutory tables, and Python utilities for:

1. **U.S. Military Pay & National Guard Drill Calculations (2026 EO 14368 / 2027 Proposals)**
   - Interactive web calculators: [MilPayRates.com](https://milpayrates.com/) · [2027 Pay Raise Scenarios](https://milpayrates.com/2027) · [National Guard MUTA Calculator](https://milpayrates.com/national-guard-pay-calculator) · [2027 Pay Dates](https://milpayrates.com/2027-military-pay-dates)
2. **Construction & Landscaping Volume, Bag Counts & Dump Truck Payload**
   - Interactive web calculators: [YardageCalcs.com](https://yardagecalcs.com/) · [Concrete Calculator](https://yardagecalcs.com/concrete-calculator) · [Mulch Calculator](https://yardagecalcs.com/mulch-calculator) · [Fill Dirt Calculator](https://yardagecalcs.com/fill-dirt-calculator) · [Gravel Calculator](https://yardagecalcs.com/gravel-calculator)
3. **Real Estate Virtual Staging California AB 723 Compliance Notes**
   - Reference tool: [RealtorStagingAI.com](https://realtorstagingai.com/) (Pay-per-image, Architectural Preservation Lock, Cal. Bus. & Prof. Code § 10140.8 disclosure support)

---

## 1. 2026 Official DFAS Baseline & 2027 Three-Scenario Matrix (Updated Dec 28, 2026)

*Sources: DFAS 2026 Pay Table (Executive Order 14368), 37 U.S.C. § 206, 32 U.S.C. § 502. 2027 proposals remain unenacted as of Dec 28, 2026.*

| Pay Grade / YOS | 2026 Basic Pay | 2026 Standard BAS | 2027 (3.6% ECI) | 2027 (H.R. 11244 6%/5%) | 2027 (President 7%/6%/5%) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| E-4 (Over 4) | $3,294.30 | $476.95 | $3,412.90 | $3,492.00 | $3,524.90 |
| E-5 (Over 6) | $4,110.00 | $476.95 | $4,258.00 | $4,356.60 | $4,397.70 |
| E-6 (Over 6) | $4,235.70 | $476.95 | $4,388.20 | $4,489.80 | $4,489.80 |
| E-6 (Over 8) | $4,612.80 | $476.95 | $4,778.90 | $4,889.60 | $4,889.60 |
| O-3 (Over 6) | $7,585.80 | $328.48 | $7,858.90 | $7,965.10 | $7,965.10 |

- **National Guard Drill Formula**: `1 UTA = Monthly Basic Pay / 30` · `MUTA-4 Weekend = 4 UTAs` · `Standard NG Year = 48 UTAs + 15-day AT (63 days)` · `Good Year Retirement = 50 points (15 membership + drill/AT points)`.

---

## 2. Construction Material Density, Bag Yield & Dump Truck Payload Reference

| Material | Density (lb/ft³) | US Short Tons / yd³ | Common Bag / Order Unit |
| :--- | ---: | ---: | :--- |
| Concrete (Wet/Cured) | 145–150 | 1.96–2.03 | 80-lb bag = 0.60 ft³ (QUIKRETE); Ready-mix in 0.5 yd³ increments |
| Pea Gravel / #57 Stone | 100–105 | 1.35–1.42 | 0.5 cu ft bag or bulk ton/yd³ |
| Dry Sand | 95 | 1.28 | 50-lb bag ≈ 0.50 ft³ |
| Standard Loose Fill Dirt | 96 | 1.30 | 75 lb/ft³ dry screened · 104 lb/ft³ excavated subsoil · 115 lb/ft³ wet clay |
| Topsoil / Mulch | 85 / 20–30 | 1.15 / 0.30–0.40 | 2 cu ft bag (13.5 bags = 1 yd³) · 3 cu ft bag (9 bags = 1 yd³) |

### Worked Benchmark Examples
- **20×20 ft Concrete Patio @ 4" Thick**: `4.94 yd³` base → `5.43 yd³` (+10% waste) → **245 × 80-lb bags** (19,600 lb) or **5.5 yd³ ready-mix truck** (typical savings ~$585 vs bags).
- **1,000 sq ft Mulch Bed @ 3" Deep**: `9.26 yd³` base → `10.19 yd³` (+10% waste) → **125–138 × 2 cu ft bags** or **9.5–10.0 yd³ bulk** (saves ~$92.50 at $4/bag vs $35/yd³ + $75 delivery).

---

## 3. Related Public Gists
- [2027 Military Pay Raise 3-Scenario & MUTA Python Calculator](https://gist.github.com/wuzhidequnzong/8fa4f48153a18cb3d6cd2576622a981c)
- [Construction Yardage, 80-lb Bag Count & Dump Truck Payload Reference](https://gist.github.com/wuzhidequnzong/6ef7836c7a3f8b66dc58c4caaefd533e)
