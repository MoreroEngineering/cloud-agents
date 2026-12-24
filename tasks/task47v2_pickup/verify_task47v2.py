"""Reproduce the Task 47 v2 golden value and the point-source trap."""

import math

A = 3.60e9  # Bq
R = 0.0200  # m
D = 0.0200  # m


def closed_form():
    sigma = A / (math.pi * R * R)
    phi = (sigma / 4.0) * math.log(1.0 + (R / D) ** 2)
    return sigma, phi


def point_source():
    return A / (4.0 * math.pi * D * D)


def ring_integral(n=200000):
    sigma = A / (math.pi * R * R)
    acc = 0.0
    dr = R / n
    for i in range(n):
        rho = (i + 0.5) * dr
        acc += rho / (D * D + rho * rho) * dr
    return (sigma / 2.0) * acc


def three_sig(x):
    return float(f"{x:.3g}")


def main():
    sigma, phi = closed_form()
    phi_num = ring_integral()
    trap = point_source()
    print(f"sigma = {sigma:.6e} m^-2 s^-1")
    print(f"closed form phi = {phi:.6e} m^-2 s^-1")
    print(f"ring integral phi = {phi_num:.6e} m^-2 s^-1")
    print(f"relative gap = {abs(phi_num - phi) / phi:.3e}")
    print(f"point-source trap = {trap:.6e} m^-2 s^-1")
    print(f"answer in 1e11 units = {phi / 1e11:.6f} -> {three_sig(phi / 1e11)}")
    print(f"trap in 1e11 units = {trap / 1e11:.6f} -> {three_sig(trap / 1e11)}")
    assert abs(phi_num - phi) / phi < 1e-8
    assert three_sig(phi / 1e11) == 4.96
    assert three_sig(trap / 1e11) == 7.16
    print("ok")


if __name__ == "__main__":
    main()
