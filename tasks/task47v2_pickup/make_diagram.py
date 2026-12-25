"""Draw the Task 47 v2 counter timing diagram."""

from pathlib import Path

import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent / "task47v2_diagram.png"


def step_wave(ax, y, segments, high=0.70):
    """segments: list of (t_start, t_end, level)."""
    xs = []
    ys = []
    for t0, t1, level in segments:
        yy = y + (high if level else 0.0)
        if not xs:
            xs.append(t0)
            ys.append(yy)
        else:
            xs.append(t0)
            ys.append(yy)
        xs.append(t1)
        ys.append(yy)
    ax.plot(xs, ys, color="black", lw=1.7, solid_capstyle="butt")


def main():
    fig = plt.figure(figsize=(13.8, 7.6), dpi=200, facecolor="white")
    ax = fig.add_axes([0.09, 0.08, 0.87, 0.84])
    ax.set_xlim(0, 13.2)
    ax.set_ylim(-0.55, 8.7)
    ax.axis("off")

    ax.text(6.5, 8.35, "Counter inputs", ha="center", va="center", fontsize=15)
    ax.text(
        6.5,
        7.85,
        "Rising edge.   RST_N active low.   Reset, then load, then enable.",
        ha="center",
        va="center",
        fontsize=10,
    )

    for edge in range(1, 13):
        ax.plot([edge, edge], [0.2, 7.25], color="#bdbdbd", lw=0.7, zorder=0)
        ax.text(edge, -0.15, str(edge), ha="center", va="top", fontsize=10)

    clk = []
    for edge in range(1, 13):
        clk.append((edge - 0.5, edge, 0))
        clk.append((edge, edge + 0.5, 1))
    clk.append((12.5, 13.0, 0))
    step_wave(ax, 6.35, clk)
    ax.text(-0.2, 6.7, "CLK", ha="right", va="center", fontsize=12)

    step_wave(ax, 5.15, [(0.15, 1.4, 0), (1.4, 7.6, 1), (7.6, 8.4, 0), (8.4, 13.0, 1)])
    ax.text(-0.2, 5.5, "RST_N", ha="right", va="center", fontsize=12)

    step_wave(
        ax,
        3.95,
        [(0.15, 1.5, 0), (1.5, 3.5, 1), (3.5, 4.5, 0), (4.5, 10.5, 1), (10.5, 11.5, 0), (11.5, 13.0, 1)],
    )
    ax.text(-0.2, 4.3, "EN", ha="right", va="center", fontsize=12)

    step_wave(ax, 2.75, [(0.15, 4.6, 0), (4.6, 5.4, 1), (5.4, 8.6, 0), (8.6, 9.4, 1), (9.4, 13.0, 0)])
    ax.text(-0.2, 3.1, "LD", ha="right", va="center", fontsize=12)

    yb = 1.25
    ax.plot([0.2, 12.8], [yb + 0.38, yb + 0.38], color="black", lw=1.5)
    ax.plot([0.2, 12.8], [yb - 0.38, yb - 0.38], color="black", lw=1.5)
    for x in (4.6, 5.4, 8.6, 9.4):
        ax.plot([x, x], [yb - 0.38, yb + 0.38], color="black", lw=1.5)
    ax.text(2.3, yb, "0", ha="center", va="center", fontsize=12)
    ax.text(5.0, yb, "8", ha="center", va="center", fontsize=13)
    ax.text(7.0, yb, "0", ha="center", va="center", fontsize=12)
    ax.text(9.0, yb, "11", ha="center", va="center", fontsize=13)
    ax.text(11.1, yb, "0", ha="center", va="center", fontsize=12)
    ax.text(-0.2, yb, "D", ha="right", va="center", fontsize=12)

    fig.savefig(OUT, dpi=200)
    plt.close(fig)
    print(OUT)


if __name__ == "__main__":
    main()
