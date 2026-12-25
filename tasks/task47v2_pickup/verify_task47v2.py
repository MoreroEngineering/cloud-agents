"""Check the lung-mixing oxygen partial pressure from the printed curve."""

POINTS = {
    0: 0.000,
    10: 0.097,
    20: 0.320,
    30: 0.574,
    40: 0.749,
    50: 0.850,
    60: 0.906,
    70: 0.938,
    80: 0.957,
    90: 0.969,
    100: 0.977,
    110: 0.983,
    120: 0.987,
}


def r6(x):
    if x == 0:
        return 0.0
    from math import floor, log10

    digits = 6 - int(floor(log10(abs(x)))) - 1
    return round(x + 0.0, digits)


def saturation(p):
    p0 = 10 * int(p // 10)
    if p0 == p:
        return POINTS[int(p)]
    t = (p - p0) / 10.0
    return POINTS[p0] + t * (POINTS[p0 + 10] - POINTS[p0])


def content(p, hb=15.0, bind=1.34, dissolved=0.00310):
    return bind * hb * saturation(p) + dissolved * p


def invert(target):
    lo, hi = 0.0, 120.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if content(mid) < target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def golden_chain():
    # Each line uses the rounded value carried from the line before.
    s_b = 0.977
    bound_b = r6(1.34 * 15.0 * s_b)
    diss_b = r6(0.00310 * 100.0)
    c_b = r6(bound_b + diss_b)

    s_a = 0.749
    bound_a = r6(1.34 * 15.0 * s_a)
    diss_a = r6(0.00310 * 40.0)
    c_a = r6(bound_a + diss_a)

    share_b = r6(0.650 * c_b)
    share_a = r6(0.350 * c_a)
    c_art = r6(share_b + share_a)

    cap = r6(1.34 * 15.0)
    slope = 0.00560000
    dcdp = r6(r6(cap * slope) + 0.00310000)
    c_50 = r6(r6(cap * 0.850000) + r6(0.00310000 * 50.0000))
    gap = r6(c_art - c_50)
    rise = r6(gap / dcdp)
    p_art = r6(50.0000 + rise)
    return {
        "bound_b": bound_b,
        "diss_b": diss_b,
        "c_b": c_b,
        "bound_a": bound_a,
        "diss_a": diss_a,
        "c_a": c_a,
        "share_b": share_b,
        "share_a": share_a,
        "c_art": c_art,
        "cap": cap,
        "dcdp": dcdp,
        "c_50": c_50,
        "gap": gap,
        "rise": rise,
        "p_art": p_art,
    }


def main():
    chain = golden_chain()
    for key, value in chain.items():
        print(f"{key} = {value}")

    c_b = content(100.0)
    c_a = content(40.0)
    c_art = 0.650 * c_b + 0.350 * c_a
    p_art = invert(c_art)
    naive = 0.650 * 100.0 + 0.350 * 40.0
    swapped = invert(0.350 * c_b + 0.650 * c_a)
    equal = invert(0.5 * (c_b + c_a))

    print(f"direct content arterial = {c_art:.6f}")
    print(f"direct invert = {p_art:.6f}")
    print(f"naive pressure average = {naive:.6f}")
    print(f"swapped shares = {swapped:.6f}")
    print(f"equal content mix = {equal:.6f}")

    answer = 59.0
    distractors = [79.0, 70.0, 61.0, 52.8, 48.1]
    assert chain["bound_b"] == 19.6377
    assert chain["diss_b"] == 0.310000
    assert chain["c_b"] == 19.9477
    assert chain["bound_a"] == 15.0549
    assert chain["diss_a"] == 0.124000
    assert chain["c_a"] == 15.1789
    assert chain["share_b"] == 12.9660
    assert chain["share_a"] == 5.31262
    assert chain["c_art"] == 18.2786
    assert chain["c_50"] == 17.2400
    assert chain["gap"] == 1.03860
    assert chain["rise"] == 8.97977
    assert chain["p_art"] == 58.9798
    assert f"{chain['p_art']:.3g}" == "59"
    assert abs(p_art - chain["p_art"]) < 0.01
    values = [answer] + distractors
    for i, a in enumerate(values):
        for b in values[i + 1 :]:
            gap = abs(a - b) / min(a, b)
            assert gap > 0.02, (a, b, gap)
        assert 10.0 <= a <= 99.9
    print("checks passed")


if __name__ == "__main__":
    main()
