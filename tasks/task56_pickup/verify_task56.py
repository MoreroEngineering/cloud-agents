#!/usr/bin/env python3
"""Recompute the Task 56 square-loop golden from the displayed lines."""

from decimal import Decimal, ROUND_HALF_UP
import math


def round6(x):
    x = float(x)
    if x == 0.0:
        return 0.0
    exp = math.floor(math.log10(abs(x)))
    digits = 5 - exp
    quantum = Decimal("1").scaleb(-digits)
    return float(Decimal(format(x, ".16g")).quantize(quantum, rounding=ROUND_HALF_UP))


def main():
    mu0 = 1.25700e-6
    a = 0.0800000
    r = 0.00100000
    two_pi = 6.28319

    two_a = round6(2 * a)
    ratio = round6(two_a / r)
    ln_ratio = round6(math.log(ratio))
    bracket = round6(ln_ratio - 0.750000)
    mu0a = round6(mu0 * a)
    pref = round6(mu0a / two_pi)
    ls = round6(pref * bracket)
    root2 = round6(math.sqrt(2))
    one_plus = round6(1 + root2)
    ln_m = round6(math.log(one_plus))
    m_bracket = round6(ln_m - root2 + 1.00000)
    mutual = round6(pref * m_bracket)
    diff = round6(ls - mutual)
    inductance = round6(4 * diff)
    nano = inductance * 1e9

    shown = {
        "2a": (two_a, 0.160000),
        "ratio": (ratio, 160.000),
        "ln": (ln_ratio, 5.07517),
        "bracket": (bracket, 4.32517),
        "mu0a": (mu0a, 1.00560e-7),
        "pref": (pref, 1.60046e-8),
        "Ls": (ls, 6.92226e-8),
        "sqrt2": (root2, 1.41421),
        "1+sqrt2": (one_plus, 2.41421),
        "lnM": (ln_m, 0.881372),
        "Mbracket": (m_bracket, 0.467162),
        "M": (mutual, 7.47674e-9),
        "Ls-M": (diff, 6.17459e-8),
        "L": (inductance, 2.46984e-7),
    }
    for name, (got, expect) in shown.items():
        if abs(got - expect) > 5e-12 * max(1.0, abs(expect)):
            # compare at 6 significant figures
            if round6(got) != expect and abs(round6(got) - expect) / abs(expect) > 1e-6:
                raise SystemExit(f"{name}: got {got}, golden shows {expect}")

    if float(f"{nano:.3g}") != 247.0:
        raise SystemExit(f"final answer {nano} does not round to 247")

    # NIST example: a = 100 cm, rho = 0.1 cm gives 5.107 uH.
    a_nist = 1.00000
    r_nist = 0.00100000
    pref_n = round6(round6(mu0 * a_nist) / two_pi)
    ls_n = round6(pref_n * round6(round6(math.log(round6(2 * a_nist / r_nist))) - 0.750000))
    m_n = round6(pref_n * m_bracket)
    l_nist = round6(4 * round6(ls_n - m_n))
    if abs(l_nist - 5.107e-6) / 5.107e-6 > 0.002:
        raise SystemExit(f"NIST check failed: {l_nist}")

    distractors = [202, 231, 262, 277, 293]
    answer = 247
    for d in distractors:
        if abs(d - answer) / answer < 0.02:
            raise SystemExit(f"distractor {d} within 2% of answer")
    for i, d1 in enumerate(distractors):
        for d2 in distractors[i + 1 :]:
            if abs(d1 - d2) / max(d1, d2) < 0.02:
                raise SystemExit(f"distractors {d1} and {d2} within 2%")

    print(f"golden {nano:.6g} nH -> 247")
    print("NIST square example within 0.2%")
    print("distractors clear the 2% gaps")


if __name__ == "__main__":
    main()
