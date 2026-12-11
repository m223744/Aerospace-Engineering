# Lesson 5 --- Assignment 5.1: Climb Performance and Rate of Climb

## Assignment objectives

Extend the thrust-required model to estimate climb performance by
calculating: - Excess thrust - Excess power - Rate of climb

The key engineering idea is that an aircraft climbs when its available
propulsive power exceeds the power required to overcome drag in the
modeled flight condition.

## 1. Aircraft and model inputs

The reference aircraft and operating conditions are:

  Parameter                              Symbol     Value Unit
  ---------------------------- ---------------- --------- ---------------
  Weight                                  \(W\)    11,000 N
  Wing area                               \(S\)      16.5 m²
  Wingspan                                \(b\)      10.9 m
  Air density                    (`\rho`{=tex})     1.225 kg/m³
  Zero-lift drag coefficient          (C\_{D0})     0.025 dimensionless
  Oswald efficiency                       \(e\)      0.80 dimensionless
  Thrust available                        (T_A)     5,000 N
  Airspeeds                               \(V\)   40--160 m/s

The velocity samples are:

`[40, 50, 60, 70, 80, 90, 100, 120, 140, 160] m/s`

For this introductory assignment, thrust available is assumed constant
at 5,000 N across the speed range. This deliberately simplified
assumption isolates the relationship between thrust required, excess
power, and climb performance.

The thrust-required values are supplied by the previous assignment's
model.

## 2. Excess thrust

Excess thrust is the difference between thrust available and thrust
required:

\[ `\boxed{T_{\text{excess}}=T_A-T_R}`{=tex} \]

Interpretation: - Positive excess thrust means available thrust exceeds
the thrust required for the modeled condition. - Zero excess thrust
means available and required thrust are equal. - Negative excess thrust
means the engine cannot supply the thrust required to maintain that
modeled level-flight condition.

Excess thrust alone does not determine rate of climb. The airspeed at
which it is available also matters.

## 3. Excess power

Power is the rate of doing work. For thrust acting along the direction
of motion:

\[ P=TV \]

Thus the excess power is:

\[ `\boxed{P_{\text{excess}}=(T_A-T_R)V}`{=tex} \]

Equivalently:

\[ P\_{`\text{excess}`{=tex}}=T\_{`\text{excess}`{=tex}}V \]

Units:

\[
`\mathrm{N}`{=tex}`\cdot`{=tex}`\mathrm{m/s}`{=tex}=`\mathrm{W}`{=tex}
\]

Therefore, excess power is measured in watts, not joules. A joule is a
unit of energy; a watt is one joule per second.

### Why maximum excess thrust and maximum excess power differ

Excess power is excess thrust multiplied by velocity. A lower
excess-thrust value at a higher speed can produce more excess power than
a larger excess-thrust value at a lower speed.

Consequently, the speed for maximum excess power is not generally the
speed for maximum excess thrust.

## 4. Rate of climb

In the simplified shallow-climb approximation, the rate of climb is:

\[ `\boxed{ROC=\frac{P_{\text{excess}}}{W}}`{=tex} \]

Substitute the excess-power equation:

\[ `\boxed{ROC=\frac{(T_A-T_R)V}{W}}`{=tex} \]

The units reduce to:

\[ `\frac{\mathrm{W}}{\mathrm{N}}`{=tex}
=`\frac{\mathrm{N}\cdot\mathrm{m/s}}{\mathrm{N}}`{=tex}
=`\mathrm{m/s}`{=tex} \]

A positive result indicates climb capability under the model; zero
indicates no excess power; a negative result indicates a power deficit
relative to the modeled level-flight requirement.

### Physical interpretation

Aircraft weight is the rate at which excess power can increase
gravitational potential energy. Since:

\[ P\_{`\text{excess}`{=tex}}=W`\cdot `{=tex}ROC \]

a heavier aircraft needs more excess power to achieve the same rate of
climb. At constant weight, rate of climb has exactly the same shape as
the excess-power curve; it is that curve divided by a constant.

## 5. Reference calculations

Using the thrust-required results from Assignment 4.1 and constant
thrust available of 5,000 N:

  --------------------------------------------------------------------------
  Velocity (m/s)         Thrust  Excess thrust   Excess power      ROC (m/s)
                   required (N)            (N)            (W) 
  -------------- -------------- -------------- -------------- --------------
              40         817.74       4,182.26        167,290          15.21

              50         896.28       4,103.72        205,186          18.65

              60       1,093.34       3,906.66        234,400          21.31

              70       1,373.03       3,626.97        253,888          23.08

              80       1,720.37       3,279.63        262,370          23.85

              90       2,128.19       2,871.81        258,463          23.50

             100       2,592.72       2,407.28        240,728          21.88

             120       3,684.19       1,315.81        157,897          14.35

             140       4,985.82          14.18          1,985           0.18

             160       6,493.84      -1,493.84       -239,015         -21.73
  --------------------------------------------------------------------------

Rounded reference values. The maximum sampled rate of climb occurs at 80
m/s, at approximately 23.85 m/s. This is the maximum among the discrete
speeds tested, not proof of the exact continuous-speed maximum.

At 160 m/s, thrust required exceeds the assumed available thrust. The
negative excess power and negative rate of climb are mathematical
indications that the aircraft cannot maintain level flight at that speed
under these assumptions.

## 6. Important distinction: thrust versus power

Thrust is a force, measured in newtons. Power is the rate at which work
is done, measured in watts.

The model illustrates why climb performance is fundamentally a power
question: - Excess thrust measures the remaining force margin. - Excess
power measures the rate at which that force margin can do work at the
current speed. - Rate of climb measures the rate of gain in altitude.

The maximum rate of climb occurs where excess power is greatest, not
necessarily where excess thrust is greatest.

## 7. More complete climb equations and approximation limits

The assignment uses:

\[ ROC`\approx`{=tex}`\frac{(T_A-T_R)V}{W}`{=tex} \]

This is a useful shallow-climb approximation. In a more complete
steady-climb force balance, with flight-path angle (`\gamma`{=tex}):

\[ T-D-W`\sin`{=tex}`\gamma=0`{=tex} \]

\[ L=W`\cos`{=tex}`\gamma`{=tex} \]

and vertical speed is:

\[ V_v=V`\sin`{=tex}`\gamma`{=tex} \]

The assignment does not solve these coupled equations. It approximates
the climb angle as small and uses the level-flight thrust-required model
as the drag estimate.

A more complete aircraft performance model would also account for thrust
available changing with airspeed, altitude, engine operating condition,
and possibly temperature and configuration.

## 8. Coding architecture and takeaways

`RateOfClimbCalculator` receives: - Thrust available - Thrust required
values from the existing thrust-required model - Velocity samples -
Aircraft weight

It then calculates excess thrust, excess power, and rate of climb.

This is a deliberate reuse of earlier work. The climb calculator should
not independently recalculate lift coefficient or drag when those values
are already represented in the thrust-required result. Each class has a
focused responsibility.

### Scalar and list handling in the results printer

The results dictionary contains both scalar values (such as weight and
constant thrust available) and lists (such as velocity and calculated
thrust required).

The print method creates temporary display columns: - List-valued
results are used as supplied. - Scalar values are repeated for the
number of velocity samples. - `zip(*print_data)` transposes those
columns into printable rows.

This is a presentation-only transformation. The underlying physical
inputs remain scalars.

A further robustness improvement is to validate that all list-valued
results have the expected number of samples. Python's `zip()` silently
truncates to the shortest iterable, so mismatched arrays can otherwise
produce incomplete output without an error.

### Other programming takeaways

-   Use list comprehensions to express element-wise calculations
    clearly.
-   Use `zip()` when pairing corresponding velocity and excess-thrust
    samples.
-   Keep result units accurate: excess power is W and rate of climb is
    m/s.
-   Separate calculation logic from printing and plotting logic.
-   Validate related input-array lengths before performing calculations.

## 9. Assumptions, limitations, and validation

Assumptions: - Constant thrust available of 5,000 N at every modeled
speed. - Constant aircraft weight and air density. - Thrust-required
values come from the steady, level-flight drag model. - Shallow-climb
approximation for rate of climb. - No engine lapse, altitude effects,
acceleration, turns, or configuration changes.

Validation checks: - Excess thrust must equal available thrust minus
required thrust. - Excess power must equal excess thrust times
velocity. - Rate of climb must equal excess power divided by weight. -
Positive excess power should produce positive rate of climb. - Negative
excess power should produce negative rate of climb under this
approximation. - Maximum rate of climb and maximum excess power should
occur at the same speed when weight is constant.

## 10. Engineering significance

This assignment completes the first climb-performance model in the
course. It establishes the relationship between force margin, power
margin, and vertical performance.

The next step is to replace the constant-thrust assumption with a
simplified thrust-available model and compare power available with power
required. That will move the simulator toward a more realistic
performance envelope.
