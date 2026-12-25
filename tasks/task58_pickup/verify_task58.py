#!/usr/bin/env python3
"""Check the Task 58 spring-stress answer from the displayed golden lines."""

from decimal import Decimal, ROUND_HALF_UP
import math


def r6(x: Decimal) -> Decimal:
    return x.quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP)


def main() -> None:
    d = Decimal("40.0")
    wire = Decimal("5.00")
    force = Decimal("200")
    pi = Decimal("3.14159")

    index = r6(d / wire)
    d3 = r6(wire ** 3)
    pid3 = (pi * d3).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
    tau0 = ((Decimal(8) * force * d) / pid3).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
    kw = ((Decimal(4) * index - 1) / (Decimal(4) * index - 4) + Decimal("0.615") / index).quantize(
        Decimal("0.00001"), rounding=ROUND_HALF_UP
    )
    tau = (kw * tau0).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
    answer = int(tau.quantize(Decimal("1"), rounding=ROUND_HALF_UP))

    # Bergstrasser lands inside the 2 percent band of the Wahl value.
    kb = (4 * float(index) + 2) / (4 * float(index) - 3)
    tau_b = kb * float(tau0)
    ks = 1 + 0.5 / float(index)
    tau_s = ks * float(tau0)

    print(f"index = {index}")
    print(f"d3 = {d3}")
    print(f"pi_d3 = {pid3}")
    print(f"tau0 = {tau0}")
    print(f"Kw = {kw}")
    print(f"tau = {tau}")
    print(f"answer = {answer}")
    print(f"bergstrasser = {tau_b:.6f}")
    print(f"direct_shear_only = {tau_s:.6f}")
    print(f"float_wahl = {((4*8-1)/(4*8-4)+0.615/8) * (8*200*40/(math.pi*5**3)):.6f}")

    assert index == Decimal("8.000000")
    assert d3 == Decimal("125.000000")
    assert pid3 == Decimal("392.699")
    assert tau0 == Decimal("162.975")
    assert kw == Decimal("1.18402")
    assert tau == Decimal("192.966")
    assert answer == 193
    assert abs(tau_b - 193) / 193 < 0.02
    assert abs(tau_s - 193) / 193 > 0.02
    print("PASS")


if __name__ == "__main__":
    main()
