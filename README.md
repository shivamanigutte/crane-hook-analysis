# Crane Hook Analysis — Curved-Beam Theory vs FEA

B.Tech mini project, Department of Mechanical Engineering, IIEST Shibpur (Dec 2025).
Structural analysis of a 5-tonne crane hook using **Winkler–Bach curved-beam theory** and **finite element analysis**, with the two results compared.

**Team:** Tumati Sri Sasi Varun Reddy · Shivamani Ravishanker Gutte · Komma Abhishikit · Kompella Venkat Subramanyam
**Guide:** Snehasish Bhattacharjee, Assistant Professor, IIEST Shibpur

> Learning model only. The geometry does not follow industrial crane-hook standards and must not be used for real lifting.

## Highlights

| Item | Value |
|---|---|
| Material | AISI 4140 / EN19 alloy steel, yield 652 MPa |
| Design load | 5000 kg × 9.81 = 49,050 N |
| Analytical peak stress (inner fibre, section A–A′) | ≈ 105 MPa → FOS ≈ 6.2 |
| FEA peak von-Mises stress | 163 MPa → FOS = 4.0 |
| FEA max deformation | 0.289 mm |
| FEA reaction force | 48,761 N (matches applied load) |

The FEA peak is higher than the analytical value because FEA captures local geometry and fillet stress concentration, while Winkler–Bach gives nominal stress for an idealised section.

## Workflow

1. Curved-beam theory (strain, stress, neutral-axis shift, Winkler–Bach formula)
2. 2D sketch with dimensions → 3D CAD (revolve + loft)
3. Analytical stress at sections G–G′, H–H′, A–A′
4. FEA: fixed support at the eye, load at the hook seat, refined tetrahedral mesh
5. Comparison and conclusions

## Repository structure

```
crane-hook-analysis/
├── README.md
├── LICENSE
├── docs/Crane_Hook_Analysis_Report.pdf   # full project report
├── analytical/winkler_bach.py            # reproduces the hand calculation
├── analytical/plot_stress.py             # stress-distribution plot
├── images/                               # 2D drawing, CAD model, FEA plots
└── cad/                                  # add your CAD/FEA files here
```

## Run the analytical check

```bash
python analytical/winkler_bach.py      # numbers
pip install numpy matplotlib
python analytical/plot_stress.py       # saves images/winkler_bach_stress.png
```

Output: area, centroid radius, neutral-axis radius, eccentricity, inner/outer fibre stress and FOS for section A–A′.

## Results

![Winkler-Bach stress across section A-A'](images/winkler_bach_stress.png)
![2D drawing](images/2d_drawing-23.png)
![CAD model](images/cad_model-27.png)
![von-Mises stress](images/fea-35.png)
![Deformation](images/fea-36.png)
![Factor of safety](images/fea-37.png)

## Future scope

Fatigue analysis, nonlinear/plastic material model, contact analysis at the load seat, shape optimisation, dynamic/impact loading, strain-gauge validation.

## Author

Shivamani Ravishanker Gutte — [GitHub](https://github.com/shivamanigutte)
