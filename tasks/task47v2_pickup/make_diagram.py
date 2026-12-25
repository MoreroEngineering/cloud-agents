"""Draw the Task 47 v2 sampled-loop block diagram."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

OUT = Path(__file__).resolve().parent / "task47v2_diagram.png"


def block(ax, x, y, w, h, text):
    ax.add_patch(Rectangle((x, y), w, h, facecolor="white", edgecolor="black", lw=1.3))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=11)


def arrow(ax, x0, y0, x1, y1):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="->", color="black", lw=1.2))


def main():
    fig = plt.figure(figsize=(12.8, 6.4), dpi=200, facecolor="white")
    ax = fig.add_axes([0.03, 0.06, 0.94, 0.86])
    ax.set_xlim(0, 160)
    ax.set_ylim(0, 78)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.text(80, 72, "Sampled loop with a feedback delay", ha="center", va="center", fontsize=15)

    # Forward path
    ax.text(6, 48, r"$r$", ha="center", va="center", fontsize=13)
    arrow(ax, 9, 48, 18, 48)

    ax.add_patch(Circle((22, 48), 4.0, facecolor="white", edgecolor="black", lw=1.3))
    ax.text(20.2, 49.6, r"$+$", ha="center", va="center", fontsize=11)
    ax.text(23.6, 45.6, r"$-$", ha="center", va="center", fontsize=11)

    arrow(ax, 26, 48, 34, 48)
    block(ax, 34, 43, 16, 10, "Sampler")
    ax.text(42, 40.2, r"$T = 0.200\ \mathrm{s}$", ha="center", va="top", fontsize=10)

    arrow(ax, 50, 48, 58, 48)
    block(ax, 58, 43, 14, 10, "ZOH")

    arrow(ax, 72, 48, 80, 48)
    block(ax, 80, 43, 16, 10, r"$K = 1.50$")

    arrow(ax, 96, 48, 104, 48)
    block(ax, 104, 43, 16, 10, r"$1/s$")

    arrow(ax, 120, 48, 136, 48)
    ax.text(140, 48, r"$y$", ha="center", va="center", fontsize=13)

    # Feedback path with delay
    ax.plot([128, 128], [48, 22], color="black", lw=1.2)
    arrow(ax, 128, 22, 112, 22)
    block(ax, 88, 17, 24, 10, r"$z^{-1}$")
    ax.plot([88, 22], [22, 22], color="black", lw=1.2)
    arrow(ax, 22, 22, 22, 44)

    ax.text(80, 8, "The delay holds the previous sample of y.", ha="center", va="center", fontsize=10)

    fig.savefig(OUT, dpi=220, facecolor="white")
    plt.close(fig)
    print(OUT)


if __name__ == "__main__":
    main()
