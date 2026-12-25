"""Draw the extending dead-time pulse train used for Task 47 v2."""

from pathlib import Path

import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent


def main():
    fig, ax = plt.subplots(figsize=(11.6, 6.2), dpi=200)
    fig.patch.set_facecolor("white")
    ax.set_xlim(0, 12.4)
    ax.set_ylim(0, 6.6)
    ax.axis("off")
    pulses = [1.3, 2.5, 4.0, 5.6, 6.5, 8.1, 9.6, 10.4]
    for x in pulses:
        ax.plot([x, x], [2.15, 4.15], color="black", lw=2.4)
    tau = 1.7

    def bracket(x0, y, label_above=True):
        ax.plot([x0, x0], [y - 0.12, y + 0.12], color="black", lw=1.2)
        ax.plot([x0 + tau, x0 + tau], [y - 0.12, y + 0.12], color="black", lw=1.2)
        ax.annotate(
            "",
            xy=(x0 + tau, y),
            xytext=(x0, y),
            arrowprops=dict(arrowstyle="<->", lw=1.2),
        )
        ax.text(
            x0 + tau / 2,
            y + (0.28 if label_above else -0.38),
            r"$\tau$",
            ha="center",
            fontsize=13,
        )

    bracket(1.3, 1.55, label_above=False)
    bracket(2.5, 4.7, label_above=True)
    ax.plot([2.5, 2.5], [1.55, 2.15], color="black", lw=0.8, ls=":")
    ax.text(0.35, 5.85, r"observed rate $m = 5000\ \mathrm{s}^{-1}$", fontsize=13)
    ax.text(6.8, 5.85, r"dead time $\tau = 40.0\ \mu\mathrm{s}$", fontsize=13)
    ax.set_title("Detector pulse train", fontsize=16)
    ax.annotate(
        "",
        xy=(11.6, 0.7),
        xytext=(0.6, 0.7),
        arrowprops=dict(arrowstyle="-|>", lw=1.1),
    )
    ax.text(11.7, 0.7, "time", va="center", fontsize=12)
    fig.tight_layout()
    fig.savefig(OUT / "task47v2_diagram_v15.png", dpi=200, facecolor="white")
    fig.savefig(OUT / "task47v2_diagram.png", dpi=200, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
