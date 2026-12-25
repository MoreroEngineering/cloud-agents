"""Check the two-loop steady state and the closed-loop poles."""


def poles():
    # z_dot = r - u, u = 3 (z - 0.5 y), y_dot = -2 y + u + d
    # z_dot = -3 z + 1.5 y + r
    # y_dot =  3 z - 3.5 y + d
    a11, a12 = -3.0, 1.5
    a21, a22 = 3.0, -3.5
    trace = a11 + a22
    det = a11 * a22 - a12 * a21
    disc = trace * trace - 4.0 * det
    root = disc ** 0.5
    return (trace + root) / 2.0, (trace - root) / 2.0


def simulate(steps=40000, dt=0.0005, z=0.0, y=0.0):
    r = 2.40
    d = 0.800
    for _ in range(steps):
        u = 3.00 * (z - 0.500 * y)
        z = z + dt * (r - u)
        y = y + dt * (-2.00 * y + u + d)
    return y, u, z


def main():
    p1, p2 = poles()
    print(f"poles = {p1:.6f}, {p2:.6f}")
    y, u, z = simulate()
    print(f"steady y = {y:.6f}")
    print(f"steady u = {u:.6f}")
    print(f"steady z = {z:.6f}")

    y_kick, _, _ = simulate(z=0.30, y=-0.20)
    print(f"after kick y = {y_kick:.6f}")

    # Hand chain.
    u_ss = 2.40000
    v_ss = u_ss + 0.800000
    y_ss = v_ss / 2.00000
    print(f"hand y = {y_ss:.6f}")

    assert p1 < 0.0 and p2 < 0.0
    assert abs(y - 1.6) < 1e-6
    assert abs(y_kick - 1.6) < 1e-6
    assert abs(y_ss - 1.6) < 1e-12

    answer = 1.60
    distractors = [1.20, 2.40, 3.20, 4.00, 4.80]
    values = [answer] + distractors
    for i, a in enumerate(values):
        assert 1.00 <= a <= 9.99
        for b in values[i + 1 :]:
            assert abs(a - b) / min(a, b) > 0.02, (a, b)
    print("checks passed")


if __name__ == "__main__":
    main()
