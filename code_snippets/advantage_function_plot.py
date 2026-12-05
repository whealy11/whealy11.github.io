import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path


def main():
    x = np.linspace(0, 1, 500)
    y = 2*(x - 0.45) ** 2 - 0.25

    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.plot(x, y, color="#1f4e79", linewidth=2, label=r"$A(x)$")
    ax.axhline(0, color="#444444", linestyle="--", linewidth=1.5, label=r"$y = 0$")

    ax.set_xlim(0, 1)
    ax.set_xlabel(r"Hand strength $x$", fontsize=12)
    ax.set_ylabel(r"$A(x) = E[\mathrm{betting}] - E[\mathrm{checking}]$", fontsize=12)
    ax.set_title("Advantage of betting vs checking", fontsize=13)
    ax.grid(True, alpha=0.3)
    ax.legend(frameon=False)

    out = Path(__file__).resolve().parents[1] / "assets" / "images" / "convexity-in-poker" / "advantage-function.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(out, dpi=200)
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
