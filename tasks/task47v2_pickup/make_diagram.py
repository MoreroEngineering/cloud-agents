"""Draw the Task 47 v2 slanted-bore shield figure."""

import math
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Polygon, Rectangle

OUT = Path(__file__).resolve().parent / "task47v2_diagram.png"

T = 160.0
ANGLE = 40.0
RADIUS = 12.0
SRC_Y = 8.0


def main():
    fig = plt.figure(figsize=(12.6, 8.4), dpi=200, facecolor="white")
    ax = fig.add_axes([0.03, 0.04, 0.94, 0.90])
    ax.set_xlim(-78, 268)
    ax.set_ylim(-62, 214)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.text(88, 202, "Slanted bore in a shield wall", ha="center", va="center", fontsize=15)
    ax.text(88, 192, "Dimensions in mm", ha="center", va="center", fontsize=11)

    ang = math.radians(ANGLE)
    ux, uy = math.cos(ang), math.sin(ang)
    nx, ny = -uy, ux

    y_bot, y_top = -32.0, 172.0
    ax.add_patch(
        Rectangle((0.0, y_bot), T, y_top - y_bot, facecolor="#f3f3f3", edgecolor="black", lw=1.4, hatch="////")
    )

    def axis_point(x):
        s = x / ux
        return (x, SRC_Y + s * uy)

    def wall_point(x, sign):
        ax_, ay_ = axis_point(x)
        # Move from the axis to the bore wall along the wall normal, staying at this face x.
        # The bore wall is offset from the axis by RADIUS along n.
        # Intersect that offset line with the vertical face x = const.
        # Offset line: axis_point + t * (ux, uy), plus RADIUS * n.
        # At face x: solve.
        # Simpler: the cut on a vertical face is the axis intercept shifted in y by RADIUS / cos(angle)? 
        # Distance along the face from the axis intercept to the bore edge is RADIUS / cos(angle).
        shift = sign * RADIUS / math.cos(ang)
        return (x, ay_ + shift)

    bore = [
        wall_point(0.0, 1),
        wall_point(T, 1),
        wall_point(T, -1),
        wall_point(0.0, -1),
    ]
    ax.add_patch(Polygon(bore, closed=True, facecolor="white", edgecolor="black", lw=1.3))

    # Axis and face normal, both carried left of the inner face so the angle sits in clear space.
    ax.plot([-46, 28], [SRC_Y, SRC_Y], color="black", lw=0.8, ls=(0, (4, 2)))
    ax.plot([-46 * ux, (T / ux + 8) * ux], [SRC_Y - 46 * uy, SRC_Y + (T / ux + 8) * uy], color="black", lw=0.8, ls=(0, (4, 2)))
    ax.plot(0.0, SRC_Y, "ko", ms=5.5)
    ax.text(-8, SRC_Y - 10, "Source", ha="right", va="top", fontsize=11)

    arc = Arc((0.0, SRC_Y), 36, 36, angle=0, theta1=0, theta2=ANGLE, lw=1.1, color="black")
    ax.add_patch(arc)
    ax.text(-40, SRC_Y + 16, r"$40.0^\circ$", ha="center", va="bottom", fontsize=12)

    ax.text(0, y_top + 5, "Inner face", ha="center", va="bottom", fontsize=11)
    ax.text(T, y_top + 5, "Outer face", ha="center", va="bottom", fontsize=11)
    ax.text(72, 62, "Bore", ha="center", va="center", fontsize=11)

    # Diameter outside the outer face, perpendicular to the bore axis.
    end = axis_point(T)
    tip = (end[0] + 22 * ux, end[1] + 22 * uy)
    d0 = (tip[0] + RADIUS * nx, tip[1] + RADIUS * ny)
    d1 = (tip[0] - RADIUS * nx, tip[1] - RADIUS * ny)
    outer_hi = wall_point(T, 1)
    outer_lo = wall_point(T, -1)
    ax.plot([outer_hi[0], d0[0]], [outer_hi[1], d0[1]], color="black", lw=0.7)
    ax.plot([outer_lo[0], d1[0]], [outer_lo[1], d1[1]], color="black", lw=0.7)
    ax.annotate("", xy=d1, xytext=d0, arrowprops=dict(arrowstyle="<->", color="black", lw=1.1))
    ax.text(tip[0] + 10, tip[1] + 8, r"$24.0$", ha="left", va="bottom", fontsize=12)

    # Wall thickness.
    ax.plot([0, 0], [y_bot, -46], color="black", lw=0.7)
    ax.plot([T, T], [y_bot, -46], color="black", lw=0.7)
    ax.annotate("", xy=(T, -46), xytext=(0, -46), arrowprops=dict(arrowstyle="<->", color="black", lw=1.1))
    ax.plot([0, 0], [-48.2, -43.8], color="black", lw=1.0)
    ax.plot([T, T], [-48.2, -43.8], color="black", lw=1.0)
    ax.text(T / 2, -52, r"$160.0$", ha="center", va="top", fontsize=12)

    fig.savefig(OUT, dpi=220, facecolor="white")
    plt.close(fig)
    print(OUT)


if __name__ == "__main__":
    main()
