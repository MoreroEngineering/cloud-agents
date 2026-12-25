"""Draw the Task 47 v2 stepped lead shield."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

OUT = Path(__file__).resolve().parent / "task47v2_diagram.png"


def dim_h(ax, x0, x1, y, text, tick_to):
    ax.plot([x0, x0], [tick_to, y], color="black", lw=0.7)
    ax.plot([x1, x1], [tick_to, y], color="black", lw=0.7)
    ax.annotate("", xy=(x1, y), xytext=(x0, y), arrowprops=dict(arrowstyle="<->", color="black", lw=1.0))
    ax.text((x0 + x1) / 2.0, y - 2.4, text, ha="center", va="top", fontsize=10)


def dim_v(ax, x, y0, y1, text, tick_to):
    ax.plot([tick_to, x], [y0, y0], color="black", lw=0.7)
    ax.plot([tick_to, x], [y1, y1], color="black", lw=0.7)
    ax.annotate("", xy=(x, y1), xytext=(x, y0), arrowprops=dict(arrowstyle="<->", color="black", lw=1.0))
    ax.text(x + 1.6, (y0 + y1) / 2.0, text, ha="left", va="center", fontsize=10, rotation=90)


def main():
    fig = plt.figure(figsize=(12.4, 7.4), dpi=200, facecolor="white")
    ax = fig.add_axes([0.04, 0.06, 0.92, 0.86])
    ax.set_xlim(-18, 188)
    ax.set_ylim(-28, 78)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.text(84, 72, "Stepped lead shield", ha="center", va="center", fontsize=15)
    ax.text(84, 66.5, "Dimensions in mm", ha="center", va="center", fontsize=10)

    # Lead: lower lip and upper block.
    lead = dict(facecolor="#d0d0d0", edgecolor="black", lw=1.2, hatch="////")
    ax.add_patch(Rectangle((40, 0), 60, 18, **lead))
    ax.add_patch(Rectangle((70, 18), 30, 32, **lead))

    # Source and detector.
    ax.add_patch(Circle((0, 6), 1.6, facecolor="black", edgecolor="black"))
    ax.text(0, 10.5, "Source", ha="center", va="bottom", fontsize=10)
    ax.add_patch(Circle((150, 42), 1.6, facecolor="white", edgecolor="black", lw=1.2))
    ax.text(150, 46.5, "Detector", ha="center", va="bottom", fontsize=10)

    # Base line.
    ax.plot([-8, 168], [0, 0], color="black", lw=0.8)

    # Dimensions, each tied to its own feature.
    dim_h(ax, 0, 40, 58, r"$40.0$", 6)
    dim_h(ax, 0, 150, -10, r"$150$", 0)
    dim_h(ax, 40, 100, -20, r"$60.0$", 0)
    dim_h(ax, 40, 70, 56, r"$30.0$", 50)

    dim_v(ax, -10, 0, 6, r"$6.00$", 0)
    dim_v(ax, 162, 0, 42, r"$42.0$", 150)
    dim_v(ax, 112, 0, 18, r"$18.0$", 100)
    dim_v(ax, 112, 18, 50, r"$32.0$", 100)

    ax.text(58, 8, "Lead", ha="center", va="center", fontsize=10)
    ax.text(85, 34, "Lead", ha="center", va="center", fontsize=10)

    fig.savefig(OUT, dpi=220, facecolor="white")
    plt.close(fig)
    print(OUT)


if __name__ == "__main__":
    main()
