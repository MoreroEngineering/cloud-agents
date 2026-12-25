"""Check the Task 57 v2 tank-thrust golden, line by line."""

from decimal import Decimal, ROUND_HALF_UP
from math import sqrt


def sig6(x: float) -> Decimal:
    d = Decimal(f"{x:.16g}")
    if d == 0:
        return Decimal("0")
    quant = Decimal("1").scaleb(d.adjusted() - 5)
    return d.quantize(quant, rounding=ROUND_HALF_UP)


def main() -> None:
    pi = Decimal("3.142")
    d = Decimal("0.0200")
    length = Decimal("6.40")
    head = Decimal("3.00")
    rho = Decimal("900")
    mu = Decimal("0.0800")
    g = Decimal("9.81")

    area = sig6(float(pi * d * d / 4))
    assert area == Decimal("0.000314200")

    num = sig6(float(Decimal(32) * mu * length))
    assert num == Decimal("16.3840")

    den = sig6(float(rho * d * d))
    assert den == Decimal("0.360000")

    coeff = sig6(float(num / den))
    assert coeff == Decimal("45.5111")

    gh = sig6(float(g * head))
    assert gh == Decimal("29.4300")

    coeff2 = sig6(float(coeff * coeff))
    assert coeff2 == Decimal("2071.26")

    four = sig6(float(Decimal(4) * gh))
    assert four == Decimal("117.720")

    disc = sig6(float(coeff2 + four))
    assert disc == Decimal("2188.98")

    root = sig6(sqrt(float(disc)))
    assert root == Decimal("46.7865")

    speed = sig6(float((-coeff + root) / 2))
    assert speed == Decimal("0.637700")

    re = sig6(float(rho * speed * d / mu))
    assert re == Decimal("143.483")
    assert re < Decimal("2300")

    le_over_d = sig6(float(Decimal("0.0600") * re))
    assert le_over_d == Decimal("8.60898")

    le = sig6(float(le_over_d * d))
    assert le == Decimal("0.172180")
    assert length > le

    alpha = 8 * (1 / 4)
    assert alpha == 2
    beta = 8 * (0.5 - 0.5 + 1 / 6)
    assert abs(beta - 4 / 3) < 1e-12

    mdot = sig6(float(rho * area * speed))
    assert mdot == Decimal("0.180329")

    force = sig6(float(Decimal(4) / Decimal(3) * mdot * speed))
    assert force == Decimal("0.153328")
    assert round(float(force), 3) == 0.153

    answer = Decimal("0.153")
    distractors = [
        Decimal("0.117"),
        Decimal("0.158"),
        Decimal("0.230"),
        Decimal("0.259"),
        Decimal("0.460"),
    ]
    for value in distractors:
        assert Decimal("0.100") <= value <= Decimal("0.999")
        assert abs(value - answer) / answer > Decimal("0.02")
    for i, left in enumerate(distractors):
        for right in distractors[i + 1 :]:
            assert abs(left - right) / min(left, right) > Decimal("0.02")

    print("golden and distractors check out")
    print(f"Final Answer: {answer}")


if __name__ == "__main__":
    main()
