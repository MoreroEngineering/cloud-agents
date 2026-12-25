"""Draw the Task 47 v2 Evans polarization diagram."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent / "task47v2_diagram.png"


def main():
    fig = plt.figure(figsize=(10.6, 7.4), dpi=200, facecolor="white")
    ax = fig.add_axes([0.12, 0.12, 0.80, 0.78])

    # Intersection of the equal-area current-density curves.
    log_i0 = -5.0
    e0 = -0.400
    ba = 0.060
    bc = 0.120

    log_i = np.linspace(-6.6, -3.4, 200)
    e_an = e0 + ba * (log_i - log_i0)
    e_ca = e0 - bc * (log_i - log_i0)

    ax.plot(log_i, e_an, color="black", lw=1.8)
    ax.plot(log_i, e_ca, color="black", lw=1.8)
    ax.plot([log_i0], [e0], "ko", ms=6)

    ax.set_xlim(-6.8, -3.2)
    ax.set_ylim(-0.78, -0.08)
    ax.set_xlabel(r"$\log_{10}(i\,/\,\mathrm{A\,cm^{-2}})$", fontsize=12)
    ax.set_ylabel(r"$E$ vs SHE, V", fontsize=12)
    ax.set_xticks([-6.5, -6.0, -5.5, -5.0, -4.5, -4.0, -3.5])
    ax.set_yticks([-0.7, -0.6, -0.5, -0.4, -0.3, -0.2, -0.1])
    ax.tick_params(labelsize=10)
    ax.grid(False)

    ax.text(-4.05, -0.26, "Anodic", fontsize=12)
    ax.text(-4.05, -0.62, "Cathodic", fontsize=12)
    ax.text(-6.65, -0.14, r"$b_a = 0.0600$ V", fontsize=11)
    ax.text(-6.65, -0.74, r"$b_c = 0.120$ V", fontsize=11)
    ax.annotate(
        "Intersection\n" + r"$i = 1.00 \times 10^{-5}$" + "\n" + r"$E = -0.400$",
        xy=(log_i0, e0),
        xytext=(-6.35, -0.34),
        fontsize=10,
        arrowprops=dict(arrowstyle="->", color="black", lw=1.0),
        va="center",
    )

    fig.savefig(OUT, dpi=220, facecolor="white")
    plt.close(fig)
    print(OUT)


if __name__ == "__main__":
    main()
