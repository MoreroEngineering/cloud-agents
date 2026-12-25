"""Reproduce the slanted-bore exit rate and the main wrong paths."""

import math
from decimal import Decimal, ROUND_HALF_UP

A = 4.80000e9  # Bq


def round6(x):
    d = Decimal(repr(float(x)))
    if d == 0:
        return 0.0
    quant = Decimal(10) ** (d.adjusted() - 5)
    return float(d.quantize(quant, rounding=ROUND_HALF_UP))


def three_sig(x):
    return float(f"{x:.3g}")


def exit_rate(radius_m, path_m):
    alpha = math.atan(radius_m / path_m)
    return A * math.sin(alpha / 2.0) ** 2


def golden_chain():
    cosine = round6(math.cos(math.radians(40.0)))
    path = round6(0.160000 / cosine)
    ratio = round6(0.0120000 / path)
    alpha = round6(math.atan(ratio))
    half = round6(alpha / 2.0)
    sine = round6(math.sin(half))
    frac = round6(sine * sine)
    rate = round6(A * frac)
    return {
        "cosine": cosine,
        "path": path,
        "ratio": ratio,
        "alpha": alpha,
        "half": half,
        "sine": sine,
        "frac": frac,
        "rate": rate,
    }


def main():
    path = 0.160 / math.cos(math.radians(40.0))
    true = exit_rate(0.012, path)
    chain = golden_chain()
    print(f"path = {path:.6f} m")
    print(f"rate = {true:.6e} s^-1")
    print("golden chain", chain)
    print(f"answer in 1e6 units = {true / 1e6:.6f} -> {three_sig(true / 1e6)}")

    traps = {
        "wall thickness as path": exit_rate(0.012, 0.160),
        "no half": 2.0 * true,
        "path from sine": exit_rate(0.012, 0.160 / math.sin(math.radians(40.0))),
        "half rate": true / 2.0,
        "divide by cosine": true / math.cos(math.radians(40.0)),
    }
    for name, value in traps.items():
        print(f"{name}: {value / 1e6:.6f} -> {three_sig(value / 1e6)}")

    assert three_sig(true / 1e6) == 3.95
    assert three_sig(chain["rate"] / 1e6) == 3.95
    assert three_sig(traps["wall thickness as path"] / 1e6) == 6.72
    print("ok")


if __name__ == "__main__":
    main()
