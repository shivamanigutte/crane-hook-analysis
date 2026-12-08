"""Analytical curved-beam (Winkler-Bach) check of the crane hook A-A section.
Reproduces the hand calculations from the project report (Sec. 3.9)."""
import math

P = 5000 * 9.81          # design load [N]
SY = 652.0               # yield strength, AISI 4140 [MPa]

def direct(area):
    s = P / area
    return s, SY / s

# --- G-G section (trapezoid 55/34.5 x 36, + fillet correction from report)
A_gg = (55 + 34.5) / 2 * 36 + 157
print("G-G  sigma=%.2f MPa  FOS=%.1f" % (direct(A_gg)[0], direct(A_gg)[1]))

# --- H-H section (circular, r = 18 mm)
A_hh = math.pi * 18**2
print("H-H  sigma=%.2f MPa  FOS=%.2f" % (direct(A_hh)[0], direct(A_hh)[1]))

# --- A-A section (curved trapezoid, Winkler-Bach)
ri, ro = 35.0, 105.0
h = ro - ri
bi, bo = 65.0, 25.0
A = (bi + bo) / 2 * h - 400 + math.pi * 100          # fillet corrections
R = ri + h * (bi + 2 * bo) / (3 * (bi + bo))          # centroidal radius
rn = A / (((bi * ro - bo * ri) / h) * math.log(ro / ri) - (bi - bo))
e = R - rn
M = P * R
sd = P / A
sb = M / (A * e)
s_in = sd + sb * (rn / ri - 1)
s_out = sd + sb * (rn / ro - 1)
print("A-A  A=%.1f R=%.3f rn=%.3f e=%.3f" % (A, R, rn, e))
print("     sigma_inner=%.2f MPa  sigma_outer=%.2f MPa  FOS=%.2f" % (s_in, s_out, SY / s_in))

# --- FEA comparison (from report)
fea = 163.0
print("FEA  max von-Mises=%.0f MPa  FOS=%.1f  (analytical/FEA = %.2f)" % (fea, SY / fea, s_in / fea))
