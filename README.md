# Crane Hook Stress Analysis (Analytical vs. FEA)

[![Verify Analytical Scripts](https://github.com)](https://github.com)

A structural mechanics study comparing **Winkler–Bach curved beam theory** with **3D Finite Element Analysis (FEA)** to evaluate stress distribution, deformation, and factor of safety across a crane hook subjected to a **5-ton (49,050 N)** lifting load.

> **Academic Context:** B.Tech Mini Project, Department of Mechanical Engineering, **IIEST Shibpur** (December 2025).  
> *Disclaimer: The hook geometry uses a modified circular eye top section for academic modeling and stress-analysis study; it is not certified for industrial lifting.*

---

## Key Specifications & Material Properties

* **Design Load (\(P\)):** \(5000\text{ kg} \times 9.81\text{ m/s}^2 = 49,050\text{ N}\)
* **Material:** Forged Low-Alloy Steel — **EN19 / AISI 4140**
  * **Yield Strength (\(\sigma_y\)):** \(652\text{ MPa}\)
  * **Young's Modulus (\(E\)):** \(2.7 \times 10^5\text{ MPa}\)
  * **Poisson's Ratio (\(\nu\)):** \(0.29\)
  * **Density (\(\rho\)):** \(7,850\text{ kg/m}^3\)
* **Critical Cross-Section (\(A\text{–}A'\)):** Trapezoidal section with \(R10\) corner fillets (\(r_i = 35\text{ mm}\), \(r_o = 105\text{ mm}\), \(h = 70\text{ mm}\), \(b_i = 65\text{ mm}\), \(b_o = 25\text{ mm}\), \(A = 3064.16\text{ mm}^2\))

---

## Analytical vs. FEA Results Summary

### Cross-Sectional Analytical Results (Winkler–Bach Theory)

| Section | Location / Geometry | Area (\(\text{mm}^2\)) | Max Stress (\(\text{MPa}\)) | Factor of Safety (FOS) |
| :--- | :--- | :---: | :---: | :---: |
| **\(G\text{–}G'\)** | Load Application (Trapezoidal, pure tension) | \(1768.00\) | \(27.74\) | \(23.50\) |
| **\(H\text{–}H'\)** | Tip Transition (Circular, \(\varnothing 36\text{ mm}\), pure tension) | \(1017.88\) | \(48.19\) | \(13.52\) |
| **\(A\text{–}A'\)** | **Critical Curved Section** (Inner fiber tension) | \(3064.16\) | **\(105.33\)** | **\(6.19\)** |

*(At critical section \(A\text{–}A'\): centroid radius \(R = 64.81\text{ mm}\), neutral axis radius \(r_n = 57.38\text{ mm}\), eccentricity \(e = 7.43\text{ mm}\), and outer-fiber compressive stress \(\sigma_o = -47.34\text{ MPa}\).)*

### Analytical vs. Numerical (FEA) Comparison

| Metric | Analytical (Winkler–Bach) | 3D FEA Simulation (\(1\text{ mm}\) mesh) | Notes |
| :--- | :---: | :---: | :--- |
| **Peak Stress** | \(105.33\text{ MPa}\) (inner fiber) | **\(163.0\text{ MPa}\)** (Von Mises) | FEA captures 3D curvature & local fillet stress concentration |
| **Factor of Safety** | \(6.19\) | **\(4.00\)** | Well within safe operating limits under \(5\text{ ton}\) load |
| **Max Deformation** | — | **\(0.289\text{ mm}\)** (at tip) | Minimal deflection; reaction force (\(48,761\text{ N}\)) matches load |

---

## Visual Documentation

### 1. 2D Engineering Drawing & 3D CAD Model

| 2D Dimensioned Drawing | 3D Revolved & Lofted CAD Model |
| :---: | :---: |
| ![2D Drawing](images/2d_drawing-23.png) | ![CAD Model](images/cad_model-27.png) |

### 2. Analytical Stress Profile & FEA Contours

| Winkler–Bach Stress Distribution | Von Mises Stress (\(163\text{ MPa}\) max) |
| :---: | :---: |
| ![Winkler-Bach Stress Plot](images/winkler_bach_stress.png) | ![FEA Stress](images/fea-35.png) |

| Total Deformation (\(0.289\text{ mm}\) max) | Factor of Safety (\(4.0\) min) |
| :---: | :---: |
| ![FEA Deformation](images/fea-36.png) | ![FEA FOS](images/fea-37.png) |

---

## Repository Structure

```text
crane-hook-analysis/
├── .github/workflows/
│   └── ci.yml                          # Automated script verification workflow
├── analytical/
│   ├── winkler_bach.py                 # Analytical curved-beam stress solver
│   └── plot_stress.py                  # Stress distribution plotting script
├── cad/                                # CAD source files
├── docs/
│   └── Crane_Hook_Analysis_Report.pdf  # Complete B.Tech project report (41 pages)
├── fea/                                # FEA setup and simulation files
├── images/                             # CAD, FEA contours, and analytical plots
├── results/
│   └── analytical_output.txt           # Computed stress & FOS values
├── requirements.txt
└── README.md
```

> **Full Report:** Read the complete derivations, CAD dimensions, and methodology in [Crane Hook Analysis Report (PDF)](docs/Crane_Hook_Analysis_Report.pdf).

---

## How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd crane-hook-analysis
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the analytical solver and generate plots:**
   ```bash
   python analytical/winkler_bach.py
   python analytical/plot_stress.py
   ```

---

## Team & Supervision
* **Authors:** Tumati Sri Sasi Varun Reddy, Shiamani RaviShanker Gutte, Komma Abhishikit, Kompella Venkat Subramanyam
* **Supervisor:** Prof. Snehasish Bhattacharjee, Department of Mechanical Engineering, IIEST Shibpur
