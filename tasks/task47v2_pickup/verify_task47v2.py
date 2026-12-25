"""Reproduce the area-corrected anodic current density and the trap."""

import math


def three_sig(x):
    return float(f"{x:.3g}")


def solve(area_ratio, ba=0.0600, bc=0.120, i0=1.00e-5):
    shift = -ba * math.log10(area_ratio) / (ba + bc)
    ic = i0 * 10**shift
    ia = area_ratio * ic
    return ia, ic


def main():
    ia, ic = solve(10.0)
    print(f"ia = {ia:.6e} A/cm^2")
    print(f"ic = {ic:.6e} A/cm^2")
    print(f"answer in 1e-6 units = {ia / 1e-6:.6f} -> {three_sig(ia / 1e-6)}")
    print(f"trap intersection = {1.00e-5 / 1e-6:.6f} -> {three_sig(1.00e-5 / 1e-6)}")

    ia_swap, _ = solve(10.0, ba=0.120, bc=0.0600)
    ia_r5, _ = solve(5.0)
    ia_r20, _ = solve(20.0)
    print("swap slopes", ia_swap / 1e-6)
    print("ratio 5", ia_r5 / 1e-6)
    print("ratio 20", ia_r20 / 1e-6)
    print("sqrt ratio", 1.00e-5 * math.sqrt(10.0) / 1e-6)

    assert three_sig(ia / 1e-6) == 46.4
    assert three_sig(1.00e-5 / 1e-6) == 10.0
    print("ok")


if __name__ == "__main__":
    main()
