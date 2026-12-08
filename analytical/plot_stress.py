"""Plot the Winkler-Bach stress distribution across critical section A-A'."""

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from winkler_bach import (
    ri,
    ro,
    rn,
    R,
    sigma_direct,
    sigma_bend_unit,
    sigma_inner,
    sigma_outer,
    fea_stress,
)


def main() -> None:
    r = np.linspace(ri, ro, 300)
    sigma = sigma_direct + sigma_bend_unit * (rn - r) / r

    fig, ax = plt.subplots(figsize=(7.5, 4.8))
    ax.plot(sigma, r, lw=2.2, color="#1f77b4", label="Winkler-Bach (hyperbolic)")
    ax.axvline(0, color="gray", lw=0.8)
    ax.axhline(rn, ls="--", color="tab:red", label=f"Neutral axis rn = {rn:.2f} mm")
    ax.axhline(R, ls=":", color="tab:green", label=f"Centroid R = {R:.2f} mm")
    ax.scatter([sigma_inner, sigma_outer], [ri, ro], color="black", zorder=5)

    ax.annotate(
        f"{sigma_inner:.2f} MPa (inner, tension)",
        xy=(sigma_inner, ri),
        xytext=(sigma_inner - 65, ri + 6),
    )
    ax.annotate(
        f"{sigma_outer:.2f} MPa (outer, comp.)",
        xy=(sigma_outer, ro),
        xytext=(sigma_outer + 8, ro - 6),
    )
    ax.axvline(
        fea_stress,
        color="tab:orange",
        ls="-.",
        label=f"FEA peak Von Mises ({fea_stress:.0f} MPa)",
    )

    ax.set_xlabel("Normal Stress (MPa)")
    ax.set_ylabel("Radius from Centre of Curvature (mm)")
    ax.set_title("Crane Hook Section A-A' Stress Across Radial Depth")
    ax.legend(loc="lower right")
    ax.grid(alpha=0.3)
    fig.tight_layout()

    repo_root = Path(__file__).resolve().parent.parent
    out_path = repo_root / "images" / "winkler_bach_stress.png"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=150)
    print(f"Saved stress plot to: {out_path}")


if __name__ == "__main__":
    main()
