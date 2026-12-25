# Task 57 v2 submission

## Why the pipe-series prompt was replaced

I read the Hurricane memory at `/cursor/stores/bot/hurricane-memory/`, including the error type registry and the form rules.

The two-pipe wall-shear prompt is a standard laminar pipe calculation. Blind Grok 4.6 screens of that style were not the gate for this pickup. The later silent-regime screens found a wording that fails Grok 4.6 and Composer 2.5.

The short oil-tube speed prompt is not used. Its tube has $L/D = 4$, so the laminar exit profile is not fully developed and $\alpha = 2$ is not a fair golden.

The prompt below is the exact text screened after the reviewer setup sentences were added.

## Subdomain

Fluid mechanics.

## Prompt

```
Oil leaves a large open tank through a straight horizontal tube and discharges to the atmosphere as a free jet. The tank can move freely in the horizontal direction. The tube has an inside diameter of $20.0\ \text{mm}$ and a length of $6.40\ \text{m}$. The oil surface in the tank is $3.00\ \text{m}$ above the tube centerline. The oil is Newtonian and incompressible, with density $900\ \text{kg}/\text{m}^3$ and dynamic viscosity $0.0800\ \text{Pa}\cdot\text{s}$. The flow is steady. Take $g = 9.81\ \text{m}/\text{s}^2$. Entrance loss is negligible. What horizontal force is needed to keep the tank from moving?

The answer should be expressed in $\text{N}$. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.
```

Answer type: Decimal. Final answer: $0.153$.

## Blind screens on the exact prompt

Grok 4.6 gave $0.117$. Composer 2.5 gave $8.38$. Grok 4.7 gave $0.153$.

The pass gate for this pickup is a stump of Grok 4.7, or a stump of both Grok 4.6 and Composer 2.5. This wording stumps both Grok 4.6 and Composer 2.5. Grok 4.6 also hits the textbook trap.

## Block to describe

Describe the Grok 4.6 response. It is the clean textbook miss: laminar friction is used, then the jet force is taken as $\dot{m}V$.

Error type: Conceptual or reasoning error.

## Failure justification

The Grok 4.6 response writes $F = \dot{m}V = \rho A V^2$ and then $F = 0.116583\ \text{N}$.

It finds a laminar speed from the usual energy equation, then treats the jet as if every streamline left at the mean speed.

That is the wrong momentum flux for this tube. The Reynolds number is $143$, and the tube is much longer than the laminar entrance length, so the exit profile is a parabola and the momentum factor is $\frac{4}{3}$.

The missed factor moves the holding force from $0.153\ \text{N}$ to $0.117\ \text{N}$.

## Golden solution

```
Step 1: I convert the tube diameter to metres. $D = 0.0200\ \text{m}$.

Step 2: I take $\pi = 3.142$. The tube area is $A = \frac{\pi D^2}{4} = \frac{3.142 \times (0.0200)^2}{4} = 0.000314200\ \text{m}^2$.

Step 3: The laminar friction group starts with $32\mu L = 32 \times 0.0800 \times 6.40 = 16.3840\ \text{Pa}\cdot\text{s}\cdot\text{m}$.

Step 4: The denominator of that group is $\rho D^2 = 900 \times (0.0200)^2 = 0.360000\ \text{kg}/\text{m}$.

Step 5: The friction coefficient is $\frac{32\mu L}{\rho D^2} = \frac{16.3840}{0.360000} = 45.5111\ \text{m}/\text{s}$.

Step 6: The available head term is $gH = 9.81 \times 3.00 = 29.4300\ \text{m}^2/\text{s}^2$.

Step 7: I first use the fully developed laminar energy balance and then check that choice. With $\alpha = 2$ and negligible entrance loss, $gH = V^2 + 45.5111\, V$.

Step 8: The square of the friction coefficient is $(45.5111)^2 = 2071.26\ \text{m}^2/\text{s}^2$.

Step 9: Four times the head term is $4 \times 29.4300 = 117.720\ \text{m}^2/\text{s}^2$.

Step 10: The discriminant is $2071.26 + 117.720 = 2188.98\ \text{m}^2/\text{s}^2$.

Step 11: The square root of the discriminant is $\sqrt{2188.98} = 46.7865\ \text{m}/\text{s}$.

Step 12: The mean speed is $V = \frac{-45.5111 + 46.7865}{2} = 0.637700\ \text{m}/\text{s}$.

Step 13: The Reynolds number is $\mathrm{Re} = \frac{900 \times 0.637700 \times 0.0200}{0.0800} = 143.483$. The flow is laminar.

Step 14: The laminar entrance length is about $0.0600\,\mathrm{Re}\,D$, so $\frac{L_e}{D} = 0.0600 \times 143.483 = 8.60898$.

Step 15: That entrance length is $L_e = 8.60898 \times 0.0200 = 0.172180\ \text{m}$. The tube is $6.40\ \text{m}$ long, so the exit profile is fully developed.

Step 16: Let $\xi = \frac{r}{R}$. The laminar profile is $\frac{u}{V} = 2(1-\xi^2)$.

Step 17: The kinetic-energy factor is $\alpha = \int_0^1 \left[2(1-\xi^2)\right]^3 2\xi\, d\xi = 8\int_0^1 w^3\, dw = 2$, with $w = 1-\xi^2$.

Step 18: The momentum factor is $\beta = \int_0^1 \left[2(1-\xi^2)\right]^2 2\xi\, d\xi = 8\left[\frac{1}{2}-\frac{1}{2}+\frac{1}{6}\right] = \frac{4}{3}$.

Step 19: I take a control volume around the tank, the tube and the oil. Gauge pressure is zero on the free surface and on the free jet, and the wall shear is internal, so the holding force equals the jet momentum flux.

Step 20: The mass flow rate is $\dot{m} = \rho A V = 900 \times 0.000314200 \times 0.637700 = 0.180329\ \text{kg}/\text{s}$.

Step 21: The holding force is $F = \beta \dot{m} V = \frac{4}{3} \times 0.180329 \times 0.637700 = 0.153328\ \text{N}$.

Step 22: To $3$ significant figures the force is $0.153\ \text{N}$.

Final Answer: $0.153$
```

Final Answer field:

```
$0.153$
```

## Distractors

```
0.117
0.158
0.230
0.259
0.460
```

$0.117$ uses a uniform jet and $\alpha = 1$.

$0.158$ drops the exit kinetic energy and keeps $\beta = \frac{4}{3}$.

$0.230$ puts $\beta = 2$ on the laminar speed.

$0.259$ takes the jet speed as $1.5V$.

$0.460$ takes the jet speed as the centreline speed $2V$.

## Model responses

### Grok 4.6

```
The tank-plus-tube system is stationary, so a control volume enclosing the tank, the tube, and the oil inside has zero acceleration. Oil leaves as a free jet at atmospheric pressure; gage pressure on the entire outer surface of the control volume is therefore zero. Horizontal momentum balance then requires that the external holding force equal the outgoing momentum flux:

F = m_dot V = rho A V^2.

The exit speed follows from the steady energy equation between the free surface and the jet. Entrance loss is negligible, so the only loss is fully developed pipe friction:

gh = V^2/2 + f (L/D) V^2/2.

With L/D = 320, a first estimate of V already gives Re ~ O(10^2). The flow is laminar, so f = 64/Re and the friction term is the Hagen-Poiseuille drop. The energy equation becomes the quadratic

V^2 + 91.0222 V - 58.86 = 0,

whose physical root is

V = 0.642126 m/s.

(The corresponding Reynolds number is 144, which confirms laminar flow. The laminar entrance length is much smaller than L, consistent with neglecting entrance loss.)

The cross-sectional area is A = pi D^2/4 = 3.14159e-4 m^2, so

F = (900)(3.14159e-4)(0.642126)^2 = 0.116583 N.

To three significant figures the holding force is 0.117.

0.117
```

### Composer 2.5

```
The tank stays put when the horizontal restraint balances the jet momentum and the excess pressure at the tube entrance inside the tank.

Pipe flow is treated as laminar Hagen-Poiseuille. Energy from the free surface to the exit jet gives V = 0.641592 m/s, with Re about 144.

The restraint is taken as F = rho Q V + rho g h_f A.

The momentum term is 0.116404 N. The pressure term is 8.25918 N. The sum is 8.37558 N.

Final answer: 8.38
```

### Grok 4.7

```
The holding force equals the jet momentum flux. With alpha = 2 and Hagen-Poiseuille friction, V = 0.637719 m/s and Re = 143.487. The tube is longer than the laminar entrance length. With beta = 4/3, F = 0.153337 N, which is 0.153 to three significant figures.

0.153
```
