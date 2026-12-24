#!/usr/bin/env python3
"""Check the Task 56 thick-toroid flux linkage from the displayed golden lines."""

from decimal import Decimal, ROUND_HALF_UP
import math


def r6(x):
    d = x if isinstance(x, Decimal) else Decimal(str(x))
    if d == 0:
        return Decimal(0)
    quant = Decimal(10) ** (d.adjusted() - 5)
    return d.quantize(quant, rounding=ROUND_HALF_UP)


def three_sig(x):
    return float(f"{float(x):.3g}")


def main():
    a = Decimal("0.0120000")
    b = Decimal("0.0840000")
    h = Decimal("0.0180000")
    n = Decimal("250")
    i = Decimal("1.50")
    mu = Decimal("1.25700e-6")

    ratio = r6(b / a)
    assert ratio == Decimal("7.00000")

    ln_ratio = r6(Decimal(str(math.log(float(ratio)))))
    assert ln_ratio == Decimal("1.94591")

    ni = r6(n * i)
    assert ni == Decimal("375.000")

    mu_ni = r6(mu * ni)
    assert mu_ni == Decimal("0.000471375")

    two_pi = r6(Decimal(str(2 * math.pi)))
    assert two_pi == Decimal("6.28319")

    quot = r6(mu_ni / two_pi)
    assert quot == Decimal("0.0000750216")

    height_factor = r6(quot * h)
    assert height_factor == Decimal("0.00000135039")

    flux_one = r6(height_factor * ln_ratio)
    assert flux_one == Decimal("0.00000262774")

    linkage = r6(n * flux_one)
    assert linkage == Decimal("0.000656935")

    linkage_uwb = linkage * Decimal("1e6")
    assert linkage_uwb == Decimal("656.935")
    assert three_sig(linkage_uwb) == 657.0

    # Independent closed form, full pi, same given mu0.
    exact = float(n * mu * n * i * h / Decimal(str(2 * math.pi)) * Decimal(str(math.log(7.0))) * Decimal("1e6"))
    assert abs(exact - 656.9343545514646) < 1e-9
    assert three_sig(exact) == 657.0

    # Mean-radius trap, same displayed rounding.
    radius = r6((a + b) / 2)
    width = r6(b - a)
    b_mean = r6(mu_ni / (two_pi * radius))
    area = r6(h * width)
    trap = r6(n * r6(b_mean * area) * Decimal("1e6"))
    assert b_mean == Decimal("0.00156295")
    assert trap == Decimal("506.395")
    assert three_sig(trap) == 506.0

    distractors = [506.0, 766.0, 591.0, 338.0, 289.0]
    answer = 657.0
    values = [answer] + distractors
    for i, left in enumerate(values):
        for right in values[i + 1 :]:
            assert abs(left - right) / min(left, right) > 0.02

    # Other named mistakes, full pi, land on the published distractors.
    mu_f = 1.257e-6
    r_geo = math.sqrt(0.012 * 0.084)
    b_geo = mu_f * 250 * 1.50 / (2 * math.pi * r_geo)
    assert three_sig(250 * b_geo * 0.018 * 0.072 * 1e6) == 766.0
    b_mean_f = mu_f * 250 * 1.50 / (2 * math.pi * 0.048)
    assert three_sig(250 * b_mean_f * 0.018 * 0.084 * 1e6) == 591.0
    b_width = mu_f * 250 * 1.50 / (2 * math.pi * 0.072)
    assert three_sig(250 * b_width * 0.018 * 0.072 * 1e6) == 338.0
    b_outer = mu_f * 250 * 1.50 / (2 * math.pi * 0.084)
    assert three_sig(250 * b_outer * 0.018 * 0.072 * 1e6) == 289.0

    print("linkage_uWb", linkage_uwb)
    print("answer", 657)
    print("trap", 506)
    print("all checks passed")


if __name__ == "__main__":
    main()
