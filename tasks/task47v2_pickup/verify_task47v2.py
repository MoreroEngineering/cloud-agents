"""Reproduce the primary-alpha fraction and the main wrong lever reads."""


def three_sig(x):
    return float(f"{x:.3g}")


def main():
    c0 = 35.0
    c_alpha = 20.0
    c_eut = 60.0
    c_beta = 90.0

    liquid_at_eutectic = (c0 - c_alpha) / (c_eut - c_alpha)
    primary_alpha = (c_eut - c0) / (c_eut - c_alpha)
    total_alpha = (c_beta - c0) / (c_beta - c_alpha)
    total_beta = (c0 - c_alpha) / (c_beta - c_alpha)

    print(f"liquid at eutectic = {liquid_at_eutectic:.6f}")
    print(f"primary alpha = {primary_alpha:.6f} -> {three_sig(primary_alpha)}")
    print(f"total alpha = {total_alpha:.6f} -> {three_sig(total_alpha)}")
    print(f"total beta = {total_beta:.6f} -> {three_sig(total_beta)}")

    assert abs(primary_alpha - 0.625) < 1e-12
    assert three_sig(primary_alpha) == 0.625
    assert three_sig(total_alpha) == 0.786
    print("ok")


if __name__ == "__main__":
    main()
