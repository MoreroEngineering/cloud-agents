"""Draw the Task 47 v2 aircraft flight-path and thrust-line figure."""

import math
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Polygon

OUT = Path(__file__).resolve().parent / "task47v2_diagram.png"


def main():
    fig = plt.figure(figsize=(12.2, 7.6), dpi=200, facecolor="white")
    ax = fig.add_axes([0.03, 0.05, 0.94, 0.88])
    ax.set_xlim(-6, 130)
    ax.set_ylim(-16, 86)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.text(62, 80, "Aircraft in steady flight", ha="center", va="center", fontsize=15)

    origin = (16.0, 14.0)
    gamma = 8.0
    alpha = 5.0
    cant = 7.0
    path = math.radians(gamma)
    body = math.radians(gamma + alpha)
    thrust = math.radians(gamma + alpha + cant)

    ax.plot([origin[0], 122], [origin[1], origin[1]], color="black", lw=1.1)
    ax.text(122, origin[1] - 3.4, "Horizontal", ha="right", va="top", fontsize=11)

    ax.plot(
        [origin[0], origin[0] + 104 * math.cos(path)],
        [origin[1], origin[1] + 104 * math.sin(path)],
        color="black",
        lw=1.1,
        ls=(0, (5, 2)),
    )
    ax.text(origin[0] + 96 * math.cos(path) + 1, origin[1] + 96 * math.sin(path) + 2.4, "Flight path", fontsize=11)

    # 8 degree arc at the origin, label above the horizontal.
    ax.add_patch(Arc(origin, 36, 36, angle=0, theta1=0, theta2=gamma, lw=1.1, color="black"))
    ax.text(origin[0] + 20, origin[1] + 3.6, r"$8.00^\circ$", fontsize=11)

    # Fuselage
    fx, fy = math.cos(body), math.sin(body)
    nx, ny = -fy, fx
    tail = (origin[0] + 28 * fx, origin[1] + 28 * fy)
    nose = (origin[0] + 78 * fx, origin[1] + 78 * fy)
    fuselage = [
        (tail[0] + 2.6 * nx, tail[1] + 2.6 * ny),
        (nose[0] + 1.6 * nx, nose[1] + 1.6 * ny),
        (nose[0] - 1.6 * nx, nose[1] - 1.6 * ny),
        (tail[0] - 2.6 * nx, tail[1] - 2.6 * ny),
    ]
    ax.add_patch(Polygon(fuselage, closed=True, facecolor="white", edgecolor="black", lw=1.3))
    wing = (origin[0] + 52 * fx, origin[1] + 52 * fy)
    ax.plot([wing[0] - 9 * nx, wing[0] + 9 * nx], [wing[1] - 9 * ny, wing[1] + 9 * ny], color="black", lw=2.2)
    ax.text(wing[0] + 2, wing[1] + 12, "Aircraft", ha="center", fontsize=11)

    # 5 degree arc where the fuselage line leaves the flight path, placed ahead of the origin.
    mark = (origin[0] + 40 * math.cos(path), origin[1] + 40 * math.sin(path))
    ax.plot([mark[0], mark[0] + 26 * math.cos(body)], [mark[1], mark[1] + 26 * math.sin(body)], color="black", lw=0.8, ls=(0, (3, 2)))
    ax.add_patch(Arc(mark, 28, 28, angle=0, theta1=gamma, theta2=gamma + alpha, lw=1.1, color="black"))
    ax.text(mark[0] + 18, mark[1] + 14.5, r"$5.00^\circ$", fontsize=11)

    # Thrust arrow from the tail, forward along the thrust line.
    tx, ty = math.cos(thrust), math.sin(thrust)
    ax.annotate(
        "",
        xy=(tail[0] + 20 * tx, tail[1] + 20 * ty),
        xytext=(tail[0], tail[1]),
        arrowprops=dict(arrowstyle="->", color="black", lw=1.5),
    )
    ax.text(tail[0] + 24 * tx + 2, tail[1] + 24 * ty + 1.5, "Thrust", ha="left", va="bottom", fontsize=11)

    # 7 degree arc at the tail, between fuselage and thrust.
    ax.plot([tail[0], tail[0] + 24 * fx], [tail[1], tail[1] + 24 * fy], color="black", lw=0.8, ls=(0, (3, 2)))
    ax.add_patch(Arc(tail, 22, 22, angle=0, theta1=gamma + alpha, theta2=gamma + alpha + cant, lw=1.1, color="black"))
    ax.text(tail[0] - 2, tail[1] + 16.5, r"$7.00^\circ$", fontsize=11)

    fig.savefig(OUT, dpi=220, facecolor="white")
    plt.close(fig)
    print(OUT)


if __name__ == "__main__":
    main()
