# Task 47 slot (v2 pickup), picture task: fluence rate on the axis of a disk source

Picture: `task47v2_diagram.png` (made by `make_diagram.py`). Check script: `verify_task47v2.py`.

## Subdomain

Nuclear Engineering, radiation sources and fluence. If the form list has no nuclear entry, use Mechanical Engineering.

## Prompt

The picture shows a calibration fixture. A thin circular source sits on a backing plate, and a small detector P faces it. The activity is spread uniformly over the active disk. The detector face lies on the axis of the disk. The source emits particles isotropically. The space between the source and the detector is empty, so there is no attenuation and no scatter. The source activity is $3.60\ \text{GBq}$. What is the particle fluence rate at P?

The answer should be expressed in $10^{11}\ \text{m}^{-2}\ \text{s}^{-1}$. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.

## Answer type

Decimal.

## Final Answer field

```
$4.96$
```

## Image description

The picture has two views of a calibration fixture, with a title at the top and a note that dimensions are in mm.

The left view is a front view. A hatched circular disk sits inside a thin outer ring. Crossed centre lines mark the middle of the disk. A label under the disk reads "Active disk". A horizontal dimension under that label gives the disk diameter as $40.0$.

The right view is a side view. On the left of this view a vertical backing plate carries the active disk on its right face. The disk is drawn as a thin hatched strip. A dashed centre line runs to the right from the middle of the disk. A small rectangular detector sits on that centre line, and a dot marks the detector face that looks toward the disk. The detector is labelled "Detector P". A horizontal dimension under the gap gives the distance from the disk face to the detector face as $20.0$. A vertical dimension to the right of the detector gives the disk diameter as $40.0$. A note under the side view says that the detector face lies on the disk axis and that the active layer is the hatched disk.

## Golden solution

Step 1: From the picture the active disk has a diameter of $40.0\ \text{mm}$, so its radius is $R = 20.0\ \text{mm} = 0.0200000\ \text{m}$. The detector face sits $20.0\ \text{mm}$ from the disk face, so the axial distance is $d = 0.0200000\ \text{m}$.

Step 2: The activity is $A = 3.60\ \text{GBq} = 3.60000 \times 10^{9}\ \text{Bq}$. Spread uniformly over the disk, the activity per unit area is
$$\sigma = \frac{A}{\pi R^{2}} = \frac{3.60000 \times 10^{9}}{\pi \times (0.0200000)^{2}} = 2.86479 \times 10^{12}\ \text{m}^{-2}\ \text{s}^{-1}.$$

Step 3: The disk radius equals the standoff, so a point-source model does not hold. Each surface element is at its own distance from P. Take a ring of radius $\rho$ and width $d\rho$. Its activity is $\sigma \cdot 2\pi\rho\, d\rho$, and every point on the ring is at distance $\sqrt{d^{2}+\rho^{2}}$ from P.

Step 4: With isotropic emission and no attenuation, the fluence rate at P is
$$\phi = \int_{0}^{R} \frac{\sigma \cdot 2\pi\rho\, d\rho}{4\pi (d^{2}+\rho^{2})} = \frac{\sigma}{2} \int_{0}^{R} \frac{\rho\, d\rho}{d^{2}+\rho^{2}}.$$

Step 5: The integral is $\frac{1}{2}\ln(d^{2}+R^{2}) - \frac{1}{2}\ln(d^{2})$, so
$$\phi = \frac{\sigma}{4} \ln\left(1+\frac{R^{2}}{d^{2}}\right).$$

Step 6: Here $R/d = 1.00000$, so
$$\phi = \frac{2.86479 \times 10^{12}}{4} \ln(2) = 7.16197 \times 10^{11} \times 0.693147 = 4.96430 \times 10^{11}\ \text{m}^{-2}\ \text{s}^{-1}.$$

Step 7: In the requested unit that is $4.96430$. To 3 significant figures the answer is $4.96$.

Final Answer: $4.96$

## Distractors

```
$7.16$
$9.93$
$2.88$
$1.79$
$3.58$
```

- $7.16$: treats the whole activity as a point source at the disk centre and uses $A/(4\pi d^{2})$.
- $9.93$: uses $\frac{\sigma}{2}\ln(1+R^{2}/d^{2})$ and drops the factor $1/2$ from the ring integral.
- $2.88$: reads the $40.0\ \text{mm}$ diameter as a radius.
- $1.79$: puts the point source at the far rim, with distance $d+R$.
- $3.58$: takes half of the point-source value.

## Trap answer

$7.16$

## Error type

Implicitly broken approximation: the point-source inverse-square formula is used where the disk radius equals the standoff.

## Failure justification (draft until a platform block is picked)

The mistake is in the step that turns activity into fluence rate. The response reads the $40.0\ \text{mm}$ disk and the $20.0\ \text{mm}$ gap, then writes $\phi = A/(4\pi d^{2})$ and reports $7.16$.

That formula holds when every bit of activity sits at one distance from P. Here the activity is spread over a disk whose radius equals the standoff. A ring near the rim is farther from P than the centre, so it contributes less than the point-source formula assigns to it.

The integral over the disk gives $4.96$ in the requested unit. The point-source value is $44\%$ high.

## Fairness check

The prompt states uniform activity, isotropic emission, an empty gap, and a detector on the axis. The picture gives both lengths needed for the disk integral. A reader who uses the point-source formula is applying a model whose geometric condition fails on the drawing. A reader who integrates the disk reaches $4.96$ by hand. The two values differ by $44\%$, so the 3 significant figure answers cannot be confused.

The figure is a plain two-view fixture drawing. Labels are large, dimensions are written as numbers, and nothing has to be counted or measured off the page.

## Why this does not repeat the registry

The live Task 47 slot already used rotor growth and a lumped lightning model. Those types are dead. The v3 writer list also keeps off transmission-line models, target burn-up, thin versus thick walls, saturation, and stability. This item is a disk-source fluence integral. It is not a wave or travel-time model, not burn-up, and not a wall-thickness formula. The local Claude session hit its spend limit before any v3 candidate was written, so this package fills the empty hunt.

## Notes (not for the form)

- Local repo `cloud-agents` had no Hurricane files. The registry, picture claims, Task 47 notes, and v3 writer script were read from OneDrive.
- v3 `hunt/gs/*/gen.txt` files only contain the monthly spend-limit message. No candidate problems were available to screen.
- `verify_task47v2.py` checks the closed form against a 200000-ring sum and locks the 3 significant figure values $4.96$ and $7.16$.
- Platform models were not run from this environment.
