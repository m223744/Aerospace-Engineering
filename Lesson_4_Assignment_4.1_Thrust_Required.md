# Lesson 4 --- Assignment 4.1: Thrust Required and Aircraft Performance

## Assignment objectives

Build a Python model that calculates the thrust required for steady,
level flight across a range of airspeeds. Reuse the drag-polar model
developed earlier rather than duplicating aerodynamic calculations.

The assignment connects: - Aircraft weight and lift equilibrium -
Required lift coefficient - Dynamic pressure - Parasite and induced
drag - Total drag and thrust required

## 1. Physical model and assumptions

The reference aircraft is modeled with:

  Parameter                              Symbol     Value Unit
  ---------------------------- ---------------- --------- ---------------
  Weight                                  \(W\)    11,000 N
  Wing area                               \(S\)      16.5 m²
  Wingspan                                \(b\)      10.9 m
  Air density                    (`\rho`{=tex})     1.225 kg/m³
  Zero-lift drag coefficient          (C\_{D0})     0.025 dimensionless
  Oswald efficiency                       \(e\)      0.80 dimensionless
  Airspeeds                               \(V\)   40--160 m/s

The modeled airspeeds are:

`[40, 50, 60, 70, 80, 90, 100, 120, 140, 160] m/s`

The model assumes steady, level, unaccelerated flight in a
constant-density atmosphere. It also assumes constant aircraft weight,
constant zero-lift drag coefficient, constant Oswald efficiency, and a
parabolic drag polar. It does not model banking, maneuver load factor,
trim changes, compressibility, Reynolds-number effects, or engine thrust
availability.

For steady, level flight:

\[ L=W,`\qquad `{=tex}T_R=D \]

Lift balances weight, and the thrust required balances drag. This lets
the aircraft's weight determine the lift coefficient required at each
airspeed.

## 2. Required lift coefficient

The lift equation is:

\[ L=qSC_L \]

where dynamic pressure is:

\[ q=`\frac{1}{2}`{=tex}`\rho `{=tex}V\^2 \]

For level flight, set (L=W):

\[ W=`\frac{1}{2}`{=tex}`\rho `{=tex}V\^2SC_L \]

Rearranging gives:

\[ `\boxed{C_L=\frac{2W}{\rho V^2S}}`{=tex} \]

This is not an externally supplied lift-coefficient schedule. The model
calculates the lift coefficient required to support the aircraft's
weight at each airspeed.

### Physical interpretation

At fixed weight, wing area, and density, required (C_L) varies inversely
with the square of airspeed:

\[ C_L`\propto`{=tex}`\frac{1}{V^2}`{=tex} \]

A slower aircraft needs a higher lift coefficient to support the same
weight. A faster aircraft needs a lower lift coefficient because dynamic
pressure is greater.

## 3. Drag polar and induced drag factor

The finite-wing drag polar used in this assignment is:

\[ C_D=C\_{D0}+C\_{Di} \]

with:

\[ C\_{Di}=kC_L\^2 \]

The induced-drag factor is:

\[ k=`\frac{1}{\pi e AR}`{=tex} \]

and wing aspect ratio is:

\[ AR=`\frac{b^2}{S}`{=tex} \]

For the reference aircraft:

\[ AR=`\frac{10.9^2}{16.5}`{=tex}`\approx7.2006`{=tex} \]

\[ k=`\frac{1}{\pi(0.80)(7.2006)}`{=tex}`\approx0.05526`{=tex} \]

The zero-lift drag coefficient (C\_{D0}=0.025) is an input to the model.
It is not calculated from the lift coefficient.

The total drag coefficient at each speed is therefore:

\[ `\boxed{C_D=C_{D0}+kC_L^2}`{=tex} \]

## 4. Convert drag coefficients into forces

Drag force follows the same dynamic-pressure relationship used for lift:

\[ D=qSC_D \]

Substituting the drag polar:

\[ D=qS(C\_{D0}+kC_L\^2) \]

Separate the terms:

\[ D=D_0+D_i \]

Parasite drag force:

\[ `\boxed{D_0=qSC_{D0}}`{=tex} \]

Induced drag force:

\[ `\boxed{D_i=qSkC_L^2}`{=tex} \]

The induced-drag coefficient (C\_{Di}) is dimensionless; induced drag
force (D_i) is measured in newtons. Keeping coefficient and force
distinct prevents a common units and interpretation error.

### Equivalent induced-drag expression

Using the required lift coefficient:

\[ C_L=`\frac{W}{qS}`{=tex} \]

Substitute into (D_i=qSkC_L\^2):

\[ D_i=qSk`\left`{=tex}(`\frac{W}{qS}`{=tex}`\right`{=tex})\^2 \]

Simplifying:

\[ `\boxed{D_i=\frac{kW^2}{qS}
=\frac{2kW^2}{\rho V^2S}}`{=tex} \]

This is algebraically equivalent to the coefficient-based calculation.
It is not a different physical model.

## 5. Total thrust required

In steady, level, unaccelerated flight:

\[ T_R=D \]

Therefore:

\[ `\boxed{T_R=D_0+D_i}`{=tex} \]

At fixed weight, density, wing area, and drag-polar parameters: -
Parasite drag increases approximately with (V\^2). - Induced drag
decreases approximately with (1/V\^2).

The sum produces the familiar U-shaped thrust-required curve.

At the theoretical minimum of this parabolic model, parasite and induced
drag forces are equal. For the supplied aircraft, this occurs near 39.8
m/s, with minimum thrust required of approximately 817.7 N. The lowest
sampled speed, 40 m/s, is close to that minimum.

## 6. Reference results

Approximate reference values using the stated inputs:

  --------------------------------------------------------------------------
     Speed (m/s) Required (C_L)  Parasite drag   Induced drag         Thrust
                                           (N)            (N)   required (N)
  -------------- -------------- -------------- -------------- --------------
              40         0.6803         404.25         413.49         817.74

              50         0.4354         631.64         264.63         896.28

              60         0.3023         909.56         183.77       1,093.34

              70         0.2221       1,238.02         135.02       1,373.03

              80         0.1701       1,617.00         103.37       1,720.37

              90         0.1344       2,046.52          81.68       2,128.19

             100         0.1088       2,526.56          66.16       2,592.72

             120         0.0756       3,638.25          45.94       3,684.19

             140         0.0555       4,952.06          33.75       4,985.82

             160         0.0425       6,468.00          25.84       6,493.84
  --------------------------------------------------------------------------

Values are rounded; small differences can arise from intermediate
rounding.

## 7. Coding architecture and takeaways

The assignment used two cooperating calculation classes:

-   `ThrustRequiredCalculator` calculates required lift coefficient,
    dynamic pressure, parasite drag, induced drag, and total thrust
    required.
-   `DragPolarCalculator` calculates wing aspect ratio, induced-drag
    factor, and drag coefficients.

The main program coordinates the data flow:

1.  Define aircraft parameters and velocity samples.
2.  Ask the thrust calculator for required lift coefficients.
3.  Pass those coefficients to the drag-polar calculator.
4.  Obtain the induced-drag factor.
5.  Pass that factor back to the thrust calculator.
6.  Calculate total thrust required.

This division keeps each class focused on a specific responsibility and
avoids duplicating formulas.

Additional programming lessons: - Store scalar aircraft properties such
as aspect ratio and (k) as scalars rather than unnecessary one-element
or repeated lists. - Calculate reusable quantities once when
practical. - Reset result lists before appending new calculations, so
repeated method calls do not duplicate old results. - Keep units
alongside result values to make engineering outputs easier to inspect. -
Be careful when using `zip()`: it stops at the shortest input iterable,
which can silently hide mismatched list lengths.

## 8. Validation checks

Useful checks for this model include:

-   Wing area, density, and airspeed must be positive.
-   Wingspan and Oswald efficiency must be positive.
-   Required lift coefficient should decrease as airspeed increases.
-   Parasite drag should increase with airspeed in this
    constant-coefficient model.
-   Induced drag should decrease with airspeed for fixed weight and
    density.
-   Total thrust required should equal parasite drag plus induced drag.
-   The drag coefficients must be dimensionless; drag forces and thrust
    must be in newtons.

## 9. Scope and limitations

This model is a useful subsonic-style conceptual performance model, not
a complete aircraft aerodynamic database. A real aircraft's (C\_{D0}),
Oswald efficiency, and drag polar can vary with configuration, Mach
number, Reynolds number, and other effects. The parabolic polar becomes
less accurate near stall and outside its intended operating range.

The assignment calculates thrust required. It does not establish whether
the engine can provide that thrust. That comparison belongs to the
subsequent climb-performance and thrust-available work.
