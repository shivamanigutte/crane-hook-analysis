"""Plot the Winkler-Bach stress distribution across section A-A'."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from winkler_bach import ri, ro, rn, R, sigma_direct, sigma_bend_unit, sigma_inner, sigma_outer, yield_strength

r = np.linspace(ri, ro, 200)
sigma = sigma_direct + sigma_bend_unit * (rn - r) / r

fig, ax = plt.subplots(figsize=(7, 4.5))
ax.plot(sigma, r, lw=2, label="Winkler-Bach (hyperbolic)")
ax.axvline(0, color="grey", lw=0.8)
ax.axhline(rn, ls="--", color="tab:red", label=f"Neutral axis rn = {rn:.1f} mm")
ax.axhline(R, ls=":", color="tab:green", label=f"Centroid R = {R:.1f} mm")
ax.scatter([sigma_inner, sigma_outer], [ri, ro], color="k", zorder=5)
ax.annotate(f"{sigma_inner:.0f} MPa (inner, tension)", (sigma_inner, ri), (sigma_inner - 95, ri + 6))
ax.annotate(f"{sigma_outer:.0f} MPa (outer)", (sigma_outer, ro), (sigma_outer + 8, ro - 8))
ax.axvline(163, color="tab:orange", ls="-.", label="FEA peak von-Mises 163 MPa")
ax.set_xlabel("Normal stress (MPa)")
ax.set_ylabel("Radius from centre of curvature (mm)")
ax.set_title("Crane hook section A-A': stress across the depth")
ax.legend(fontsize=8, loc="lower right")
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig("../images/winkler_bach_stress.png", dpi=150)
