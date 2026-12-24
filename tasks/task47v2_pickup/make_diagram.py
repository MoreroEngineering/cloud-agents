"""Draw the Task 47 v2 calibration-fixture figure."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

OUT = Path(__file__).resolve().parent / "task47v2_diagram.png"

# Geometry in millimetres, drawn to scale in the side view.
DISK_D = 40.0
DISK_R = 20.0
STANDOFF = 20.0
DISK_T = 3.0


def dim_h(ax, x0, x1, y, text, text_dy=2.4):
    ax.annotate(
        "",
        xy=(x1, y),
        xytext=(x0, y),
        arrowprops=dict(arrowstyle="<->", color="black", lw=1.1),
    )
    ax.plot([x0, x0], [y - 1.6, y + 1.6], color="black", lw=1.0)
    ax.plot([x1, x1], [y - 1.6, y + 1.6], color="black", lw=1.0)
    va = "top" if text_dy < 0 else "bottom"
    ax.text((x0 + x1) / 2.0, y + text_dy, text, ha="center", va=va, fontsize=11)


def dim_v(ax, x, y0, y1, text, text_dx=2.6):
    ax.annotate(
        "",
        xy=(x, y1),
        xytext=(x, y0),
        arrowprops=dict(arrowstyle="<->", color="black", lw=1.1),
    )
    ax.plot([x - 1.6, x + 1.6], [y0, y0], color="black", lw=1.0)
    ax.plot([x - 1.6, x + 1.6], [y1, y1], color="black", lw=1.0)
    ax.text(x + text_dx, (y0 + y1) / 2.0, text, ha="left", va="center", fontsize=11, rotation=90)


def main():
    fig = plt.figure(figsize=(12.4, 6.6), dpi=200, facecolor="white")
    ax = fig.add_axes([0.03, 0.06, 0.94, 0.86])
    ax.set_xlim(-8, 168)
    ax.set_ylim(-32, 54)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.text(80, 48.5, "Calibration fixture", ha="center", va="center", fontsize=15, fontweight="bold")
    ax.text(80, 44.2, "Dimensions in mm", ha="center", va="center", fontsize=10)

    # ----- Front view -----
    cx, cy = 28.0, 12.0
    ax.add_patch(Circle((cx, cy), DISK_R + 4.0, fill=False, lw=1.3, ec="black"))
    disk = Circle((cx, cy), DISK_R, facecolor="#d9d9d9", edgecolor="black", lw=1.4, hatch="////")
    ax.add_patch(disk)
    ax.plot([cx - DISK_R - 6, cx + DISK_R + 6], [cy, cy], color="black", lw=0.7, ls=(0, (4, 2)))
    ax.plot([cx, cx], [cy - DISK_R - 6, cy + DISK_R + 6], color="black", lw=0.7, ls=(0, (4, 2)))
    ax.plot(cx, cy, "k+", ms=8, mew=1.1)
    ax.text(cx, cy + DISK_R + 8.2, "Front view", ha="center", va="bottom", fontsize=12)
    ax.text(cx, cy - DISK_R - 8.0, "Active disk", ha="center", va="top", fontsize=11)

    # Diameter dimension under the front view.
    ydim = cy - DISK_R - 16.8
    ax.plot([cx - DISK_R, cx - DISK_R], [cy - DISK_R, ydim - 1.2], color="black", lw=0.7)
    ax.plot([cx + DISK_R, cx + DISK_R], [cy - DISK_R, ydim - 1.2], color="black", lw=0.7)
    dim_h(ax, cx - DISK_R, cx + DISK_R, ydim, r"$40.0$", text_dy=-4.2)

    # ----- Side view -----
    # Disk face at x = 92. Detector at x = 92 + STANDOFF.
    x_face = 96.0
    y0 = 12.0
    ax.add_patch(
        Rectangle(
            (x_face - DISK_T, y0 - DISK_R),
            DISK_T,
            DISK_D,
            facecolor="#d9d9d9",
            edgecolor="black",
            lw=1.4,
            hatch="////",
        )
    )
    # Backing plate
    ax.add_patch(
        Rectangle(
            (x_face - DISK_T - 4.0, y0 - DISK_R - 3.0),
            4.0,
            DISK_D + 6.0,
            facecolor="#f2f2f2",
            edgecolor="black",
            lw=1.2,
        )
    )
    ax.plot([x_face, 148], [y0, y0], color="black", lw=0.7, ls=(0, (4, 2)))

    # Detector: small cylinder on the axis
    det_x = x_face + STANDOFF
    ax.add_patch(
        FancyBboxPatch(
            (det_x, y0 - 3.2),
            7.0,
            6.4,
            boxstyle="round,pad=0.15,rounding_size=0.6",
            facecolor="white",
            edgecolor="black",
            lw=1.3,
        )
    )
    ax.plot(det_x, y0, "ko", ms=3.5)
    ax.text(det_x + 3.5, y0 + 6.4, "Detector P", ha="center", va="bottom", fontsize=11)
    ax.text(x_face - DISK_T - 2.0, y0 + DISK_R + 6.2, "Active disk", ha="center", va="bottom", fontsize=11)
    ax.text(x_face - DISK_T - 2.0, y0 - DISK_R - 6.6, "Backing plate", ha="center", va="top", fontsize=10)
    ax.text(118, 42.0, "Side view", ha="center", va="bottom", fontsize=12)

    # Standoff dimension
    y_st = y0 - DISK_R - 12.4
    ax.plot([x_face, x_face], [y0 - DISK_R, y_st - 1.2], color="black", lw=0.7)
    ax.plot([det_x, det_x], [y0 - 3.2, y_st - 1.2], color="black", lw=0.7)
    dim_h(ax, x_face, det_x, y_st, r"$20.0$", text_dy=1.5)

    # Disk diameter on the side view
    dim_v(ax, x_face + 28.5, y0 - DISK_R, y0 + DISK_R, r"$40.0$", text_dx=2.2)

    ax.text(
        118,
        -24.5,
        "The detector face lies on the disk axis. The active layer is the hatched disk.",
        ha="center",
        va="center",
        fontsize=9,
    )

    fig.savefig(OUT, dpi=220, facecolor="white")
    plt.close(fig)
    print(OUT)


if __name__ == "__main__":
    main()
