"""Check the counter value after rising edge 12."""

ROWS = [
    (1, 0, 0, 0, 0),
    (2, 1, 1, 0, 0),
    (3, 1, 1, 0, 0),
    (4, 1, 0, 0, 0),
    (5, 1, 1, 1, 8),
    (6, 1, 1, 0, 8),
    (7, 1, 1, 0, 0),
    (8, 0, 1, 0, 0),
    (9, 1, 1, 1, 11),
    (10, 1, 1, 0, 11),
    (11, 1, 0, 0, 0),
    (12, 1, 1, 0, 0),
]


def run(rows, active_low=True, load_wins=True):
    q = 0
    hist = []
    for edge, rst, en, ld, d in rows:
        reset = (rst == 0) if active_low else (rst == 1)
        if reset:
            q = 0
        elif load_wins and ld == 1:
            q = d
        elif en == 1:
            q = (q + 1) % 16
        elif ld == 1:
            q = d
        hist.append((edge, q))
    return hist


def main():
    hist = run(ROWS)
    for edge, q in hist:
        print(f"edge {edge}: Q = {q}")
    final = hist[-1][1]
    trap_load = run(ROWS, load_wins=False)[-1][1]
    trap_reset = run(ROWS, active_low=False)[-1][1]
    print(f"final = {final}")
    print(f"count over load = {trap_load}")
    print(f"active-high reset = {trap_reset}")

    assert [q for _, q in hist] == [0, 1, 2, 2, 8, 9, 10, 0, 11, 12, 12, 13]
    assert final == 13
    assert trap_load == 3
    assert trap_reset == 0

    answer = 13
    distractors = [10, 11, 12, 14, 15]
    values = [answer] + distractors
    for i, a in enumerate(values):
        assert 10 <= a <= 99
        for b in values[i + 1 :]:
            assert abs(a - b) / min(a, b) > 0.02, (a, b)
    print("checks passed")


if __name__ == "__main__":
    main()
