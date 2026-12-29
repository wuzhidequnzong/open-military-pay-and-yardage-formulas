"""
2026 U.S. Military Retirement Pay Calculator (BRS 2.0% vs. Legacy High-3 2.5%)
Official Benchmark: 2026 DFAS Pay Tables (Executive Order 14368, effective Jan 1, 2026)
Statutory Authority: 10 U.S.C. § 1409 (Multiplier) & 10 U.S.C. § 1407 (High-36 Base)

2026-12-28 Legislative Update:
On December 28, 2026, legislation was signed ending dollar-for-dollar military retirement pay
offsets for 50,000+ combat-disabled veterans receiving VA disability compensation (ArmyTimes / NavyTimes).

Interactive Online Calculator (Full 27 Pay Grades x 22 YOS Brackets):
https://milpayrates.com/military-retirement-pay-calculator
Active Duty & 2027 Raise Scenarios:
https://milpayrates.com/2027
"""

from dataclasses import dataclass

# Sample 2026 DFAS Monthly Basic Pay Benchmarks (USD)
DFAS_2026_E7 = {
    "over_16": 6000.90,
    "over_18": 6177.30,  # Simplified benchmark for exact 20-year retirement
    "over_20": 6245.70,
}

DFAS_2026_O5 = {
    "over_18": 10681.50,
    "over_20": 10971.90,
}


@dataclass
class RetirementComparison:
    high36_base: float
    years_of_service: float
    brs_monthly: float
    brs_annual: float
    high3_monthly: float
    high3_annual: float
    monthly_diff: float
    annual_diff: float


def calculate_retirement_pay(high36_monthly_base: float, years_of_service: float = 20.0) -> RetirementComparison:
    """Compare BRS (2.0%/yr) vs Legacy High-3 (2.5%/yr) gross monthly & annual pension."""
    brs_pct = 0.02 * years_of_service
    high3_pct = 0.025 * years_of_service

    brs_mo = round(high36_monthly_base * brs_pct, 2)
    high3_mo = round(high36_monthly_base * high3_pct, 2)

    return RetirementComparison(
        high36_base=high36_monthly_base,
        years_of_service=years_of_service,
        brs_monthly=brs_mo,
        brs_annual=round(brs_mo * 12, 2),
        high3_monthly=high3_mo,
        high3_annual=round(high3_mo * 12, 2),
        monthly_diff=round(high3_mo - brs_mo, 2),
        annual_diff=round((high3_mo - brs_mo) * 12, 2),
    )


if __name__ == "__main__":
    # Worked example: E-7 retiring at exactly 20 years (Over-18 benchmark $6,177.30)
    res = calculate_retirement_pay(DFAS_2026_E7["over_18"], years_of_service=20.0)
    print("2026 E-7 (20 YOS) Simplified Benchmark ($6,177.30 High-36 Base):")
    print(f"  BRS (40%):          ${res.brs_monthly:,.2f}/mo  (${res.brs_annual:,.2f}/yr)")
    print(f"  Legacy High-3 (50%):${res.high3_monthly:,.2f}/mo  (${res.high3_annual:,.2f}/yr)")
    print(f"  High-3 Advantage:   +${res.monthly_diff:,.2f}/mo (+${res.annual_diff:,.2f}/yr, +25%)")
    print("\nFull interactive calculator: https://milpayrates.com/military-retirement-pay-calculator")
