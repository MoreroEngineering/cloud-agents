#!/usr/bin/env python3
"""Check the Task 58 crane-hook answer from the displayed golden lines."""

from decimal import Decimal, ROUND_HALF_UP
import math


def r6(x: Decimal) -> Decimal:
    return x.quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP)


def r4(x: Decimal) -> Decimal:
    return x.quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)


def main() -> None:
    ri = Decimal("40.0")
    ro = Decimal("80.0")
    b = Decimal("20.0")
    p = Decimal("8000.00")

    h = r4(ro - ri)
    area = r6(b * h)
    radius = r4((ri + ro) / 2)
    ln2 = Decimal("0.693147")
    rn = r4(h / ln2)
    ecc = r4(radius - rn)
    moment = r6(p * radius)
    direct = r6(p / area)
    hi = r4(rn - ri)
    bend_i = r6(moment * hi / (area * ecc * ri))
    total_i = r6(direct + bend_i)
    ho = r4(ro - rn)
    bend_o = r6(moment * ho / (area * ecc * ro))
    total_o = r6(direct - bend_o)

    # Independent float check of the same Winkler-Bach result.
    rn_f = float(h) / math.log(float(ro) / float(ri))
    e_f = float(radius) - rn_f
    sig = float(p) / float(area) + float(moment) * (rn_f - float(ri)) / (
        float(area) * e_f * float(ri)
    )

    trap_straight = r6(direct + moment * (h / 2) / (b * h**3 / 12))
    trap_bend_only = bend_i
    trap_wrong_arm = r6(direct + moment * (radius - ri) / (area * ecc * ri))

    answer = int(total_i.quantize(Decimal("1"), rounding=ROUND_HALF_UP))

    print(f"h = {h}")
    print(f"A = {area}")
    print(f"R = {radius}")
    print(f"rn = {rn}")
    print(f"e = {ecc}")
    print(f"M = {moment}")
    print(f"direct = {direct}")
    print(f"hi = {hi}")
    print(f"bend_i = {bend_i}")
    print(f"total_i = {total_i}")
    print(f"total_o = {total_o}")
    print(f"float_sig = {sig:.6f}")
    print(f"trap_straight = {trap_straight}")
    print(f"trap_bend_only = {trap_bend_only}")
    print(f"trap_wrong_arm = {trap_wrong_arm}")
    print(f"answer = {answer}")

    assert h == Decimal("40.0000")
    assert area == Decimal("800.000000")
    assert radius == Decimal("60.0000")
    assert rn == Decimal("57.7078")
    assert ecc == Decimal("2.2922")
    assert moment == Decimal("480000.000000")
    assert direct == Decimal("10.000000")
    assert hi == Decimal("17.7078")
    assert bend_i == Decimal("115.879000") or abs(bend_i - Decimal("115.879")) < Decimal("0.001")
    assert abs(total_i - Decimal("125.879")) < Decimal("0.001")
    assert total_o < 0
    assert abs(Decimal(str(sig)) - Decimal("125.879")) < Decimal("0.001")
    assert trap_straight == Decimal("100.000000")
    assert answer == 126
    print("PASS")


if __name__ == "__main__":
    main()
