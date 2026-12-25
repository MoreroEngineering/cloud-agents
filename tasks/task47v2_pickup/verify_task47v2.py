"""Reproduce the detector entry rate and the main wrong readings."""

import math
from decimal import Decimal, ROUND_HALF_UP

A = 2.00000e9  # Bq


def round6(x):
    d = Decimal(repr(float(x)))
    if d == 0:
        return 0.0
    quant = Decimal(10) ** (d.adjusted() - 5)
    return float(d.quantize(quant, rounding=ROUND_HALF_UP))


def three_sig(x):
    return float(f"{x:.3g}")


def rate(distance_m, radius_m, angle_deg, use_cos=True):
    area_factor = radius_m * radius_m
    cosine = math.cos(math.radians(angle_deg)) if use_cos else 1.0
    return A * area_factor * cosine / (4.0 * distance_m * distance_m)


def golden_chain():
    r2 = round6(0.0600000**2 + 0.0800000**2)
    r = round6(math.sqrt(r2))
    a2 = round6(0.00500000**2)
    four_r2 = round6(4.0 * r * r)
    cosine = round6(math.cos(math.radians(35.0)))
    frac = round6((a2 * cosine) / four_r2)
    value = round6(A * frac)
    return {"r2": r2, "r": r, "a2": a2, "four_r2": four_r2, "cosine": cosine, "frac": frac, "rate": value}


def main():
    distance = math.hypot(0.060, 0.080)
    true = rate(distance, 0.005, 35.0, True)
    chain = golden_chain()
    print(f"distance = {distance:.6f} m")
    print(f"rate = {true:.6e} s^-1")
    print("golden chain", chain)
    print(f"answer in 1e6 units = {true / 1e6:.6f} -> {three_sig(true / 1e6)}")

    traps = {
        "no cosine": rate(distance, 0.005, 35.0, False),
        "vertical rise as distance": rate(0.080, 0.005, 35.0, True),
        "horizontal run as distance": rate(0.060, 0.005, 35.0, True),
        "vertical rise and no cosine": rate(0.080, 0.005, 35.0, False),
        "diameter as radius": rate(distance, 0.010, 35.0, True),
    }
    for name, value in traps.items():
        print(f"{name}: {value / 1e6:.6f} -> {three_sig(value / 1e6)}")

    assert abs(distance - 0.100) < 1e-12
    assert three_sig(true / 1e6) == 1.02
    assert three_sig(chain["rate"] / 1e6) == 1.02
    assert three_sig(traps["no cosine"] / 1e6) == 1.25
    print("ok")


if __name__ == "__main__":
    main()
