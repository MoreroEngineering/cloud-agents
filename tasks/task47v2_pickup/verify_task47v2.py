"""Reproduce the stepped-collimator rate and the main wrong apertures."""

import math
from decimal import Decimal, ROUND_HALF_UP

A = 1.60000e9  # Bq


def round6(x):
    d = Decimal(repr(float(x)))
    if d == 0:
        return Decimal("0")
    quant = Decimal(10) ** (d.adjusted() - 5)
    return float(d.quantize(quant, rounding=ROUND_HALF_UP))


def cone_fraction(radius_m, length_m):
    ratio = radius_m / length_m
    alpha = math.atan(ratio)
    return math.sin(alpha / 2.0) ** 2, alpha


def three_sig(x):
    return float(f"{x:.3g}")


def golden_chain():
    radius = round6(0.00800000)
    length = round6(0.400000)
    ratio = round6(radius / length)
    alpha = round6(math.atan(ratio))
    half = round6(alpha / 2.0)
    sine = round6(math.sin(half))
    frac = round6(sine * sine)
    rate = round6(A * frac)
    return {
        "radius": radius,
        "length": length,
        "ratio": ratio,
        "alpha": alpha,
        "half": half,
        "sine": sine,
        "frac": frac,
        "rate": rate,
    }


def main():
    frac, alpha = cone_fraction(0.008, 0.400)
    rate = A * frac
    # The outer rim clears the step: offset at 250 mm is 5 mm, and the narrow radius is 8 mm.
    offset_at_step_mm = 8.0 * 250.0 / 400.0
    chain = golden_chain()

    print(f"alpha = {alpha:.6f} rad")
    print(f"cone fraction = {frac:.6e}")
    print(f"rate = {rate:.6e} s^-1")
    print(f"offset at step = {offset_at_step_mm:.6f} mm")
    print("golden chain", chain)
    print(f"answer in 1e5 units = {rate / 1e5:.6f} -> {three_sig(rate / 1e5)}")

    traps = {
        "step plane": A * cone_fraction(0.008, 0.250)[0],
        "wide bore": A * cone_fraction(0.020, 0.400)[0],
        "diameter as radius": A * cone_fraction(0.016, 0.400)[0],
        "no half": A * 2.0 * cone_fraction(0.008, 0.400)[0],
        "half wide": A * cone_fraction(0.020, 0.400)[0] / 2.0,
    }
    for name, value in traps.items():
        print(f"{name}: {value / 1e5:.6f} -> {three_sig(value / 1e5)}")

    assert offset_at_step_mm < 8.0
    assert three_sig(rate / 1e5) == 1.60
    assert three_sig(chain["rate"] / 1e5) == 1.60
    assert three_sig(traps["wide bore"] / 1e5) == 9.98
    assert three_sig(traps["step plane"] / 1e5) == 4.09
    print("ok")


if __name__ == "__main__":
    main()
