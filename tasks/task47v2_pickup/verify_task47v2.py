"""Check the feedback-loop steady state and stability."""


def simulate(feedback_gain, summer_sign, steps=30000, dt=0.001):
    x = 0.0
    r = 1.50
    for _ in range(steps):
        y = 2.00 * x
        sensor = feedback_gain * y
        e = r + summer_sign * sensor
        x = x + dt * e
    return 2.00 * x, x


def main():
    y, x = simulate(feedback_gain=-0.500, summer_sign=1.0)
    print(f"steady y = {y:.6f}")
    print(f"steady x = {x:.6f}")

    # Algebra: 1.50 - 0.500*y = 0.
    y_alg = 1.50 / 0.500
    print(f"algebra y = {y_alg:.6f}")

    y_unity, _ = simulate(feedback_gain=1.0, summer_sign=-1.0)
    print(f"unity negative feedback y = {y_unity:.6f}")

    # A small kick must decay back to the same steady output.
    x = 1.50 + 0.40
    r = 1.50
    dt = 0.001
    for _ in range(20000):
        y = 2.00 * x
        e = r + (-0.500) * y
        x = x + dt * e
    print(f"after kick y = {2.00 * x:.6f}")

    assert abs(y - 3.0) < 1e-6
    assert abs(y_alg - 3.0) < 1e-12
    assert abs(2.00 * x - 3.0) < 1e-6
    assert abs(y_unity - 1.5) < 1e-6

    answer = 3.00
    distractors = [1.50, 2.00, 4.50, 6.00, 7.50]
    values = [answer] + distractors
    for i, a in enumerate(values):
        assert 1.00 <= a <= 9.99
        for b in values[i + 1 :]:
            assert abs(a - b) / min(a, b) > 0.02, (a, b)
    print("checks passed")


if __name__ == "__main__":
    main()
