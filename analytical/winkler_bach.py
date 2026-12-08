"""Analytical stress calculations for the crane hook (Sections G-G', H-H', and A-A')."""

import math
from pathlib import Path

P = 49050.0             # Design load [N] (5000 kg * 9.81 m/s^2)
yield_strength = 652.0  # Yield strength [MPa]
fea_stress = 163.0      # Peak Von Mises stress from 3D FEA [MPa]

# Section G-G' (Load Application Trapezoidal Section, pure tension)
b1_gg, b2_gg, h_gg = 55.0, 34.5, 36.0
A_gg = ((b1_gg + b2_gg) / 2.0) * h_gg + 157.0
sigma_gg = P / A_gg
fos_gg = yield_strength / sigma_gg

# Section H-H' (Circular Tip Transition Section, pure tension)
r_hh = 18.0
A_hh = math.pi * (r_hh ** 2)
sigma_hh = P / A_hh
fos_hh = yield_strength / sigma_hh

# Section A-A' (Critical Curved Trapezoidal Section - Winkler-Bach Theory)
ri = 35.0
ro = 105.0
h = 70.0
bi = 65.0
bo = 25.0
r_fillet = 10.0

A_trap = ((bi + bo) / 2.0) * h
A = A_trap - 4 * (r_fillet ** 2) + math.pi * (r_fillet ** 2)

R = ri + (h * (bi + 2.0 * bo)) / (3.0 * (bi + bo))
rn = A / (((bi * ro - bo * ri) / h) * math.log(ro / ri) - (bi - bo))
e = R - rn

M = P * R
sigma_direct = P / A
sigma_bend_unit = M / (A * e)
sigma_inner = sigma_direct + sigma_bend_unit * ((rn / ri) - 1.0)
sigma_outer = sigma_direct + sigma_bend_unit * ((rn / ro) - 1.0)

fos_analytical = yield_strength / sigma_inner
fos_fea = yield_strength / fea_stress


def format_report() -> str:
    lines = [
        "=== Crane Hook Analytical Stress Summary ===",
        f"Design Load P                = {P:,.0f} N",
        f"Material Yield Strength      = {yield_strength:.1f} MPa",
        "",
        "--- Section G-G' (Load Application, Pure Tension) ---",
        f"Area A_GG'                   = {A_gg:.2f} mm^2",
        f"Direct Stress                = {sigma_gg:.2f} MPa",
        f"Factor of Safety (G-G')      = {fos_gg:.2f}",
        "",
        "--- Section H-H' (Tip Transition, Pure Tension) ---",
        f"Area A_HH'                   = {A_hh:.2f} mm^2",
        f"Direct Stress                = {sigma_hh:.2f} MPa",
        f"Factor of Safety (H-H')      = {fos_hh:.2f}",
        "",
        "--- Section A-A' (Critical Curved Section, Winkler-Bach) ---",
        f"Area A_AA'                   = {A:.2f} mm^2",
        f"Centroid Radius R            = {R:.2f} mm",
        f"Neutral Axis Radius rn       = {rn:.2f} mm",
        f"Eccentricity e               = {e:.2f} mm",
        f"Bending Moment M             = {M:.3e} N*mm",
        f"Inner Fibre Stress (tension) = {sigma_inner:.2f} MPa",
        f"Outer Fibre Stress (comp.)   = {sigma_outer:.2f} MPa",
        f"FOS (Analytical, A-A')       = {fos_analytical:.2f}",
        f"FOS (FEA, {fea_stress:.0f} MPa)           = {fos_fea:.2f}",
        f"FEA / Analytical Stress Ratio= {fea_stress / sigma_inner:.2f}x",
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    report = format_report()
    print(report)

    repo_root = Path(__file__).resolve().parent.parent
    output_file = repo_root / "results" / "analytical_output.txt"
    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text(report + "\n", encoding="utf-8")
    print(f"\nSaved results to: {output_file}")
