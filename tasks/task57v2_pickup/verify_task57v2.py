"""Check the Task 57 v2 pipe-series wall shear, line by line."""

from math import isclose


def sig6(x: float) -> float:
    return float(f"{x:.6g}")


def main() -> None:
    d_a = 0.0400
    d_b = 0.0200
    l_a = 10.0
    l_b = 5.00
    dp = 60000.0

    da4 = d_a**4
    db4 = d_b**4
    assert isclose(da4, 2.56000e-6, rel_tol=0, abs_tol=1e-16)
    assert isclose(db4, 1.60000e-7, rel_tol=0, abs_tol=1e-18)

    a = l_a / da4
    b = l_b / db4
    assert isclose(a, 3.90625e6, rel_tol=0, abs_tol=1e-6)
    assert isclose(b, 3.12500e7, rel_tol=0, abs_tol=1e-4)

    ratio = a / b
    assert isclose(ratio, 0.125000, rel_tol=0, abs_tol=1e-12)

    denom = 1.0 + ratio
    assert isclose(denom, 1.12500, rel_tol=0, abs_tol=1e-12)

    dp_b = dp / denom
    assert isclose(dp_b, 53333.333333333336, rel_tol=0, abs_tol=1e-9)
    dp_b_shown = 53333.3

    # Force balance, independent of the laminar drop law.
    tau = dp_b_shown * d_b / (4.0 * l_b)
    assert isclose(tau, 53.3333, rel_tol=0, abs_tol=5e-5)

    # Same wall shear from the unrounded drop.
    tau_exact = dp_b * d_b / (4.0 * l_b)
    assert isclose(tau_exact, 53.333333333333336, rel_tol=0, abs_tol=1e-9)

    # Continuity: the two laminar drops recover the given total.
    dp_a = dp - dp_b
    assert isclose(dp_a / dp_b, ratio, rel_tol=0, abs_tol=1e-12)
    assert isclose(dp_a + dp_b, dp, rel_tol=0, abs_tol=1e-9)

    traps = {
        "equal_drop": 30000.0 * d_b / (4.0 * l_b),
        "length_split": (dp * l_b / (l_a + l_b)) * d_b / (4.0 * l_b),
        "diameter_squared": (dp / (1.0 + (l_a / d_a**2) / (l_b / d_b**2)))
        * d_b
        / (4.0 * l_b),
        "diameter_cubed": (dp / (1.0 + (l_a / d_a**3) / (l_b / d_b**3)))
        * d_b
        / (4.0 * l_b),
        "all_drop_on_second": dp * d_b / (4.0 * l_b),
    }
    assert isclose(traps["equal_drop"], 30.0)
    assert isclose(traps["length_split"], 20.0)
    assert isclose(traps["diameter_squared"], 40.0)
    assert isclose(traps["diameter_cubed"], 48.0)
    assert isclose(traps["all_drop_on_second"], 60.0)

    answer = 53.3
    values = [20.0, 30.0, 40.0, 48.0, 60.0]
    for v in values:
        assert abs(v - answer) / answer > 0.02
        assert 10.0 <= v <= 99.9
    for i, v in enumerate(values):
        for w in values[i + 1 :]:
            assert abs(v - w) / min(v, w) > 0.02

    print("pipe series wall shear", tau_exact)
    print("rounded answer", answer)
    print("traps", traps)
    print("sig6 check", sig6(tau_exact))
    print("ok")


if __name__ == "__main__":
    main()
