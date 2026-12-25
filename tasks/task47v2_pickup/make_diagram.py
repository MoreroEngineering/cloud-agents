"""Draw the Task 47 v2 heated-tube and bypass figure."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

OUT = Path(__file__).resolve().parent / "task47v2_diagram.png"


def dim_h(ax, x0, x1, y, text):
    ax.annotate("", xy=(x1, y), xytext=(x0, y), arrowprops=dict(arrowstyle="<->", color="black", lw=1.1))
    ax.plot([x0, x0], [y - 1.6, y + 1.6], color="black", lw=1.0)
    ax.plot([x1, x1], [y - 1.6, y + 1.6], color="black", lw=1.0)
    ax.text((x0 + x1) / 2.0, y - 3.2, text, ha="center", va="top", fontsize=12)


def main():
    fig = plt.figure(figsize=(11.6, 7.6), dpi=200, facecolor="white")
    ax = fig.add_axes([0.04, 0.05, 0.92, 0.88])
    ax.set_xlim(-10, 150)
    ax.set_ylim(-28, 118)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.text(70, 110, "Heated tube and bypass tube", ha="center", va="center", fontsize=15)
    ax.text(70, 103, "Dimensions in mm", ha="center", va="center", fontsize=11)

    # Headers
    ax.add_patch(FancyBboxPatch((18, 78), 104, 12, boxstyle="square,pad=0", facecolor="#f7f7f7", edgecolor="black", lw=1.3))
    ax.add_patch(FancyBboxPatch((18, 8), 104, 12, boxstyle="square,pad=0", facecolor="#f7f7f7", edgecolor="black", lw=1.3))
    ax.text(70, 84, "Outlet header", ha="center", va="center", fontsize=11)
    ax.text(70, 14, "Inlet header", ha="center", va="center", fontsize=11)

    # Heated tube, inside diameter 12
    ax.add_patch(Rectangle((40, 20), 12, 58, facecolor="white", edgecolor="black", lw=1.3))
    ax.add_patch(Rectangle((38.2, 34), 15.6, 30, facecolor="#f4d6d6", edgecolor="black", lw=1.1))
    ax.text(46, 49, "Heater", ha="center", va="center", fontsize=10)
    ax.text(28, 49, "Heated tube", ha="right", va="center", fontsize=11)

    # Bypass tube, inside diameter 6
    ax.add_patch(Rectangle((92, 20), 6, 58, facecolor="white", edgecolor="black", lw=1.3))
    ax.text(104, 49, "Bypass tube", ha="left", va="center", fontsize=11)

    # Flow arrows in the headers
    ax.annotate("", xy=(30, 14), xytext=(22, 14), arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
    ax.text(22, 4.5, "Inlet", ha="left", va="top", fontsize=11)
    ax.annotate("", xy=(118, 84), xytext=(110, 84), arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
    ax.text(118, 93, "Outlet", ha="right", va="bottom", fontsize=11)

    # Diameter dimensions under each tube, clear of the headers
    ax.plot([40, 40], [20, -8], color="black", lw=0.7)
    ax.plot([52, 52], [20, -8], color="black", lw=0.7)
    dim_h(ax, 40, 52, -8, r"$12.0$")

    ax.plot([92, 92], [20, -8], color="black", lw=0.7)
    ax.plot([98, 98], [20, -8], color="black", lw=0.7)
    dim_h(ax, 92, 98, -8, r"$6.00$")

    fig.savefig(OUT, dpi=220, facecolor="white")
    plt.close(fig)
    print(OUT)


if __name__ == "__main__":
    main()
