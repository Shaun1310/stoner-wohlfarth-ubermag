# Stoner-Wohlfarth Model: Micromagnetic Simulation with Ubermag

Simulation of magnetic hysteresis in a single-domain ferromagnetic particle, studying how loop shape and coercivity change with the angle φ between the applied field and the easy axis.

## Overview

The Stoner-Wohlfarth model describes magnetisation reversal by coherent rotation, where all magnetic moments in a single-domain particle rotate together. This project simulates an ellipsoidal particle using [Ubermag](https://ubermag.github.io/) with the OOMMF calculator, sweeping φ from 0° to 90° in steps of 10°.

## Theory

In the analytical model, the energy density is the sum of uniaxial anisotropy and Zeeman terms:

$$E = K\sin^2\theta - \mu_0 M_s H \cos(\phi - \theta)$$

where θ is the angle between the magnetisation and the easy axis. The micromagnetic simulation also includes exchange and demagnetisation energies, so the particle's shape contributes to the effective anisotropy.

## Simulation parameters

| Parameter | Value |
|---|---|
| Simulation box | 20 × 20 × 20 nm³ |
| Cell size | 1 × 1 × 1 nm³ |
| Particle semi-axes | a = 9 nm, b = c = 3 nm |
| Saturation magnetisation, Ms | 8 × 10⁵ A/m |
| Exchange constant, A | 1.1 × 10⁻¹¹ J/m |
| Anisotropy constant, K | 0.6 × 10⁶ J/m³ |
| Easy axis | x |
| Damping, α | 0.5 |
| Field sweep | +10 T to −10 T and back (μ₀H) |
| Field steps per branch | 101 for 0°, 1001 for 10° to 90° |

The initial magnetisation is along x for 0° to 80°, and along y for 90°.

## Installation

```bash
conda env create -f environment.yml
conda activate stoner-wohlfarth
jupyter lab
```

## Usage

The simulation is in [`stoner_wohlfarth.py`](stoner_wohlfarth.py). To see the plots, paste the script into a Jupyter notebook cell and run it. Each field angle is saved to its own CSV file (`0.csv` to `90.csv`). These output files are not included in this repository.

## Results

The full report, with the hysteresis loops, is in [`shaun_sw.pdf`](shaun_sw.pdf).

Coercivity read from the plot in the report, compared with an analytical Stoner-Wohlfarth estimate:

| φ (degrees) | 0 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 |
|---|---|---|---|---|---|---|---|---|---|---|
| Simulation μ₀Hc (mT) | 3770 | 1230 | 1050 | 950 | 905 | 890 | 790 | 580 | 310 | 0 |
| Analytical μ₀Hc (mT) | 1839 | 1239 | 1055 | 964 | 924 | 905 | 796 | 591 | 314 | 0 |

- Coercivity decreases as the field moves away from the easy axis.
- The loop changes from rectangular to progressively rounded, with no coercivity at 90°.
- From 10° to 80°, the simulation agrees with the analytical estimate to within about 2 %.

### Analytical estimate

The particle is treated as a smooth prolate spheroid, with demagnetising factors N_a ≈ 0.109 (long axis) and N_b ≈ 0.446 (short axes). The effective anisotropy field combines the crystal and shape terms:

$$\mu_0 H_K = \frac{2K}{M_s} + \mu_0 M_s (N_b - N_a) \approx 1.84\ \text{T}$$

The reduced switching field is

$$h_{sw} = \left(\cos^{2/3}\phi + \sin^{2/3}\phi\right)^{-3/2}$$

and the coercivity is H_c = H_K h_sw for φ ≤ 45°, and H_c = H_K sin φ cos φ for φ > 45°.

### Note on 0°

The simulated value at 0° is about twice the analytical one. A likely cause is that the initial magnetisation and the field are exactly collinear, leaving no torque to start the reversal. This has not been tested yet; a small field misalignment (for example 0.5°) would test it.

### Corrections to the report figures

- The field and coercivity axes are labelled T. The values are in **mT**.
- The normalised magnetisation (M/Ms) has no unit, so the "(A/m)" on that axis should be ignored.

## Author

**Shaun Shoby**
MSc Physics, Department of Physics
Cochin University of Science and Technology
