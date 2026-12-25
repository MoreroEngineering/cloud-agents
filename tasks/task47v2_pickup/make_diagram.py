"""Draw the Task 47 v2 binary eutectic phase diagram."""

from pathlib import Path

import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent / "task47v2_diagram.png"


def main():
    fig = plt.figure(figsize=(10.8, 7.6), dpi=200, facecolor="white")
    ax = fig.add_axes([0.10, 0.12, 0.84, 0.78])

    # Composition axis in wt% B, temperature axis in deg C.
    # Key points, all labelled on the diagram.
    # A melts at 650, B melts at 450, eutectic at 180 C and 60.0 wt% B.
    # Alpha holds 20.0 wt% B at the eutectic, beta holds 90.0 wt% B.

    ax.plot([0, 20, 60], [650, 180, 180], color="black", lw=1.6)
    ax.plot([60, 90, 100], [180, 180, 450], color="black", lw=1.6)
    ax.plot([0, 20], [650, 180], color="black", lw=1.6)
    ax.plot([100, 90], [450, 180], color="black", lw=1.6)
    ax.plot([20, 12], [180, 40], color="black", lw=1.6)
    ax.plot([90, 96], [180, 40], color="black", lw=1.6)
    ax.plot([20, 90], [180, 180], color="black", lw=1.6)

    # Alloy line
    ax.plot([35, 35], [40, 620], color="black", lw=1.0, ls=(0, (4, 2)))

    ax.set_xlim(0, 100)
    ax.set_ylim(0, 720)
    ax.set_xlabel("Composition, wt% B", fontsize=12)
    ax.set_ylabel("Temperature, °C", fontsize=12)
    ax.set_xticks([0, 20, 35, 60, 90, 100])
    ax.set_xticklabels(["0", "20.0", "35.0", "60.0", "90.0", "100"])
    ax.set_yticks([0, 180, 450, 650])
    ax.set_yticklabels(["0", "180", "450", "650"])
    ax.tick_params(labelsize=10)

    ax.text(8, 560, r"$\alpha$", fontsize=13)
    ax.text(94, 360, r"$\beta$", fontsize=13)
    ax.text(48, 500, "Liquid", fontsize=12)
    ax.text(48, 100, r"$\alpha + \beta$", fontsize=12)
    ax.text(30, 250, r"$\alpha$ + liquid", fontsize=11)
    ax.text(68, 250, "liquid + $\\beta$", fontsize=11)
    ax.text(36.2, 600, "Alloy", fontsize=11)

    ax.text(35, 28, "35.0", ha="center", va="top", fontsize=10)

    fig.savefig(OUT, dpi=220, facecolor="white")
    plt.close(fig)
    print(OUT)


if __name__ == "__main__":
    main()
