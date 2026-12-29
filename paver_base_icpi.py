"""
ICPI Paver Base, Bedding Sand & #57 Crushed Stone Driveway Calculator
Includes:
- 6-inch per-side over-excavation (ICPI standard edge restraint support)
- Total excavation depth = Compacted Base + 1" ASTM C33 Bedding Sand + 60mm (2.375") Paver
- 15%–25% loose-to-compacted gravel multiplier (1.15x–1.25x)
- #57 Crushed Stone (1.35 US short tons/yd^3) 6-tier dump truck payload table

Interactive Online Calculators:
- Paver Base Calculator: https://yardagecalcs.com/paver-base-calculator
- Gravel & #57 Stone Calculator: https://yardagecalcs.com/gravel-calculator
- Concrete & 80-lb Bag Calculator: https://yardagecalcs.com/concrete-calculator
"""

import math

GRAVEL_BASE_TONS_PER_YD3 = 1.40      # Crushed limestone / road base (loose)
BEDDING_SAND_TONS_PER_YD3 = 1.45     # ASTM C33 washed concrete sand
STONE_57_TONS_PER_YD3 = 1.35         # #57 angular crushed stone


def paver_base_estimate(
    length_ft: float,
    width_ft: float,
    compacted_base_in: float = 6.0,
    over_excavation_in: float = 6.0,
    compaction_allowance: float = 0.25,
    bedding_sand_in: float = 1.0,
    paver_thickness_in: float = 2.375,  # Standard 60 mm paver
) -> dict:
    exc_length = length_ft + (2 * over_excavation_in / 12.0)
    exc_width = width_ft + (2 * over_excavation_in / 12.0)
    exc_area = exc_length * exc_width

    compacted_yd3 = (exc_area * (compacted_base_in / 12.0)) / 27.0
    loose_base_yd3 = compacted_yd3 * (1.0 + compaction_allowance)
    sand_yd3 = (exc_area * (bedding_sand_in / 12.0)) / 27.0

    return {
        "finished_area_sqft": round(length_ft * width_ft, 2),
        "excavated_dims_ft": f"{exc_length:.1f} x {exc_width:.1f}",
        "excavated_area_sqft": round(exc_area, 2),
        "total_excavation_depth_in": round(compacted_base_in + bedding_sand_in + paver_thickness_in, 3),
        "compacted_base_yd3": round(compacted_yd3, 2),
        "loose_base_yd3": round(loose_base_yd3, 2),
        "loose_base_tons": round(loose_base_yd3 * GRAVEL_BASE_TONS_PER_YD3, 2),
        "bedding_sand_yd3": round(sand_yd3, 2),
        "bedding_sand_tons": round(sand_yd3 * BEDDING_SAND_TONS_PER_YD3, 2),
    }


def driveway_57_stone_loads(length_ft: float, width_ft: float, depth_in: float = 4.0, waste: float = 0.10) -> dict:
    raw_yd3 = (length_ft * width_ft * (depth_in / 12.0)) / 27.0
    order_yd3 = raw_yd3 * (1.0 + waste)
    order_tons = order_yd3 * STONE_57_TONS_PER_YD3
    truck_tiers = [5, 10, 12, 15, 20, 22]
    return {
        "area_sqft": length_ft * width_ft,
        "raw_yd3": round(raw_yd3, 2),
        "order_yd3_with_waste": round(order_yd3, 2),
        "order_tons_with_waste": round(order_tons, 2),
        "truckloads_by_payload_tons": {f"{t}t": math.ceil(order_tons / t) for t in truck_tiers},
    }


if __name__ == "__main__":
    print("20x15 ft Patio @ 6\" Compacted Base (25% compaction allowance):")
    print(paver_base_estimate(20, 15, 6.0, 6.0, 0.25))
    print("\n100x12 ft #57 Crushed Stone Driveway @ 4\" Deep (+10% waste):")
    print(driveway_57_stone_loads(100, 12, 4.0, 0.10))
    print("\nInteractive tools: https://yardagecalcs.com/paver-base-calculator | https://yardagecalcs.com/gravel-calculator")
