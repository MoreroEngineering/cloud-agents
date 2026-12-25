"""Independent ray check of the stepped-shield fluence."""

import math


def three_sig(x):
    return float(f"{x:.3g}")


def lead_path_mm():
    # Source (0, 6), detector (150, 42). Lead occupies the rectangles below.
    # Lower lip: x 40..100, y 0..18. Upper block: x 70..100, y 18..50.
    source = (0.0, 6.0)
    detector = (150.0, 42.0)
    steps = 200000
    inside = 0
    for i in range(steps):
        t = (i + 0.5) / steps
        x = source[0] + t * (detector[0] - source[0])
        y = source[1] + t * (detector[1] - source[1])
        in_lip = 40.0 <= x <= 100.0 and 0.0 <= y <= 18.0
        in_upper = 70.0 <= x <= 100.0 and 18.0 <= y <= 50.0
        if in_lip or in_upper:
            inside += 1
    length = math.hypot(detector[0] - source[0], detector[1] - source[1])
    return length * inside / steps, length


def main():
    path_mm, distance_mm = lead_path_mm()
    slope = (42.0 - 6.0) / 150.0
    path_hand = 40.0 * math.sqrt(1.0 + slope * slope)
    r_m = distance_mm / 1000.0
    activity = 2.00e9
    mu = 0.0200  # mm^-1
    geom = activity / (4.0 * math.pi * r_m * r_m)
    phi = geom * math.exp(-mu * path_hand)
    clear = geom

    print(f"ray path = {path_mm:.6f} mm")
    print(f"hand path = {path_hand:.6f} mm")
    print(f"distance = {distance_mm:.6f} mm")
    print(f"clear fluence = {clear:.6e}")
    print(f"attenuated fluence = {phi:.6e}")
    print(f"answer in 1e9 units = {phi / 1e9:.6f} -> {three_sig(phi / 1e9)}")
    print(f"clear trap in 1e9 units = {clear / 1e9:.6f} -> {three_sig(clear / 1e9)}")

    assert abs(path_mm - path_hand) / path_hand < 2e-4
    assert three_sig(phi / 1e9) == 2.94
    assert three_sig(clear / 1e9) == 6.69
    print("ok")


if __name__ == "__main__":
    main()
