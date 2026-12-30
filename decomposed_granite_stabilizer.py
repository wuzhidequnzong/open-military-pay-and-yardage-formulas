"""
Decomposed Granite (DG) Volume, Tonnage & Organic Psyllium Stabilizer Calculator
Reference web tools:
  - Decomposed Granite Calculator: https://yardagecalcs.com/decomposed-granite-calculator
  - Mulch Calculator (1,200 sq ft & bag break-even): https://yardagecalcs.com/mulch-calculator
  - Paver Base Calculator: https://yardagecalcs.com/paver-base-calculator

Constants follow NIST unit conversions (1 yd^3 = 27 ft^3, 1 US short ton = 2,000 lb)
and Stabilizer Solutions / NSSGA landscape aggregate guidance.
"""

import math
from dataclasses import dataclass

DENSITY_LB_PER_FT3 = {
    "loose_natural": 100.0,   # 1.35 US tons/yd^3
    "stabilized": 110.0,      # 1.485 US tons/yd^3
    "compacted": 115.0,       # 1.5525 US tons/yd^3
}


@dataclass
class DGEstimate:
    area_sq_ft: float
    compacted_yd3: float
    loose_order_yd3: float
    us_short_tons: float
    metric_tons: float
    bags_50lb: int
    stabilizer_lb: float
    stabilizer_50lb_bags: int


def calculate_decomposed_granite(
    length_ft: float,
    width_ft: float,
    compacted_depth_in: float = 3.0,
    dg_type: str = "stabilized",
    compaction_allowance: float = 0.20,
    stabilizer_lb_per_ton: float = 14.0,
) -> DGEstimate:
    """Calculate DG cubic yards, US/metric tons, 50-lb bags, and organic psyllium stabilizer."""
    density = DENSITY_LB_PER_FT3[dg_type]
    area = length_ft * width_ft
    compacted_ft3 = area * (compacted_depth_in / 12.0)
    loose_ft3 = compacted_ft3 * (1.0 + compaction_allowance)
    compacted_yd3 = compacted_ft3 / 27.0
    loose_yd3 = loose_ft3 / 27.0
    total_lb = loose_ft3 * density
    us_tons = total_lb / 2000.0
    metric_tons = total_lb / 2204.6226
    bags_50lb = math.ceil(total_lb / 50.0)
    stabilizer_lb = us_tons * stabilizer_lb_per_ton
    stabilizer_bags = math.ceil(stabilizer_lb / 50.0)
    return DGEstimate(
        area_sq_ft=round(area, 2),
        compacted_yd3=round(compacted_yd3, 2),
        loose_order_yd3=round(loose_yd3, 2),
        us_short_tons=round(us_tons, 2),
        metric_tons=round(metric_tons, 2),
        bags_50lb=bags_50lb,
        stabilizer_lb=round(stabilizer_lb, 1),
        stabilizer_50lb_bags=stabilizer_bags,
    )


if __name__ == "__main__":
    # Worked Benchmark: 20 x 15 ft patio @ 3" compacted depth, stabilized DG (110 lb/ft^3), +20% compaction, 14 lb/ton binder
    patio = calculate_decomposed_granite(20, 15, 3.0, "stabilized", 0.20, 14.0)
    print("20x15 ft Patio @ 3 in Compacted Stabilized DG:", patio)
