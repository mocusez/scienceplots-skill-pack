from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import scienceplots  # noqa: F401


def main() -> None:
    # Reliable default for cross-machine reproducibility.
    plt.style.use(["science", "ieee", "no-latex"])

    x = np.linspace(0.0, 2.0 * np.pi, 300)
    y1 = np.sin(x)
    y2 = np.cos(x)

    fig, ax = plt.subplots(figsize=(3.5, 2.5))
    ax.plot(x, y1, label="sin(x)", linewidth=1.5)
    ax.plot(x, y2, label="cos(x)", linewidth=1.5, linestyle="--")

    ax.set_title("IEEE Style Example")
    ax.set_xlabel("x (rad)")
    ax.set_ylabel("Amplitude")
    ax.grid(True)
    ax.legend(loc="best", frameon=True)

    outputs = [Path("ieee_style_plot.pdf"), Path("ieee_style_plot.eps")]
    for output in outputs:
        fig.savefig(output, dpi=300, bbox_inches="tight")
        print(f"Saved: {output.resolve()}")

    plt.close(fig)


if __name__ == "__main__":
    main()
