"""Draw the Task 47 v2 stepped-collimator figure."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

OUT = Path(__file__).resolve().parent / "task47v2_diagram.png"


def dim_h(ax, x0, x1, y, text, text_dy=-7.0):
    ax.annotate(
        "",
        xy=(x1, y),
        xytext=(x0, y),
        arrowprops=dict(arrowstyle="<->", color="black", lw=1.1),
    )
    ax.plot([x0, x0], [y - 2.0, y + 2.0], color="black", lw=1.0)
    ax.plot([x1, x1], [y - 2.0, y + 2.0], color="black", lw=1.0)
    ax.text((x0 + x1) / 2.0, y + text_dy, text, ha="center", va="top", fontsize=11)


def dim_v(ax, x, y0, y1, text, text_dx=3.0):
    ax.annotate(
        "",
        xy=(x, y1),
        xytext=(x, y0),
        arrowprops=dict(arrowstyle="<->", color="black", lw=1.1),
    )
    ax.plot([x - 2.0, x + 2.0], [y0, y0], color="black", lw=1.0)
    ax.plot([x - 2.0, x + 2.0], [y1, y1], color="black", lw=1.0)
    ax.text(x + text_dx, (y0 + y1) / 2.0, text, ha="left", va="center", fontsize=11, rotation=90)


def main():
    fig = plt.figure(figsize=(12.6, 6.8), dpi=200, facecolor="white")
    ax = fig.add_axes([0.03, 0.05, 0.94, 0.88])
    ax.set_xlim(-30, 620)
    ax.set_ylim(-95, 175)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.text(250, 162, "Stepped hole in a concrete shield", ha="center", va="center", fontsize=15)
    ax.text(250, 148, "Dimensions in mm", ha="center", va="center", fontsize=10)

    # ----- Outer-face view -----
    fx, fy = 70.0, 55.0
    face = 110.0
    ax.add_patch(
        Rectangle(
            (fx - face / 2, fy - face / 2),
            face,
            face,
            facecolor="#f4f4f4",
            edgecolor="black",
            lw=1.4,
        )
    )
    ax.add_patch(Circle((fx, fy), 8.0, facecolor="white", edgecolor="black", lw=1.3))
    ax.plot([fx - 16, fx + 16], [fy, fy], color="black", lw=0.7, ls=(0, (4, 2)))
    ax.plot([fx, fx], [fy - 16, fy + 16], color="black", lw=0.7, ls=(0, (4, 2)))
    ax.text(fx, fy + face / 2 + 8, "Outer face", ha="center", va="bottom", fontsize=12)
    ax.text(fx, fy - face / 2 - 8, "Narrow opening", ha="center", va="top", fontsize=11)

    ydim = fy - face / 2 - 22
    ax.plot([fx - 8, fx - 8], [fy - 8, ydim - 1.5], color="black", lw=0.7)
    ax.plot([fx + 8, fx + 8], [fy - 8, ydim - 1.5], color="black", lw=0.7)
    dim_h(ax, fx - 8, fx + 8, ydim, r"$16.0$")

    # ----- Section -----
    # Inner face at x = 180. Outer face at x = 580. Axis at y = 55.
    x_in = 180.0
    x_step = 180.0 + 250.0
    x_out = 180.0 + 400.0
    y_ax = 55.0
    half_h = 55.0
    wide_r = 20.0
    narrow_r = 8.0

    # Concrete above and below the hole, split at the step.
    concrete = dict(facecolor="#e6e6e6", edgecolor="black", lw=1.3, hatch="////")
    ax.add_patch(Rectangle((x_in, y_ax + wide_r), 250.0, half_h - wide_r, **concrete))
    ax.add_patch(Rectangle((x_in, y_ax - half_h), 250.0, half_h - wide_r, **concrete))
    ax.add_patch(Rectangle((x_step, y_ax + narrow_r), 150.0, half_h - narrow_r, **concrete))
    ax.add_patch(Rectangle((x_step, y_ax - half_h), 150.0, half_h - narrow_r, **concrete))

    # Hole outline
    ax.plot([x_in, x_step, x_step, x_out], [y_ax + wide_r, y_ax + wide_r, y_ax + narrow_r, y_ax + narrow_r], color="black", lw=1.3)
    ax.plot([x_in, x_step, x_step, x_out], [y_ax - wide_r, y_ax - wide_r, y_ax - narrow_r, y_ax - narrow_r], color="black", lw=1.3)
    ax.plot([x_in, x_in], [y_ax - half_h, y_ax - wide_r], color="black", lw=1.3)
    ax.plot([x_in, x_in], [y_ax + wide_r, y_ax + half_h], color="black", lw=1.3)
    ax.plot([x_out, x_out], [y_ax - half_h, y_ax - narrow_r], color="black", lw=1.3)
    ax.plot([x_out, x_out], [y_ax + narrow_r, y_ax + half_h], color="black", lw=1.3)
    ax.plot([x_in, x_out], [y_ax - half_h, y_ax - half_h], color="black", lw=1.3)
    ax.plot([x_in, x_out], [y_ax + half_h, y_ax + half_h], color="black", lw=1.3)

    ax.plot([x_in - 8, x_out + 18], [y_ax, y_ax], color="black", lw=0.7, ls=(0, (4, 2)))
    ax.plot(x_in, y_ax, "ko", ms=5)
    ax.text(x_in, y_ax + half_h + 8, "Section", ha="center", va="bottom", fontsize=12)
    ax.text(x_in + 14, y_ax + 7, "Source", ha="left", va="bottom", fontsize=11)
    ax.text(x_in, y_ax - half_h - 8, "Inner face", ha="center", va="top", fontsize=11)
    ax.text(x_out, y_ax - half_h - 8, "Outer face", ha="center", va="top", fontsize=11)
    ax.text((x_in + x_step) / 2, y_ax + wide_r + 6, "Wide bore", ha="center", va="bottom", fontsize=10)
    ax.text((x_step + x_out) / 2, y_ax + narrow_r + 6, "Narrow bore", ha="center", va="bottom", fontsize=10)

    # Wide-bore diameter, left of the inner face.
    ax.plot([x_in - 52, x_in], [y_ax - wide_r, y_ax - wide_r], color="black", lw=0.7)
    ax.plot([x_in - 52, x_in], [y_ax + wide_r, y_ax + wide_r], color="black", lw=0.7)
    dim_v(ax, x_in - 48, y_ax - wide_r, y_ax + wide_r, r"$40.0$", text_dx=-14)

    # Length dimensions under the section.
    y1 = y_ax - half_h - 24
    ax.plot([x_in, x_in], [y_ax - half_h, y1 - 1.5], color="black", lw=0.7)
    ax.plot([x_step, x_step], [y_ax - half_h, y1 - 1.5], color="black", lw=0.7)
    dim_h(ax, x_in, x_step, y1, r"$250.0$")

    y2 = y1 - 22
    ax.plot([x_in, x_in], [y1, y2 - 1.5], color="black", lw=0.7)
    ax.plot([x_out, x_out], [y_ax - half_h, y2 - 1.5], color="black", lw=0.7)
    dim_h(ax, x_in, x_out, y2, r"$400.0$")

    fig.savefig(OUT, dpi=220, facecolor="white")
    plt.close(fig)
    print(OUT)


if __name__ == "__main__":
    main()
