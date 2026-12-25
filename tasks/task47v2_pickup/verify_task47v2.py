"""Check the true count rate for the extending dead-time pulse train."""

import math


def low_root(target):
    x = 0.25
    for _ in range(40):
        f = x * math.exp(-x) - target
        fp = math.exp(-x) * (1.0 - x)
        x = x - f / fp
    return x


def main():
    m = 5000.0
    tau = 40.0e-6
    mt = m * tau
    x = low_root(mt)
    n = x / tau
    trap = m / (1.0 - m * tau)
    high = None
    # second root, for the notes only
    y = 2.5
    for _ in range(40):
        f = y * math.exp(-y) - mt
        fp = math.exp(-y) * (1.0 - y)
        y = y - f / fp
    high = y / tau

    print(f"m*tau = {mt:.6f}")
    print(f"x = {x:.6f}")
    print(f"n = {n:.6f}")
    print(f"check m = {n * math.exp(-n * tau):.6f}")
    print(f"nonparalysable inverse = {trap:.6f}")
    print(f"high root = {high:.6f}")

    assert abs(mt - 0.200000) < 1e-12
    assert abs(x - 0.259171) < 5e-7
    assert abs(n - 6479.28) < 0.01
    assert abs(n * math.exp(-n * tau) - m) < 1e-6
    assert abs(trap - 6250.0) < 1e-9
    assert high > 60000

    answer = 6480
    distractors = [6250, 5000, 4000, 7500, 5600]
    values = [answer] + distractors
    for i, a in enumerate(values):
        assert 1000 <= a <= 9999
        for b in values[i + 1 :]:
            assert abs(a - b) / min(a, b) > 0.02, (a, b)
    assert abs(answer - trap) / trap > 0.02
    print("checks passed")


if __name__ == "__main__":
    main()
