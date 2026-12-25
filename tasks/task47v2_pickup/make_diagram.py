"""Draw the Task 47 v2 feedback loop."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

OUT = Path(__file__).resolve().parent / "task47v2_diagram.png"


def arrow(ax, x0, y0, x1, y1):
    ax.add_patch(
        FancyArrowPatch(
            (x0, y0),
            (x1, y1),
            arrowstyle="-|>",
            mutation_scale=14,
            lw=1.4,
            color="black",
        )
    )


def block(ax, x, y, w, h, text):
    ax.add_patch(Rectangle((x, y), w, h, facecolor="white", edgecolor="black", lw=1.4))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=13)


def main():
    fig = plt.figure(figsize=(12.2, 6.4), dpi=200, facecolor="white")
    ax = fig.add_axes([0.03, 0.06, 0.94, 0.86])
    ax.set_xlim(0, 120)
    ax.set_ylim(0, 64)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.text(60, 60, "Feedback loop", ha="center", va="center", fontsize=15)

    # Reference.
    ax.text(6, 42, r"$1.50$", ha="center", va="center", fontsize=13)
    arrow(ax, 10, 42, 22, 42)
    ax.text(16, 44.6, r"$r$", ha="center", va="bottom", fontsize=12)

    # Summing junction. Both inputs are marked plus.
    ax.add_patch(Circle((28, 42), 5.2, facecolor="white", edgecolor="black", lw=1.4))
    ax.text(24.2, 44.6, r"$+$", ha="center", va="center", fontsize=14)
    ax.text(28, 35.6, r"$+$", ha="center", va="center", fontsize=14)

    arrow(ax, 33.2, 42, 44, 42)
    ax.text(38.5, 44.6, r"$e$", ha="center", va="bottom", fontsize=12)

    block(ax, 44, 36.5, 16, 11, r"$\dfrac{1}{s}$")
    arrow(ax, 60, 42, 72, 42)
    ax.text(66, 44.6, r"$x$", ha="center", va="bottom", fontsize=12)

    block(ax, 72, 36.5, 16, 11, r"$2.00$")
    arrow(ax, 88, 42, 108, 42)
    ax.text(98, 44.6, r"$y$", ha="center", va="bottom", fontsize=12)
    ax.plot(108, 42, marker="o", ms=4, color="black")

    # Feedback path.
    ax.plot([100, 100], [42, 16], color="black", lw=1.4)
    arrow(ax, 100, 16, 78, 16)
    block(ax, 58, 10.5, 20, 11, r"$-0.500$")
    arrow(ax, 58, 16, 28, 16)
    arrow(ax, 28, 16, 28, 36.8)

    fig.savefig(OUT, dpi=200)
    plt.close(fig)
    print(OUT)


if __name__ == "__main__":
    main()
