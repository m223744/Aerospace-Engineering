# Lesson 6 --- Assignment 6.1: Aircraft Performance Visualization

## Assignment objectives

Use Matplotlib to visualize calculated aircraft performance results from
the previous assignments. The goal is to move from reading numerical
tables to interpreting engineering trends and performance curves.

The assignment produces three plots: 1. Thrust required versus velocity
2. Excess power versus velocity 3. Rate of climb versus velocity

The plots use results calculated by the existing aircraft performance
classes. They do not manually enter or independently recalculate the
data.

## 1. Data and model context

The plots use the same reference aircraft and speed samples as the
previous assignments:

  Parameter                       Value Unit
  ---------------------------- -------- ---------------
  Weight                         11,000 N
  Wing area                        16.5 m²
  Wingspan                         10.9 m
  Air density                     1.225 kg/m³
  Zero-lift drag coefficient      0.025 dimensionless
  Oswald efficiency                0.80 dimensionless
  Assumed thrust available        5,000 N

Velocity samples:

`[40, 50, 60, 70, 80, 90, 100, 120, 140, 160] m/s`

The thrust-required curve comes from the aerodynamic and drag-polar
model. Excess power and rate of climb come from the climb-performance
model.

## 2. Plot 1 --- Thrust required versus velocity

The vertical axis is thrust required, in newtons. The horizontal axis is
velocity, in meters per second.

The underlying model is:

\[ T_R=D_0+D_i \]

Parasite drag grows approximately with the square of velocity:

\[ D_0=`\frac{1}{2}`{=tex}`\rho `{=tex}V\^2SC\_{D0} \]

For fixed weight, density, wing area, and induced-drag factor, induced
drag decreases approximately with the inverse square of velocity:

\[ D_i=`\frac{2kW^2}{\rho V^2S}`{=tex} \]

The combination produces a U-shaped thrust-required curve.

### Physical interpretation

At low speed, dynamic pressure is relatively low, so the aircraft must
fly at a higher lift coefficient to support its weight. This increases
induced drag.

At high speed, the lift coefficient required is lower, reducing induced
drag. However, parasite drag rises rapidly with dynamic pressure.
Eventually parasite drag dominates and total thrust required increases.

The bottom of the idealized U-shaped curve represents minimum thrust
required for this model. The reference aircraft's theoretical minimum is
near 39.8 m/s. Since the first sampled speed is 40 m/s, the plotted
sample points begin close to that minimum.

## 3. Plot 2 --- Excess power versus velocity

The vertical axis is excess power, in watts. The horizontal axis is
velocity, in meters per second.

The equation is:

\[ P\_{`\text{excess}`{=tex}}=(T_A-T_R)V \]

The model assumes constant thrust available of 5,000 N, so excess thrust
is the difference between 5,000 N and the thrust-required curve.

### Physical interpretation

Multiplying excess thrust by velocity changes the curve's shape. The
speed with the greatest excess thrust does not necessarily provide the
greatest excess power.

Excess power is the power margin available for climbing (within the
assumptions of the simplified model). Its maximum identifies the best
rate-of-climb condition when aircraft weight is constant.

At speeds where thrust required exceeds thrust available, excess power
becomes negative.

## 4. Plot 3 --- Rate of climb versus velocity

The vertical axis is rate of climb, in meters per second. The horizontal
axis is velocity, in meters per second.

The assignment uses:

\[ ROC=`\frac{P_{\text{excess}}}{W}`{=tex} \]

or:

\[ ROC=`\frac{(T_A-T_R)V}{W}`{=tex} \]

### Why the excess-power and rate-of-climb curves have the same shape

Weight is constant in this assignment. Dividing every excess-power value
by the same positive constant changes the vertical scale but not the
location or shape of the curve's peaks and valleys.

Therefore: - Maximum excess power occurs at the same sampled speed as
maximum rate of climb. - Zero excess power corresponds to zero rate of
climb. - Negative excess power corresponds to negative rate of climb in
the simplified model.

The reference data has its maximum sampled excess power and rate of
climb at 80 m/s.

## 5. Reference results

Approximate values used to produce the plots:

  -----------------------------------------------------------------------
     Velocity (m/s)   Thrust required  Excess power (W)     Rate of climb
                                  (N)                               (m/s)
  ----------------- ----------------- ----------------- -----------------
                 40            817.74           167,290             15.21

                 50            896.28           205,186             18.65

                 60          1,093.34           234,400             21.31

                 70          1,373.03           253,888             23.08

                 80          1,720.37           262,370             23.85

                 90          2,128.19           258,463             23.50

                100          2,592.72           240,728             21.88

                120          3,684.19           157,897             14.35

                140          4,985.82             1,985              0.18

                160          6,493.84          -239,015            -21.73
  -----------------------------------------------------------------------

These are discrete samples. The maximum in the table is the maximum
among the sampled velocities; a finer velocity grid could reveal a
slightly different continuous-speed maximum.

## 6. Matplotlib implementation concepts

The plotting module is imported with:

``` python
import matplotlib.pyplot as plt
```

A basic plot follows this pattern:

``` python
plt.figure()
plt.plot(velocities, values, marker="o")
plt.xlabel("Velocity (m/s)")
plt.ylabel("Quantity (units)")
plt.title("Quantity vs. Velocity")
plt.grid(True)
plt.show()
```

Important components: - `plt.figure()` creates a separate figure. -
`plt.plot(x, y)` plots paired data. - `marker="o"` makes each discrete
sample visible. - `xlabel()` and `ylabel()` identify the axes and
units. - `title()` describes the plot. - `grid(True)` makes values
easier to estimate. - `show()` displays the figures.

The implementation uses three separate figures and a single `plt.show()`
call to display them.

## 7. Software architecture takeaways

The plotting code belongs in the main program or a separate
visualization module, rather than inside the aerodynamic calculation
classes.

This separation is valuable: - Calculation classes produce engineering
results. - The main program coordinates the model. - Plotting code
presents the results.

The same calculated data can then be printed, plotted, exported, or
passed to another analysis without tying the physics model to one output
format.

A useful next refinement is to read plotted values directly from the
structured results dictionary, so the results object remains the single
source of truth.

## 8. Sampling and numerical resolution

The velocity values are discrete samples. Matplotlib connects adjacent
points with line segments, but those segments do not mean the model was
evaluated at every intermediate speed.

A coarse sample grid can miss the true maximum or minimum between
points. For example, the highest sampled rate of climb is at 80 m/s, but
the exact maximum of the continuous model may lie between two sampled
speeds.

A finer velocity grid improves the resolution of the plotted curve.
NumPy can later generate and manage such arrays efficiently. Higher
sampling resolution does not make the physical model more accurate if
the model assumptions themselves are inadequate.

## 9. Validation and interpretation checks

After generating the plots, check that: - All three plots use the same
velocity samples on the horizontal axis. - Each plotted series has the
same number of values as the velocity array. - Axis labels include
correct units. - Thrust required has the expected U-shaped trend over
the modeled range. - Excess power and rate of climb have the same shape
because weight is constant. - The maximum sampled rate of climb
coincides with the maximum sampled excess power. - Negative excess power
at the high-speed end produces negative modeled rate of climb.

## 10. Scope and limitations

These plots visualize the simplified models from Assignments 4.1 and
5.1. They do not add new aerodynamic fidelity. In particular, the
constant thrust-available assumption is not a realistic engine model
across all speeds and altitudes.

The straight lines between sampled points are visual interpolation, not
additional simulation results. A more realistic performance envelope
requires a better thrust-available model, a broader operating-condition
model, and sufficient numerical resolution.

This assignment completes the first visualization stage of the aircraft
performance project. The next stage will make thrust available vary with
atmospheric conditions and compare available and required power.
