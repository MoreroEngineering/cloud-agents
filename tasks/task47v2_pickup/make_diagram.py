"""Draw the Task 47 v2 five-stage pipeline datapath."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

OUT = Path(__file__).resolve().parent / "task47v2_diagram.png"


def box(ax, x, y, w, h, text, size=10):
    ax.add_patch(Rectangle((x, y), w, h, facecolor="white", edgecolor="black", lw=1.2))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=size)


def arrow(ax, x0, y0, x1, y1):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="->", color="black", lw=1.1))


def main():
    fig = plt.figure(figsize=(13.2, 7.2), dpi=200, facecolor="white")
    ax = fig.add_axes([0.03, 0.05, 0.94, 0.88])
    ax.set_xlim(0, 170)
    ax.set_ylim(0, 92)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.text(85, 86, "Five-stage pipeline datapath", ha="center", va="center", fontsize=15)

    # Stage columns
    stages = [("IF", 8), ("ID", 40), ("EX", 72), ("MEM", 104), ("WB", 136)]
    for name, x in stages:
        ax.text(x + 10, 78, name, ha="center", va="center", fontsize=12)

    box(ax, 6, 52, 22, 16, "Instr.\nmemory", 9)
    box(ax, 38, 52, 22, 16, "Register\nfile", 9)
    box(ax, 70, 52, 22, 16, "ALU", 10)
    box(ax, 102, 52, 22, 16, "Data\nmemory", 9)
    box(ax, 134, 52, 22, 16, "Register\nwrite", 9)

    # Pipeline registers
    for x, label in ((30, "IF/ID"), (62, "ID/EX"), (94, "EX/MEM"), (126, "MEM/WB")):
        ax.add_patch(FancyBboxPatch((x, 48), 6, 24, boxstyle="square,pad=0", facecolor="#f2f2f2", edgecolor="black", lw=1.1))
        ax.text(x + 3, 44, label, ha="center", va="top", fontsize=8)

    arrow(ax, 28, 60, 30, 60)
    arrow(ax, 36, 60, 38, 60)
    arrow(ax, 60, 60, 62, 60)
    arrow(ax, 68, 60, 70, 60)
    arrow(ax, 92, 60, 94, 60)
    arrow(ax, 100, 60, 102, 60)
    arrow(ax, 124, 60, 126, 60)
    arrow(ax, 132, 60, 134, 60)

    # The only forwarding path: EX/MEM back to the ALU input.
    ax.plot([97, 97], [48, 30], color="black", lw=1.2)
    ax.plot([97, 81], [30, 30], color="black", lw=1.2)
    arrow(ax, 81, 30, 81, 52)
    ax.text(89, 26, "EX/MEM to EX", ha="center", va="top", fontsize=10)

    # WB write-back to the register file, drawn below and clear of the forwarding path.
    ax.plot([145, 145], [52, 16], color="black", lw=1.2)
    ax.plot([145, 49], [16, 16], color="black", lw=1.2)
    arrow(ax, 49, 16, 49, 52)
    ax.text(97, 12, "WB to register file", ha="center", va="top", fontsize=10)

    fig.savefig(OUT, dpi=220, facecolor="white")
    plt.close(fig)
    print(OUT)


if __name__ == "__main__":
    main()
