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

Run the simulation notebook or script. Each field angle is saved to its own CSV file (`0.csv` to `90.csv`).

## Results

Approximate coercivity values, read from the plot in the report:

| φ (degrees) | 0 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 |
|---|---|---|---|---|---|---|---|---|---|---|
| μ₀Hc (mT) | 3770 | 1230 | 1050 | 950 | 905 | 890 | 790 | 580 | 310 | 0 |

- Coercivity decreases as the field moves away from the easy axis.
- The loop changes from rectangular to progressively rounded, with no coercivity at 90°.
- The 10° to 80° values follow the trend expected from the Stoner-Wohlfarth model.

**Note on 0°:** the value at 0° is much higher than the model's trend predicts. A likely cause is that the initial magnetisation and the field are exactly collinear, leaving no torque to start the reversal. A small field misalignment (for example 0.5°) should be used to test this.

## Author

**Shaun Shoby**
MSc Physics, Department of Physics
Cochin University of Science and Technology
