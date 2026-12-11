# Aerospace Engineering

**An evolving Python laboratory for understanding how aircraft performance is modeled from first principles.**

This repository currently builds the aerodynamic performance chain from atmospheric density and drag polar analysis through thrust-required and climb-performance calculations. It combines reproducible computations with Matplotlib visualizations and detailed engineering notes.

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Matplotlib](https://img.shields.io/badge/Visualization-Matplotlib-11557C)](https://matplotlib.org/)
[![Topic](https://img.shields.io/badge/Topic-Aircraft%20Performance-0B6FA4)](#)
[![Status](https://img.shields.io/badge/Status-In%20Development-F59E0B)](#)

---

## Flight model at a glance

```mermaid
flowchart LR
    A[Aircraft Parameters] --> B[Atmospheric Density]
    A --> C[Drag Polar]
    B --> D[Thrust Required]
    C --> D
    D --> E[Excess Thrust]
    E --> F[Excess Power]
    F --> G[Rate of Climb]
    G --> H[Matplotlib Performance Curves]
```

The current model evaluates a 11 kN reference aircraft across the 40–160 m/s speed envelope.

| Parameter | Symbol | Value |
|---|---:|---:|
| Weight | $W$ | 11,000 N |
| Wing area | $S$ | 16.5 m² |
| Wingspan | $b$ | 10.9 m |
| Air density | $\rho$ | 1.225 kg/m³ |
| Zero-lift drag coefficient | $C_{D0}$ | 0.025 |
| Oswald efficiency | $e$ | 0.80 |
| Assumed thrust available | $T_A$ | 5,000 N |

---

## What it calculates

### 1. Atmospheric density

Models density variation with altitude using an exponential scale-height approximation:

$$
\rho(h)=\rho_0e^{-h/H}
$$

### 2. Drag polar

Builds the finite-wing parabolic drag polar:

$$
C_D=C_{D0}+kC_L^2
\qquad
k=\frac{1}{\pi e(AR)}
\qquad
AR=\frac{b^2}{S}
$$

### 3. Thrust required

Calculates the lift coefficient needed to balance weight, then separates parasite and induced drag:

$$
C_L=\frac{2W}{\rho V^2S}
$$

$$
D_0=qSC_{D0}
\qquad
D_i=qSkC_L^2
\qquad
T_R=D_0+D_i
$$

The result is the characteristic U-shaped thrust-required curve.

### 4. Climb performance

Converts excess thrust into excess power and rate of climb:

$$
T_\text{excess}=T_A-T_R
\qquad
P_\text{excess}=T_\text{excess}V
\qquad
ROC=\frac{P_\text{excess}}{W}
$$

### 5. Performance visualization

The climb module generates three Matplotlib figures:

- Thrust required vs. velocity
- Excess power vs. velocity
- Rate of climb vs. velocity

Within the modeled 10-point speed grid, the maximum sampled rate of climb is approximately **23.85 m/s at 80 m/s**.

---

## Repository map

| Path | Purpose |
|---|---|
| `Aircraft Performance/atmosphere.py` | Exponential atmospheric-density approximation |
| `Aircraft Performance/aircraftperformance.py` | Lift, drag, dynamic pressure, and L/D calculations |
| `Aircraft Performance/dragpolar.py` | Aspect ratio, induced-drag factor, and drag polar |
| `Aircraft Performance/thrustcalculator.py` | Required lift coefficient and thrust-required model |
| `Aircraft Performance/rateofclimb.py` | Excess thrust, excess power, climb rate, and plots |
| `Aircraft Performance/main.py` | Atmospheric-density and basic aircraft-performance example |
| `Lesson_4...Thrust_Required*.md` | Notes and worked thrust-required assignment |
| `Lesson_5...Climb_Performance*.md` | Notes and worked climb-performance assignment |
| `Lesson_6...Performance_Visualization*.md` | Matplotlib visualization notes |

---

## Quick start

Python 3 and Matplotlib are required.

```bash
python -m pip install matplotlib
```

Run the atmospheric-density demonstration:

```bash
cd "Aircraft Performance"
python atmosphere.py
```

Run the basic altitude performance model:

```bash
python main.py
```

Run thrust-required analysis:

```bash
python thrustcalculator.py
```

Run the climb-performance plots:

```bash
python rateofclimb.py
```

---

## Example workflow

The class modules are designed to pass results through a single physical analysis chain:

```python
from thrustcalculator import ThrustRequiredCalculator
from dragpolar import DragPolarCalculator
from rateofclimb import RateOfClimbCalculator

velocities = [40, 50, 60, 70, 80, 90, 100, 120, 140, 160]

thrust = ThrustRequiredCalculator(
    rho=1.225,
    velocities=velocities,
    wing_area=16.5,
    wingspan=10.9,
    parasite_drag_coeff=0.025,
    oswald_efficiency=0.80,
    weight=11000,
)

required_lift = thrust.calculate_required_lift_coefficient()

polar = DragPolarCalculator(
    wing_area=16.5,
    wingspan=10.9,
    zero_lift_drag_coef=0.025,
    oswald_eff=0.80,
    lift_coefficients=required_lift,
)

k = polar.calculate_induced_drag_factor()
required_thrust = thrust.calculate_total_thrust_required(k)

climb = RateOfClimbCalculator(
    thrust_available=5000,
    required_thrust=required_thrust,
    velocities=velocities,
    weight=11000,
)

print(climb.calc_rate_of_climb())
```

---

## Engineering insights

- **Low speed:** high required lift coefficient and dominant induced drag
- **High speed:** lower lift coefficient but rapidly increasing parasite drag
- **Minimum thrust:** where parasite and induced drag balance in the idealized parabolic model
- **Maximum climb rate:** the speed of maximum sampled excess power, not necessarily maximum excess thrust
- **Model resolution:** 40, 50, 60, … are discrete samples, not continuous flight-envelope evaluations

---

## Modeling assumptions

This is a learning-stage aircraft performance model, intentionally keeping the physics simple and visible:

- Steady, level or shallow-climb flight
- Constant weight and air density
- Constant zero-lift drag coefficient
- Constant Oswald efficiency
- Parabolic drag polar
- Constant thrust available of 5,000 N
- No compressibility, Reynolds-number, engine-lapse, or configuration effects

It is designed to teach the relationships between lift, drag, thrust, power, and climb—not to replace flight-test data or a certified aircraft performance tool.

---

## Learning notes

The repository includes detailed Markdown assignments covering:

- Thrust required and aircraft-performance fundamentals
- Excess thrust, excess power, and climb performance
- Matplotlib visualization and engineering-curve interpretation
- Python class design and structured result dictionaries
- Units, assumptions, validation checks, and numerical edge cases

Course notes and derivations are also available in `Course_001_Aircraft_Performance_Modeling_Study_Guide.pdf`.

---

## Project direction

The next natural stages are:

- Generate finer velocity grids with NumPy
- Add speed- and altitude-dependent thrust available
- Extend the atmospheric model beyond the exponential approximation
- Extract plotting from `main()` into a dedicated visualization module
- Export calculations and plots for reproducible reports
- Add automated tests for aerodynamic equations and model outputs

---

## License

No license is currently specified. A license can be added when the repository's intended reuse and distribution terms are decided.
