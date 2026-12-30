"""
2026 U.S. Military Separation Pay Calculator (Full ISP, Half ISP & Disability Severance Pay)
With 22% IRS Supplemental Tax Withholding & 38 CFR § 3.700 VA Recoupment Reference.

Interactive web calculator (all 27 ranks x 22 YOS brackets):
  - Military Separation Pay Calculator: https://milpayrates.com/military-separation-pay-calculator
  - Military Retirement Pay Calculator: https://milpayrates.com/military-retirement-pay-calculator
  - 2026/2027 Active Duty Basic Pay: https://milpayrates.com/

Statutory Authorities:
  - 10 U.S.C. § 1174 (Involuntary Separation Pay - Full & Half ISP)
  - 10 U.S.C. § 1212 (Disability Severance Pay - DSP)
  - 26 U.S.C. § 104(a)(4) (Combat-zone / combat-related DSP federal tax exemption)
  - 38 CFR § 3.700 (VA Disability Compensation recoupment of after-tax separation pay)
  - Executive Order 14368 (Official 2026 DFAS Active Duty Basic Pay Table)
"""

from dataclasses import dataclass

# Sample 2026 DFAS Monthly Basic Pay Benchmarks (EO 14368)
DFAS_2026_BENCHMARKS = {
    ("E-5", 8): 4299.90,
    ("E-6", 10): 4759.50,
    ("E-7", 12): 5591.70,
    ("O-3", 6): 7737.00,
    ("O-4", 12): 9888.30,
}


@dataclass
class SeparationPayBreakdown:
    pay_type: str
    gross_lump_sum: float
    federal_tax_withheld: float
    net_after_tax: float
    va_recoupment_amount: float


def calculate_isp(
    monthly_basic_pay: float,
    years: int,
    extra_months: int = 0,
    half_isp: bool = False,
    withholding_rate: float = 0.22,
) -> SeparationPayBreakdown:
    """10 U.S.C. § 1174: Full ISP = 10% * 12 * base * YOS; Half ISP = 5% * 12 * base * YOS."""
    yos = years + (extra_months / 12.0)
    rate = 0.05 if half_isp else 0.10
    gross = round(rate * 12.0 * monthly_basic_pay * yos, 2)
    tax = round(gross * withholding_rate, 2)
    net = round(gross - tax, 2)
    return SeparationPayBreakdown(
        pay_type="Half ISP" if half_isp else "Full ISP",
        gross_lump_sum=gross,
        federal_tax_withheld=tax,
        net_after_tax=net,
        va_recoupment_amount=net,  # 38 CFR § 3.700 recoups after-tax net amount
    )


def calculate_dsp(
    monthly_basic_pay: float,
    years: int,
    extra_months: int = 0,
    combat_zone: bool = False,
    withholding_rate: float = 0.22,
) -> SeparationPayBreakdown:
    """10 U.S.C. § 1212: DSP = 2 * base * credited_yos (6+ mos round up; 3/6 yr floor, 19 yr cap)."""
    credited = years + (1 if extra_months >= 6 else 0)
    floor_yrs = 6 if combat_zone else 3
    credited = max(floor_yrs, min(19, credited))
    gross = round(2.0 * monthly_basic_pay * credited, 2)
    if combat_zone:
        # Exempt from federal income tax (26 U.S.C. § 104(a)(4)) and VA recoupment
        return SeparationPayBreakdown("Combat-Zone DSP", gross, 0.0, gross, 0.0)
    tax = round(gross * withholding_rate, 2)
    net = round(gross - tax, 2)
    return SeparationPayBreakdown("Non-Combat DSP", gross, tax, net, net)


if __name__ == "__main__":
    e6_10_base = DFAS_2026_BENCHMARKS[("E-6", 10)]
    print("E-6 (10 YOS, $4,759.50/mo) Full ISP:", calculate_isp(e6_10_base, 10, half_isp=False))
    print("E-6 (10 YOS, $4,759.50/mo) Half ISP:", calculate_isp(e6_10_base, 10, half_isp=True))
    print("E-6 (10 YOS, $4,759.50/mo) Non-Combat DSP:", calculate_dsp(e6_10_base, 10, combat_zone=False))
    print("E-6 (10 YOS, $4,759.50/mo) Combat-Zone DSP:", calculate_dsp(e6_10_base, 10, combat_zone=True))
