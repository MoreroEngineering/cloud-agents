"""Reproduce the lift from the flight-path, fuselage, and thrust angles."""

import math


def three_sig(x):
    return float(f"{x:.3g}")


def main():
    weight = 80.0  # kN
    thrust = 18.0  # kN
    gamma = 8.00
    body_above_path = 5.00
    thrust_above_body = 7.00
    thrust_above_path = body_above_path + thrust_above_body

    lift = weight * math.cos(math.radians(gamma)) - thrust * math.sin(math.radians(thrust_above_path))
    trap = weight * math.cos(math.radians(gamma))
    only_body = weight * math.cos(math.radians(gamma)) - thrust * math.sin(math.radians(thrust_above_body))

    print(f"thrust above path = {thrust_above_path:.6f} deg")
    print(f"lift = {lift:.6f} kN -> {three_sig(lift)}")
    print(f"trap ignore thrust component = {trap:.6f} kN -> {three_sig(trap)}")
    print(f"trap thrust angle from body only = {only_body:.6f} kN -> {three_sig(only_body)}")

    # Hand check of the displayed factors.
    print("cos 8", math.cos(math.radians(8.0)))
    print("sin 12", math.sin(math.radians(12.0)))

    assert three_sig(lift) == 75.5
    assert three_sig(trap) == 79.2
    print("ok")


if __name__ == "__main__":
    main()
