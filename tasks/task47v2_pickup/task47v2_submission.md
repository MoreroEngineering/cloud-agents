# Task 47 slot (v2 pickup), picture task: particles leaving a slanted bore

Picture: `task47v2_diagram.png` (made by `make_diagram.py`). Check script: `verify_task47v2.py`.

## Subdomain

Nuclear Engineering. The answer is a particle exit rate through a shield bore.

## Prompt

The picture shows a shield wall with a slanted bore. A point source sits on the bore axis at the inner face. Its activity is $4.80\ \text{GBq}$. The source emits particles isotropically. The wall absorbs every particle that reaches it. There is no scatter, and the bore is empty. How many particles leave the wall each second through the opening on the outer face?

The answer should be expressed in $10^{6}\ \text{s}^{-1}$. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.

## Answer type

Decimal.

## Final Answer field

```
$3.95$
```

## Image description

The picture is a section through a shield wall. A note says that the dimensions are in $\text{mm}$.

The wall is a rectangle. The left side is labelled $\text{Inner face}$. The right side is labelled $\text{Outer face}$. A horizontal dimension under the wall gives the wall thickness as $160.0$. The extension lines of that dimension drop from the inner face and from the outer face.

A bore runs through the wall from the inner face to the outer face. The label inside the bore reads $\text{Bore}$. The bore is straight, and its axis rises from left to right. A dashed line runs along that axis. The axis crosses the inner face and continues a short way past the outer face.

A black dot sits on the inner face, on the bore axis. The label under the dot reads $\text{Source}$.

A second dashed line runs left from the source, square to the inner face. That line is the face normal. An arc joins the face normal and the bore axis, to the left of the inner face. The angle on that arc is $40.0^\circ$.

Outside the outer face, a dimension crosses the bore square to the bore axis. That dimension gives the bore diameter as $24.0$. The extension lines of that dimension run from the two sides of the outer opening, parallel to the bore axis.

The source dot lies on the bore axis, in the plane of the inner face. The $40.0^\circ$ angle is the angle between the face normal and the bore axis. The $160.0$ dimension is the distance from the inner face to the outer face, square to both faces. The $24.0$ dimension is the bore diameter, square to the bore axis. The bore opens on the inner face and on the outer face. The wall fills the section above the bore and below the bore.

## Golden solution

Step 1: The picture gives the wall thickness as $160.0\ \text{mm} = 0.160000\ \text{m}$.

Step 2: The bore axis is $40.0^\circ$ from the face normal, and $\cos 40.0^\circ = 0.766044$.

Step 3: The path along the bore is $L = \frac{0.160000}{0.766044} = 0.208865\ \text{m}$.

Step 4: The bore diameter is $24.0\ \text{mm}$, so the radius is $R = 12.0000\ \text{mm} = 0.0120000\ \text{m}$.

Step 5: The half-angle obeys $\frac{R}{L} = \frac{0.0120000}{0.208865} = 0.0574534$.

Step 6: So $\alpha = \arctan(0.0574534) = 0.0573903\ \text{rad}$.

Step 7: Half of that angle is $\frac{\alpha}{2} = 0.0286952\ \text{rad}$.

Step 8: Then $\sin\left(\frac{\alpha}{2}\right) = 0.0286913$.

Step 9: The share of isotropic emissions that leave through the bore is $\sin^{2}\left(\frac{\alpha}{2}\right) = 8.23191 \times 10^{-4}$.

Step 10: The activity is $A = 4.80\ \text{GBq} = 4.80000 \times 10^{9}\ \text{s}^{-1}$.

Step 11: The exit rate is $4.80000 \times 10^{9} \times 8.23191 \times 10^{-4} = 3.95132 \times 10^{6}\ \text{s}^{-1}$.

Step 12: In the requested unit that is $3.95132$. To 3 significant figures the answer is $3.95$.

Final Answer: $3.95$

## Distractors

```
$1.98$
$2.78$
$5.16$
$6.72$
$7.90$
```

- $1.98$: halves the exit rate.
- $2.78$: uses $\frac{160.0}{\sin 40.0^\circ}$ as the path along the bore.
- $5.16$: divides the exit rate by $\cos 40.0^\circ$.
- $6.72$: uses the $160.0\ \text{mm}$ wall thickness as the path along the bore.
- $7.90$: uses $1 - \cos\alpha$ and drops the factor $\frac{1}{2}$.

## Trap answer

$6.72$

## Error type

Reasoning error (image read correctly).

## Failure justification (draft until a platform block is picked)

The mistake is in the step that sets the path along the bore. The response reads the $160.0\ \text{mm}$ thickness and the $24.0\ \text{mm}$ diameter, then uses $160.0\ \text{mm}$ as the path and reports $6.72$.

The picture shows the bore at $40.0^\circ$ to the face normal. The path from the source to the outer face is longer than the wall thickness. A longer path makes the exit cone narrower.

The exit rate from the slanted path is $3.95$ in the requested unit. Using the wall thickness makes the rate about $70\%$ high.

## Fairness check

The prompt states a point source, isotropic emission, an empty bore, and absorption in the wall. The picture gives the wall thickness, the bore diameter, and the $40.0^\circ$ angle, each with its own dimension and reference line. A reader who uses the wall thickness as the path gets $6.72$. A reader who takes the path along the slanted bore reaches $3.95$ by hand. The two values differ by more than $2\%$.

The figure is a plain section. The angle arc sits on the face normal and the bore axis, and no dimension crosses another mark.

## Why this does not repeat the registry

The tilted-detector prompt was solved by a blind hand solver. Its diagram also left the angle arc and the normal unclear. That package is withdrawn.

This item asks for the exit rate through a slanted bore. The miss is using the wall thickness as the path, not a one-step cosine on a detector face, not a stepped collimator, and not a disk-source fluence.

## Notes (not for the form)

- Blind solver 2 answered the tilted-detector prompt with $1.02$. Blind solver 1 answered $1.25$ on an ambiguous diagram. That prompt is replaced.
- `verify_task47v2.py` checks the slanted path and the 3 significant figure values.
- The new prompt still needs a fresh blind solver check.
