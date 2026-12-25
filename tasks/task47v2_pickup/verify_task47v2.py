"""Reproduce the heated-tube temperature rise and the main wrong flow splits."""

from decimal import Decimal, ROUND_HALF_UP

P = 800.000  # W
RHO = 998.000  # kg/m^3
CP = 4180.00  # J/(kg K)
VT = 1.70000e-4  # m^3/s


def round6(x):
    d = Decimal(repr(float(x)))
    if d == 0:
        return 0.0
    quant = Decimal(10) ** (d.adjusted() - 5)
    return float(d.quantize(quant, rounding=ROUND_HALF_UP))


def three_sig(x):
    return float(f"{x:.3g}")


def rise(volume_flow):
    return P / (RHO * volume_flow * CP)


def golden_chain():
    ratio = round6((0.0120000 / 0.00600000) ** 4)
    frac = round6(ratio / (ratio + 1.0))
    qa = round6(VT * frac)
    mass = round6(RHO * qa)
    mcp = round6(mass * CP)
    dt = round6(P / mcp)
    return {"ratio": ratio, "frac": frac, "qa": qa, "mass": mass, "mcp": mcp, "dt": dt}


def main():
    ratio = (12.0 / 6.00) ** 4
    qa = VT * ratio / (ratio + 1.0)
    true = rise(qa)
    chain = golden_chain()
    print(f"QA/QB = {ratio:.6f}")
    print(f"QA = {qa:.6e} m^3/s")
    print(f"rise = {true:.6f} K")
    print("golden chain", chain)
    print(f"answer = {true:.6f} -> {three_sig(true)}")

    traps = {
        "all flow in heated tube": rise(VT),
        "split by diameter": rise(VT * 12.0 / (12.0 + 6.00)),
        "split by area": rise(VT * 4.0 / 5.0),
        "split by diameter cubed": rise(VT * 8.0 / 9.0),
        "equal split": rise(VT / 2.0),
    }
    for name, value in traps.items():
        print(f"{name}: {value:.6f} -> {three_sig(value)}")

    assert abs(qa - 1.60e-4) < 1e-12
    assert three_sig(true) == 1.20
    assert three_sig(chain["dt"]) == 1.20
    assert three_sig(traps["split by area"]) == 1.41
    print("ok")


if __name__ == "__main__":
    main()
