"""Draw the Task 47 v2 multi-loop block diagram."""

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
            mutation_scale=13,
            lw=1.5,
            color="black",
            shrinkA=0,
            shrinkB=0,
        )
    )


def line(ax, xs, ys):
    ax.plot(xs, ys, color="black", lw=1.5, solid_capstyle="butt")


def block(ax, x, y, w, h, text):
    ax.add_patch(Rectangle((x, y), w, h, facecolor="white", edgecolor="black", lw=1.5))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=13)


def summer(ax, x, y, left_sign, other_sign, other="bottom"):
    ax.add_patch(Circle((x, y), 4.0, facecolor="white", edgecolor="black", lw=1.5))
    # Signs sit outside the circle, clear of the arrowheads and the border.
    ax.text(x - 6.3, y + 3.4, left_sign, ha="center", va="center", fontsize=13)
    if other == "bottom":
        ax.text(x + 5.6, y - 5.4, other_sign, ha="center", va="center", fontsize=13)
    else:
        ax.text(x + 5.6, y + 5.6, other_sign, ha="center", va="center", fontsize=13)


def main():
    fig = plt.figure(figsize=(14.2, 7.2), dpi=200, facecolor="white")
    ax = fig.add_axes([0.02, 0.04, 0.96, 0.90])
    ax.set_xlim(0, 168)
    ax.set_ylim(0, 86)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.text(84, 81, "Two-loop controller", ha="center", va="center", fontsize=15)

    y0 = 58

    # Reference.
    ax.text(5, y0, r"$2.40$", ha="center", va="center", fontsize=13)
    arrow(ax, 9, y0, 18, y0)

    summer(ax, 23, y0, r"$+$", r"$-$", other="top")
    arrow(ax, 27, y0, 36, y0)

    block(ax, 36, y0 - 5, 14, 10, r"$\dfrac{1}{s}$")
    arrow(ax, 50, y0, 58, y0)

    summer(ax, 63, y0, r"$+$", r"$-$")
    arrow(ax, 67, y0, 76, y0)

    block(ax, 76, y0 - 5, 14, 10, r"$3.00$")
    arrow(ax, 90, y0, 98, y0)

    # Tap for the outer loop, taken after the gain block and before the disturbance summer.
    ax.plot(94, y0, marker="o", ms=7, color="black", zorder=4)
    ax.text(97.2, y0 - 3.4, r"$u$", ha="left", va="top", fontsize=12)

    summer(ax, 103, y0, r"$+$", r"$+$")
    # Disturbance enters the top of the second summer.
    ax.text(103, 78, r"$0.800$", ha="center", va="center", fontsize=13)
    arrow(ax, 103, 75, 103, y0 + 4.0)

    arrow(ax, 107, y0, 116, y0)
    block(ax, 116, y0 - 5, 18, 10, r"$\dfrac{1}{s+2}$")
    arrow(ax, 134, y0, 152, y0)
    ax.text(143, y0 + 3.2, r"$y$", ha="center", va="bottom", fontsize=12)
    ax.plot(152, y0, marker="o", ms=6, color="black")

    # Outer feedback returns above the forward path, so it does not cross the inner loop.
    line(ax, [94, 94], [y0, 70])
    line(ax, [94, 23], [70, 70])
    arrow(ax, 23, 70, 23, y0 + 4.0)

    # Inner feedback: from y, down, left through the gain, and up into the second summer.
    line(ax, [146, 146], [y0, 24])
    line(ax, [146, 92], [24, 24])
    block(ax, 74, 19, 18, 10, r"$0.500$")
    line(ax, [74, 63], [24, 24])
    arrow(ax, 63, 24, 63, y0 - 4.0)

    fig.savefig(OUT, dpi=200)
    plt.close(fig)
    print(OUT)


if __name__ == "__main__":
    main()
