"""Draw the Task 47 v2 ramp channel."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Arc, FancyArrowPatch, Polygon

OUT = Path(__file__).resolve().parent / "task47v2_diagram.png"


def dim_h(ax, x0, x1, y, text):
    ax.plot([x0, x0], [y + 3.0, y], color="black", lw=0.7)
    ax.plot([x1, x1], [y + 3.0, y], color="black", lw=0.7)
    ax.annotate("", xy=(x1, y), xytext=(x0, y), arrowprops=dict(arrowstyle="<->", color="black", lw=1.0))
    ax.text((x0 + x1) / 2.0, y - 3.2, text, ha="center", va="top", fontsize=10)


def main():
    fig = plt.figure(figsize=(12.6, 6.4), dpi=200, facecolor="white")
    ax = fig.add_axes([0.04, 0.08, 0.92, 0.84])
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(-78, 310)
    ax.set_ylim(-48, 128)

    theta = 10.0
    import math
    tan_t = math.tan(math.radians(theta))
    ramp_run = 240.0
    ramp_rise = ramp_run * tan_t
    height = 80.0

    # Channel walls. The ramp starts at x = 0.
    ax.plot([-40, 0], [0, 0], color="black", lw=1.8)
    ax.plot([0, ramp_run], [0, ramp_rise], color="black", lw=1.8)
    ax.plot([ramp_run, 280], [ramp_rise, ramp_rise], color="black", lw=1.8)
    ax.plot([-40, 280], [height, height], color="black", lw=1.8)

    # Solid metal under the floor and ramp.
    floor = [(-40, -16), (0, -16), (0, 0), (-40, 0)]
    ramp = [(0, -16), (280, -16), (280, ramp_rise), (ramp_run, ramp_rise), (0, 0)]
    ax.add_patch(Polygon(floor, closed=True, facecolor="#d9d9d9", edgecolor="none"))
    ax.add_patch(Polygon(ramp, closed=True, facecolor="#d9d9d9", edgecolor="none"))
    ax.plot([-40, 0, ramp_run, 280], [0, 0, ramp_rise, ramp_rise], color="black", lw=1.8)
    ax.plot([-40, 280], [height, height], color="black", lw=1.8)
    ax.add_patch(Polygon([(-40, height), (280, height), (280, height + 12), (-40, height + 12)],
                         closed=True, facecolor="#d9d9d9", edgecolor="black", lw=1.2))

    # Flow arrow.
    ax.add_patch(FancyArrowPatch((-36, 58), (-14, 58), arrowstyle="-|>", mutation_scale=14, lw=1.3, color="black"))
    ax.text(-25, 62.5, "Flow", ha="center", va="bottom", fontsize=10)

    # Ramp angle.
    ax.plot([0, 28], [0, 0], color="black", lw=0.7)
    ax.add_patch(Arc((0, 0), 36, 36, angle=0, theta1=0, theta2=theta, lw=1.0, color="black"))
    ax.text(24, 5.2, r"$10.0^\circ$", ha="left", va="bottom", fontsize=10)

    # Channel height at the ramp corner.
    ax.annotate("", xy=(-18, height), xytext=(-18, 0), arrowprops=dict(arrowstyle="<->", color="black", lw=1.0))
    ax.plot([-22, -14], [0, 0], color="black", lw=0.7)
    ax.plot([-22, -14], [height, height], color="black", lw=0.7)
    ax.text(-24, 28, r"$80.0\ \mathrm{mm}$", ha="right", va="center", fontsize=10, rotation=90)

    # Station P on the upper wall, 180 mm downstream of the ramp corner.
    ax.plot([180, 180], [height, height - 6], color="black", lw=1.2)
    ax.plot(180, height, marker="o", ms=4.5, color="black")
    ax.text(180, height + 16, "P", ha="center", va="bottom", fontsize=12)

    # Horizontal distance from the ramp corner to station P.
    ax.plot([0, 0], [height, 108], color="black", lw=0.7)
    ax.plot([180, 180], [height, 108], color="black", lw=0.7)
    ax.annotate("", xy=(180, 104), xytext=(0, 104), arrowprops=dict(arrowstyle="<->", color="black", lw=1.0))
    ax.text(90, 107.5, r"$180\ \mathrm{mm}$", ha="center", va="bottom", fontsize=10)

    # Ramp run.
    dim_h(ax, 0, ramp_run, -28, r"$240\ \mathrm{mm}$")

    ax.text(120, 122, "Ramp in a straight channel", ha="center", va="center", fontsize=13)
    ax.text(120, -42, "Dimensions in mm", ha="center", va="center", fontsize=10)

    fig.savefig(OUT, dpi=200)
    plt.close(fig)
    print(OUT)


if __name__ == "__main__":
    main()
