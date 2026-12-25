"""Draw the Task 47 v2 lung mixing picture and the oxygen curve."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle

OUT = Path(__file__).resolve().parent / "task47v2_diagram.png"

# Printed saturations. The curve passes through these points.
POINTS = [
    (0, 0.000),
    (10, 0.097),
    (20, 0.320),
    (30, 0.574),
    (40, 0.749),
    (50, 0.850),
    (60, 0.906),
    (70, 0.938),
    (80, 0.957),
    (90, 0.969),
    (100, 0.977),
    (110, 0.983),
    (120, 0.987),
]


def box(ax, x, y, w, h, text, fc="#f4f4f4"):
    ax.add_patch(
        FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle="round,pad=0.02,rounding_size=0.08",
            facecolor=fc,
            edgecolor="black",
            lw=1.2,
        )
    )
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=9)


def arrow(ax, x0, y0, x1, y1):
    ax.add_patch(
        FancyArrowPatch(
            (x0, y0),
            (x1, y1),
            arrowstyle="-|>",
            mutation_scale=12,
            lw=1.2,
            color="black",
        )
    )


def draw_flow(ax):
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 12)
    ax.axis("off")
    ax.set_title("Blood paths through the lung", fontsize=12, pad=8)

    box(ax, 2.3, 10.3, 5.4, 1.2, "Mixed venous blood\n$P_{O_2}=40.0\\ \\mathrm{mmHg}$", "#e8eef6")
    arrow(ax, 5.0, 10.3, 5.0, 9.55)
    ax.plot([5.0, 5.0], [9.55, 9.15], color="black", lw=1.2)
    ax.plot([2.2, 7.8], [9.15, 9.15], color="black", lw=1.2)
    arrow(ax, 2.2, 9.15, 2.2, 8.45)
    arrow(ax, 7.8, 9.15, 7.8, 8.45)

    box(ax, 0.35, 6.55, 3.7, 1.85, "Path A\nflow share $0.350$\nbypasses the alveoli", "#f7efe6")
    box(ax, 5.95, 6.55, 3.7, 1.85, "Path B\nflow share $0.650$\nthrough the alveoli", "#e7f2ea")

    arrow(ax, 2.2, 6.55, 2.2, 5.85)
    arrow(ax, 7.8, 6.55, 7.8, 5.85)
    box(ax, 0.35, 4.15, 3.7, 1.65, "Leaves path A at\n$P_{O_2}=40.0\\ \\mathrm{mmHg}$", "#f7efe6")
    box(ax, 5.95, 4.15, 3.7, 1.65, "Leaves path B at\n$P_{O_2}=100\\ \\mathrm{mmHg}$", "#e7f2ea")

    arrow(ax, 2.2, 4.15, 2.2, 3.35)
    arrow(ax, 7.8, 4.15, 7.8, 3.35)
    ax.plot([2.2, 7.8], [3.35, 3.35], color="black", lw=1.2)
    arrow(ax, 5.0, 3.35, 5.0, 2.55)
    box(ax, 2.15, 1.15, 5.7, 1.35, "Mixed arterial blood\nno oxygen added after mixing", "#e8eef6")

    ax.text(
        5.0,
        0.45,
        "The two flow shares add to $1$.",
        ha="center",
        va="center",
        fontsize=9,
    )


def draw_curve(ax):
    xs = [p for p, _ in POINTS]
    ys = [s for _, s in POINTS]
    ax.plot(xs, ys, color="black", lw=1.8, marker="o", ms=3.5, zorder=3)
    ax.set_xlim(0, 120)
    ax.set_ylim(0, 1.05)
    ax.set_xticks(range(0, 121, 10))
    ax.set_yticks([i / 20 for i in range(0, 21)])
    ax.set_xlabel(r"Oxygen partial pressure $P_{O_2}$ (mmHg)", fontsize=10)
    ax.set_ylabel(r"Oxygen saturation $S_{O_2}$", fontsize=10)
    ax.set_title("Oxygen saturation of this blood", fontsize=12, pad=8)
    ax.grid(True, which="major", color="#b0b0b0", lw=0.6)
    ax.set_axisbelow(True)
    for spine in ax.spines.values():
        spine.set_color("black")

    ax.plot([40], [0.749], marker="o", ms=7, color="black", zorder=4)
    ax.plot([100], [0.977], marker="o", ms=7, color="black", zorder=4)
    ax.text(42.5, 0.70, "$0.749$", fontsize=9, ha="left", va="top")
    ax.text(96.5, 0.93, "$0.977$", fontsize=9, ha="right", va="top")


def draw_table(ax):
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 4.2)
    ax.axis("off")
    ax.add_patch(Rectangle((0.15, 0.15), 11.7, 3.9, facecolor="white", edgecolor="black", lw=0.9))
    ax.text(6.0, 3.65, "Printed saturations on the curve", ha="center", va="center", fontsize=9)
    ax.text(1.7, 3.15, r"$P_{O_2}$", ha="center", va="center", fontsize=8)
    ax.text(3.3, 3.15, r"$S_{O_2}$", ha="center", va="center", fontsize=8)
    ax.text(6.5, 3.15, r"$P_{O_2}$", ha="center", va="center", fontsize=8)
    ax.text(8.1, 3.15, r"$S_{O_2}$", ha="center", va="center", fontsize=8)
    ax.text(10.2, 3.15, r"$P_{O_2}$", ha="center", va="center", fontsize=8)
    ax.text(11.2, 3.15, r"$S_{O_2}$", ha="center", va="center", fontsize=8)
    columns = [POINTS[1:5], POINTS[5:9], POINTS[9:]]
    xs = [(1.7, 3.3), (6.5, 8.1), (10.2, 11.2)]
    for col, (x_p, x_s) in zip(columns, xs):
        for i, (p, s) in enumerate(col):
            y = 2.65 - i * 0.55
            ax.text(x_p, y, f"{p}", ha="center", va="center", fontsize=8)
            ax.text(x_s, y, f"{s:.3f}", ha="center", va="center", fontsize=8)


def main():
    fig = plt.figure(figsize=(13.4, 8.2), dpi=200, facecolor="white")
    ax_flow = fig.add_axes([0.025, 0.05, 0.38, 0.90])
    ax_curve = fig.add_axes([0.48, 0.38, 0.48, 0.54])
    ax_table = fig.add_axes([0.48, 0.04, 0.48, 0.28])
    draw_flow(ax_flow)
    draw_curve(ax_curve)
    draw_table(ax_table)
    fig.savefig(OUT, dpi=200)
    plt.close(fig)
    print(OUT)


if __name__ == "__main__":
    main()
