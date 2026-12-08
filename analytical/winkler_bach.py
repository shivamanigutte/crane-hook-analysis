"""Winkler-Bach curved-beam check of the crane hook critical section (A-A').
Reproduces the hand calculation from the project report (Sec. 3.9.3)."""
import math

# --- Inputs (mm, N, MPa) ---
mass_kg, g = 5000, 9.81
P = mass_kg * g                 # design load, N
yield_strength = 652            # MPa, AISI 4140 / EN19
ri, ro = 35.0, 105.0            # inner / outer radius of section A-A'
bi, bo = 65.0, 25.0             # width at inner / outer fibre
h = ro - ri

# --- Section properties ---
A_trap = 0.5 * (bi + bo) * h
A = A_trap - 4 * 10**2 + 4 * (math.pi * 10**2 / 4)   # four R10 fillets (as in report)
R = ri + h * (bi + 2 * bo) / (3 * (bi + bo))          # centroid radius
rn = A / (((bi * ro - bo * ri) / h) * math.log(ro / ri) - (bi - bo))  # neutral axis radius
e = R - rn

# --- Stresses ---
M = P * R
sigma_direct = P / A
sigma_bend_unit = M / (A * e)
sigma_inner = sigma_direct + sigma_bend_unit * (rn / ri - 1)
sigma_outer = sigma_direct + sigma_bend_unit * (rn / ro - 1)

if __name__ == "__main__":
    print(f"Load P            = {P:,.0f} N")
    print(f"Area A            = {A:.2f} mm^2")
    print(f"Centroid R        = {R:.3f} mm")
    print(f"Neutral axis rn   = {rn:.3f} mm")
    print(f"Eccentricity e    = {e:.3f} mm")
    print(f"Moment M          = {M:.3e} N.mm")
    print(f"Inner fibre stress= {sigma_inner:.2f} MPa (tension)")
    print(f"Outer fibre stress= {sigma_outer:.2f} MPa (compression)")
    print(f"FOS (analytical)  = {yield_strength / sigma_inner:.2f}")
    fea = 163
    print(f"FOS (FEA, {fea} MPa) = {yield_strength / fea:.2f}")
    print(f"FEA / analytical  = {fea / sigma_inner:.2f}x")
