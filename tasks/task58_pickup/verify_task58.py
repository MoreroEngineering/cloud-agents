#!/usr/bin/env python3
"""Check the Task 58 reciprocity answer from the displayed golden lines."""

from decimal import Decimal, ROUND_HALF_UP


def r6(x: Decimal) -> Decimal:
    return x.quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP)


def r3sig_mm(x: Decimal) -> str:
    # 0.195000 mm to 3 significant figures
    return f"{x:.3g}"


def main() -> None:
    load_g = Decimal("400.000")
    load_p = Decimal("650.000")
    move_p_from_g = Decimal("0.120000")
    move_g_from_g = Decimal("0.200000")

    # Step: cross flexibility from the first test, mm/N
    f_pg = r6(move_p_from_g / load_g)
    # Maxwell: f_gp = f_pg
    f_gp = f_pg
    move_g = r6(f_gp * load_p)

    trap_direct = r6(move_g_from_g * load_p / load_g)
    trap_unscaled = move_p_from_g
    trap_inverse = r6(move_p_from_g * load_g / load_p)
    trap_first_g = move_g_from_g
    trap_sum = r6(move_g_from_g + move_p_from_g)

    print(f"f_pg = {f_pg}")
    print(f"move_g = {move_g}")
    print(f"answer = {r3sig_mm(move_g)}")
    print(f"trap_direct = {trap_direct}")
    print(f"trap_unscaled = {trap_unscaled}")
    print(f"trap_inverse = {trap_inverse}")
    print(f"trap_first_g = {trap_first_g}")
    print(f"trap_sum = {trap_sum}")

    assert f_pg == Decimal("0.000300")
    assert move_g == Decimal("0.195000")
    assert r3sig_mm(move_g) == "0.195"
    assert trap_direct == Decimal("0.325000")
    print("verification_ok")


if __name__ == "__main__":
    main()
