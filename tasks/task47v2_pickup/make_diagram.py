"""Draw the Task 47 v2 source-and-detector figure."""

import math
from pathlib import Path

import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent / "task47v2_diagram.png"


def dim_h(ax, x0, x1, y, text, text_dy=-4.5):
    ax.annotate(
        "",
        xy=(x1, y),
        xytext=(x0, y),
        arrowprops=dict(arrowstyle="<->", color="black", lw=1.1),
    )
    ax.plot([x0, x0], [y - 1.8, y + 1.8], color="black", lw=1.0)
    ax.plot([x1, x1], [y - 1.8, y + 1.8], color="black", lw=1.0)
    ax.text((x0 + x1) / 2.0, y + text_dy, text, ha="center", va="top", fontsize=11)


def dim_v(ax, x, y0, y1, text, text_dx=2.4):
    ax.annotate(
        "",
        xy=(x, y1),
        xytext=(x, y0),
        arrowprops=dict(arrowstyle="<->", color="black", lw=1.1),
    )
    ax.plot([x - 1.8, x + 1.8], [y0, y0], color="black", lw=1.0)
    ax.plot([x - 1.8, x + 1.8], [y1, y1], color="black", lw=1.0)
    ax.text(x + text_dx, (y0 + y1) / 2.0, text, ha="left", va="center", fontsize=11, rotation=90)


def main():
    fig = plt.figure(figsize=(11.2, 7.2), dpi=200, facecolor="white")
    ax = fig.add_axes([0.04, 0.05, 0.92, 0.88])
    ax.set_xlim(-28, 128)
    ax.set_ylim(-38, 118)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.text(48, 110, "Source and detector", ha="center", va="center", fontsize=15)
    ax.text(48, 103.5, "Dimensions in mm", ha="center", va="center", fontsize=10)

    sx, sy = 0.0, 0.0
    dx, dy = 60.0, 80.0
    los = math.atan2(dy - sy, dx - sx)
    # Face normal is 35 deg from the line of sight, toward the horizontal.
    normal = los - math.radians(35.0)
    face = normal + math.pi / 2.0

    ax.plot([sx, dx], [sy, dy], color="black", lw=0.8, ls=(0, (4, 2)))
    ax.plot(sx, sy, "ko", ms=6)
    ax.text(sx - 3, sy - 5, "Source", ha="right", va="top", fontsize=11)

    # Detector drawn edge-on: length is the diameter, thickness is small.
    half = 5.0
    thick = 2.4
    cx, cy = math.cos(face), math.sin(face)
    nx, ny = math.cos(normal), math.sin(normal)
    corners = []
    for s, t in ((-half, -thick / 2), (half, -thick / 2), (half, thick / 2), (-half, thick / 2)):
        corners.append((dx + s * cx + t * nx, dy + s * cy + t * ny))
    ax.add_patch(plt.Polygon(corners, closed=True, facecolor="white", edgecolor="black", lw=1.3))
    # Front face is the side toward the source.
    front = []
    for s in (-half, half):
        front.append((dx + s * cx - (thick / 2) * nx, dy + s * cy - (thick / 2) * ny))
    ax.plot([front[0][0], front[1][0]], [front[0][1], front[1][1]], color="black", lw=2.0)
    ax.plot(dx, dy, "ko", ms=3)
    ax.text(dx - 14, dy + 10, "Detector", ha="right", va="bottom", fontsize=11)
    ax.text(dx - 14, dy + 5.5, "Front face", ha="right", va="bottom", fontsize=9)

    # Face normal, short.
    ax.annotate(
        "",
        xy=(dx + 20 * nx, dy + 20 * ny),
        xytext=(dx, dy),
        arrowprops=dict(arrowstyle="->", color="black", lw=1.0),
    )
    ax.text(dx + 22 * nx, dy + 22 * ny - 1.5, "Normal", ha="left", va="top", fontsize=9)

    # Angle arc between the line of sight and the normal.
    arc_r = 22.0
    a0 = math.degrees(normal)
    a1 = math.degrees(los)
    arc = plt.matplotlib.patches.Arc(
        (dx, dy), 2 * arc_r, 2 * arc_r, angle=0, theta1=a0, theta2=a1, lw=1.0, color="black"
    )
    ax.add_patch(arc)
    amid = math.radians((a0 + a1) / 2.0)
    ax.text(dx + 30 * math.cos(amid), dy + 30 * math.sin(amid), r"$35.0^\circ$", ha="left", va="center", fontsize=11)

    # Diameter dimension, offset along the normal, on the back side.
    d0 = (dx - half * cx + 9 * nx, dy - half * cy + 9 * ny)
    d1 = (dx + half * cx + 9 * nx, dy + half * cy + 9 * ny)
    ax.annotate("", xy=d1, xytext=d0, arrowprops=dict(arrowstyle="<->", color="black", lw=1.0))
    ax.text(d1[0] + 2.5, d1[1] - 3.5, r"$10.0$", ha="left", va="top", fontsize=11)

    # Horizontal and vertical offsets.
    ax.plot([sx, sx], [sy, -16], color="black", lw=0.6)
    ax.plot([dx, dx], [dy, -16], color="black", lw=0.6)
    dim_h(ax, sx, dx, -16, r"$60.0$")

    ax.plot([dx, 92], [sy, sy], color="black", lw=0.6)
    ax.plot([dx, 92], [dy, dy], color="black", lw=0.6)
    dim_v(ax, 92, sy, dy, r"$80.0$")

    # Ground line under the source, so the vertical rise is clear.
    ax.plot([sx - 8, 92], [sy, sy], color="black", lw=0.6, ls=(0, (2, 2)))

    fig.savefig(OUT, dpi=220, facecolor="white")
    plt.close(fig)
    print(OUT)


if __name__ == "__main__":
    main()
