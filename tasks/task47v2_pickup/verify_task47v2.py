"""Reproduce the sampled-loop output and the main wrong traces."""

import math


def three_sig(x):
    return float(f"{x:.3g}")


def trace(delay, steps=4, T=0.200, K=1.50):
    y = 0.0
    delayed = 0.0
    history = []
    for _ in range(steps):
        feedback = delayed if delay else y
        u = K * (1.0 - feedback)
        y = y + T * u
        history.append(y)
        delayed = history[-2] if len(history) > 1 else 0.0
        if delay:
            delayed = history[-2] if len(history) >= 2 else 0.0
    return history


def main():
    delayed = trace(True)
    plain = trace(False)
    continuous = 1.0 - math.exp(-1.50 * 0.800)
    print("delay", delayed)
    print("no delay", plain)
    print("continuous", continuous)
    assert abs(delayed[-1] - 0.930) < 1e-12
    assert three_sig(delayed[-1]) == 0.930
    assert three_sig(plain[-1]) == 0.760
    print("ok")


if __name__ == "__main__":
    main()
