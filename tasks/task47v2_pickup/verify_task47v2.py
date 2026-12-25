"""Check the ramp-channel wall pressure and the station window."""

import math
from math import floor, log10

GAMMA = 1.40


def r6(x):
    digits = 6 - int(floor(log10(abs(x)))) - 1
    return round(x, digits)


def deflection_deg(mach, beta_deg):
    beta = math.radians(beta_deg)
    numer = 2.0 * math.cos(beta) / math.sin(beta) * (mach * mach * math.sin(beta) ** 2 - 1.0)
    denom = mach * mach * (GAMMA + math.cos(2.0 * beta)) + 2.0
    return math.degrees(math.atan(numer / denom))


def pressure_ratio(mach, beta_deg):
    mn = mach * math.sin(math.radians(beta_deg))
    return 1.0 + 2.0 * GAMMA / (GAMMA + 1.0) * (mn * mn - 1.0)


def mach_after(mach, beta_deg, theta_deg):
    mn1 = mach * math.sin(math.radians(beta_deg))
    mn2 = math.sqrt((1.0 + 0.5 * (GAMMA - 1.0) * mn1 * mn1) / (GAMMA * mn1 * mn1 - 0.5 * (GAMMA - 1.0)))
    return mn2 / math.sin(math.radians(beta_deg - theta_deg))


def golden_chain():
    beta1 = 31.8506
    mn1 = r6(2.50000 * math.sin(math.radians(beta1)))
    mn1sq = r6(mn1 * mn1)
    pr1 = r6(1.0 + 1.16667 * r6(mn1sq - 1.0))
    p2 = r6(80.0000 * pr1)

    mn2n = r6(math.sqrt(r6(1.0 + 0.200000 * mn1sq) / r6(1.40000 * mn1sq - 0.200000)))
    m2 = r6(mn2n / math.sin(math.radians(beta1 - 10.0000)))

    beta2 = 37.6827
    mn2 = r6(m2 * math.sin(math.radians(beta2)))
    mn2sq = r6(mn2 * mn2)
    pr2 = r6(1.0 + 1.16667 * r6(mn2sq - 1.0))
    p3 = r6(p2 * pr2)

    mn3n = r6(math.sqrt(r6(1.0 + 0.200000 * mn2sq) / r6(1.40000 * mn2sq - 0.200000)))
    m3 = r6(mn3n / math.sin(math.radians(beta2 - 10.0000)))

    x_hit = r6(80.0000 / math.tan(math.radians(beta1)))
    tan_phi = r6(math.tan(math.radians(beta2 - 10.0000)))
    tan_ramp = r6(math.tan(math.radians(10.0000)))
    x_ramp = r6(r6(80.0000 + r6(x_hit * tan_phi)) / r6(tan_phi + tan_ramp))
    y_ramp = r6(x_ramp * tan_ramp)
    beta3 = 46.5013
    x_back = r6(x_ramp + r6(r6(80.0000 - y_ramp) / math.tan(math.radians(beta3))))
    return {
        "mn1": mn1,
        "pr1": pr1,
        "p2": p2,
        "m2": m2,
        "mn2": mn2,
        "pr2": pr2,
        "p3": p3,
        "m3": m3,
        "x_hit": x_hit,
        "x_ramp": x_ramp,
        "x_back": x_back,
        "theta1": deflection_deg(2.50000, beta1),
        "theta2": deflection_deg(m2, beta2),
        "theta3": deflection_deg(m3, beta3),
    }


def main():
    chain = golden_chain()
    for key, value in chain.items():
        print(f"{key} = {value}")

    assert abs(chain["theta1"] - 10.0) < 1e-4
    assert abs(chain["theta2"] - 10.0) < 1e-4
    assert abs(chain["theta3"] - 10.0) < 1e-4
    assert chain["p2"] == 149.110
    assert chain["p3"] == 257.990
    assert chain["x_hit"] < 180.0 < chain["x_back"]
    assert round(chain["p3"]) == 258

    # Direct evaluation from the same wave angles.
    p2 = 80.0 * pressure_ratio(2.50, 31.8506)
    m2 = mach_after(2.50, 31.8506, 10.0)
    p3 = p2 * pressure_ratio(m2, 37.6827)
    print(f"direct p2 = {p2:.6f}")
    print(f"direct p3 = {p3:.6f}")
    assert abs(p3 - 257.990) < 0.02

    answer = 258
    distractors = [149, 133, 278, 425, 570]
    values = [answer] + distractors
    for i, a in enumerate(values):
        assert 100 <= a <= 999
        for b in values[i + 1 :]:
            assert abs(a - b) / min(a, b) > 0.02, (a, b)
    print("checks passed")


if __name__ == "__main__":
    main()
