#!/usr/bin/env python3
"""Check the Task 56 finite-wire force from the displayed golden lines."""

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
    length = Decimal("0.0800000")
    spacing = Decimal("0.0200000")
    current = Decimal("50.0")
    mu = Decimal("1.25700e-6")

    span2 = r6(length * length + spacing * spacing)
    assert span2 == Decimal("0.00680000")

    root = r6(Decimal(str(math.sqrt(float(span2)))))
    assert root == Decimal("0.0824621")

    factor = r6(root - spacing)
    assert factor == Decimal("0.0624621")

    i2 = r6(current * current)
    assert i2 == Decimal("2500.00")

    mu_i2 = r6(mu * i2)
    assert mu_i2 == Decimal("0.00314250")

    two_pi = r6(Decimal(str(2 * math.pi)))
    assert two_pi == Decimal("6.28319")

    two_pi_d = r6(two_pi * spacing)
    assert two_pi_d == Decimal("0.125664")

    pref = r6(mu_i2 / two_pi_d)
    assert pref == Decimal("0.0250072")

    force = r6(pref * factor)
    assert force == Decimal("0.00156200")

    force_mn = r6(force * Decimal("1000"))
    assert force_mn == Decimal("1.56200")
    assert three_sig(force_mn) == 1.56

    trap = r6(pref * length)
    assert three_sig(trap * Decimal("1000")) == 2.0

    print("golden 1.56 mN")
    print("trap", three_sig(trap * Decimal("1000")), "mN")


if __name__ == "__main__":
    main()
