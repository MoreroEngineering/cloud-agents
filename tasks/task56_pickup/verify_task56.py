#!/usr/bin/env python3
"""Verify the Task 56 tilted search-coil flux linkage.

The coil is a flat rectangle. Its near side stays parallel to a long straight
wire. The coil is swung about that near side, so the far side is closer to the
wire than the flat width would suggest. The script recomputes the golden
numbers, checks a direct surface integral, and checks the trap answers.
"""

import math

A = 0.0160000  # near-side distance from the wire axis, m
B = 0.0640000  # coil width, m
L = 0.0500000  # coil length along the wire, m
ALPHA_DEG = 80.0
I = 100.0  # A
N = 100

MU0 = 4.0e-7 * math.pi
MU0_4SIG = 1.257e-6


def far_distance(a, b, alpha_deg):
    alpha = math.radians(alpha_deg)
    return math.sqrt(a * a + b * b + 2.0 * a * b * math.cos(alpha))


def flux_linkage(n, i, length, a, rho, mu0=MU0):
    return n * mu0 * i * length / (2.0 * math.pi) * math.log(rho / a)


def surface_integral(n, i, length, a, b, alpha_deg, mu0=MU0, samples=200000):
    """Integrate B·n over the tilted rectangle by the midpoint rule."""
    alpha = math.radians(alpha_deg)
    ds = b / samples
    acc = 0.0
    for k in range(samples):
        s = (k + 0.5) * ds
        rho2 = a * a + s * s + 2.0 * a * s * math.cos(alpha)
        bn = mu0 * i / (2.0 * math.pi * rho2) * (s + a * math.cos(alpha))
        acc += bn * ds * length
    return n * acc


def center_estimate(n, i, length, a, b, alpha_deg, mu0=MU0):
    """B·n at the coil centre, times the coil area."""
    alpha = math.radians(alpha_deg)
    s = 0.5 * b
    x = a + s * math.cos(alpha)
    y = s * math.sin(alpha)
    rho2 = x * x + y * y
    bn = mu0 * i / (2.0 * math.pi * rho2) * (s + a * math.cos(alpha))
    return n * bn * length * b


def three_sig(value):
    return float(f"{value:.3g}")


def answers(mu0):
    alpha = math.radians(ALPHA_DEG)
    rho = far_distance(A, B, ALPHA_DEG)
    rho_wrong = math.sqrt(A * A + B * B - 2.0 * A * B * math.cos(alpha))
    bn_near = mu0 * I / (2.0 * math.pi * A)
    return {
        "key": flux_linkage(N, I, L, A, rho, mu0) * 1e6,
        "flat": flux_linkage(N, I, L, A, A + B, mu0) * 1e6,
        "centre": center_estimate(N, I, L, A, B, ALPHA_DEG, mu0) * 1e6,
        "wrong cosine": flux_linkage(N, I, L, A, rho_wrong, mu0) * 1e6,
        "half turns": flux_linkage(N, I, L, A, rho, mu0) * 1e6 / 2.0,
        "near field": N * bn_near * L * B * 1e6,
    }


def main():
    rho = far_distance(A, B, ALPHA_DEG)
    exact = answers(MU0)
    sig4 = answers(MU0_4SIG)
    lam_num = surface_integral(N, I, L, A, B, ALPHA_DEG)

    print("cos(80 deg)              ", f"{math.cos(math.radians(ALPHA_DEG)):.6f}")
    print("far-side distance rho    ", f"{rho:.6e}", "m")
    print("rho / a                  ", f"{rho / A:.6f}")
    print("ln(rho / a)              ", f"{math.log(rho / A):.6f}")
    print("flux linkage             ", f"{exact['key']:.6f}", "uWb")
    print("3 sig fig answer         ", three_sig(exact["key"]))
    print("surface integral         ", f"{lam_num * 1e6:.6f}", "uWb")
    for name in ("flat", "centre", "wrong cosine", "half turns", "near field"):
        print(f"{name:24}", f"{exact[name]:.6f}", "uWb", "->", three_sig(exact[name]))
    print("4 sig fig mu0 key        ", f"{sig4['key']:.6f}", "uWb", "->", three_sig(sig4["key"]))

    rho0 = far_distance(A, B, 0.0)
    assert abs(rho0 - (A + B)) < 1e-15
    assert abs(exact["key"] - lam_num * 1e6) / exact["key"] < 1e-8

    expected = {
        "key": 146.0,
        "flat": 161.0,
        "centre": 153.0,
        "wrong cosine": 137.0,
        "half turns": 72.8,
        "near field": 400.0,
    }
    for name, want in expected.items():
        assert three_sig(exact[name]) == want, (name, exact[name], three_sig(exact[name]))
        assert three_sig(sig4[name]) == want, (name, sig4[name], three_sig(sig4[name]))

    published = [expected[name] for name in expected]
    assert len(set(published)) == len(published)
    assert abs(exact["flat"] - exact["key"]) / exact["key"] > 0.08
    # Neither convention sits on a 3-sig-fig rounding edge.
    assert abs(exact["key"] - 145.5) > 0.05
    assert abs(sig4["key"] - 145.5) > 0.05

    print("all checks passed")


if __name__ == "__main__":
    main()
