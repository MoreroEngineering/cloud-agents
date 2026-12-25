# Task 47 slot (v2 pickup), picture task: particles entering a tilted detector face

Picture: `task47v2_diagram.png` (made by `make_diagram.py`). Check script: `verify_task47v2.py`.

## Subdomain

Nuclear Engineering. The answer is a particle entry rate at a detector.

## Prompt

The picture shows a point source and a small detector. The source activity is $2.00\ \text{GBq}$. The source emits particles isotropically. The space between the source and the detector is empty, so there is no attenuation and no scatter. The detector counts every particle that enters its front face. It counts none that hit the rim or the back. Take the distance and the direction of the incoming particles at the centre of the front face. How many particles enter the front face each second?

The answer should be expressed in $10^{6}\ \text{s}^{-1}$. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.

## Answer type

Decimal.

## Final Answer field

```
$1.02$
```

## Image description

The picture shows a point source and a detector in one side view. A note says that the dimensions are in $\text{mm}$.

The source is a black dot on the left. The label under the dot reads $\text{Source}$. A dotted horizontal line runs from the source toward the right. A dashed line runs from the source up and to the right, to the centre of the detector. That dashed line is the line of sight.

The detector sits above and to the right of the source. The label to the left of the detector reads $\text{Detector}$. The label under that reads $\text{Front face}$. The front face is the long side of the detector that looks toward the source. A dot marks the centre of the detector.

An arrow leaves the detector centre and points up and to the right. The label at the arrow tip reads $\text{Normal}$. An arc joins the line of sight and the normal. The angle on that arc is $35.0^\circ$.

A dimension along the back of the detector gives the front-face diameter as $10.0$.

A horizontal dimension under the source line gives the horizontal distance from the source to the detector centre as $60.0$. The extension lines of that dimension drop from the source and from the detector centre. A vertical dimension on the right gives the vertical distance from the source line to the detector centre as $80.0$. The extension lines of that dimension run from the source line and from the detector centre.

The detector sits at the end of the $60.0$ horizontal offset and the $80.0$ vertical offset. The normal is the direction the front face looks. The $35.0^\circ$ angle is the angle between that normal and the line of sight. The $10.0$ dimension is the diameter of the front face.

## Golden solution

Step 1: The picture gives the horizontal offset as $60.0\ \text{mm} = 0.0600000\ \text{m}$.

Step 2: The vertical offset is $80.0\ \text{mm} = 0.0800000\ \text{m}$.

Step 3: The distance from the source to the detector centre is $r = \sqrt{0.0600000^{2} + 0.0800000^{2}} = 0.100000\ \text{m}$.

Step 4: The front face diameter is $10.0\ \text{mm}$, so the radius is $5.00000\ \text{mm} = 0.00500000\ \text{m}$.

Step 5: The face area uses $a^{2} = 0.00500000^{2} = 2.50000 \times 10^{-5}\ \text{m}^{2}$.

Step 6: The denominator is $4 r^{2} = 4 \times 0.100000^{2} = 0.0400000\ \text{m}^{2}$.

Step 7: The picture gives the angle between the face normal and the line of sight as $35.0^\circ$. Its cosine is $0.819152$.

Step 8: The projected factor is $a^{2} \cos 35.0^\circ = 2.50000 \times 10^{-5} \times 0.819152 = 2.04788 \times 10^{-5}\ \text{m}^{2}$.

Step 9: The fraction of emissions that enter the face is $\frac{2.04788 \times 10^{-5}}{0.0400000} = 5.11970 \times 10^{-4}$.

Step 10: The activity is $A = 2.00\ \text{GBq} = 2.00000 \times 10^{9}\ \text{s}^{-1}$.

Step 11: The entry rate is $2.00000 \times 10^{9} \times 5.11970 \times 10^{-4} = 1.02394 \times 10^{6}\ \text{s}^{-1}$.

Step 12: In the requested unit that is $1.02394$. To 3 significant figures the answer is $1.02$.

Final Answer: $1.02$

## Distractors

```
$1.25$
$1.60$
$1.95$
$2.84$
$4.10$
```

- $1.25$: uses the face area and drops the cosine of the $35.0^\circ$ angle.
- $1.60$: uses the $80.0\ \text{mm}$ rise as the distance.
- $1.95$: uses the $80.0\ \text{mm}$ rise as the distance and drops the cosine.
- $2.84$: uses the $60.0\ \text{mm}$ run as the distance.
- $4.10$: uses the $10.0\ \text{mm}$ diameter as the radius.

## Trap answer

$1.25$

## Error type

Reasoning error (image read correctly).

## Failure justification (draft until a platform block is picked)

The mistake is in the step that turns fluence into a count. The response reads the offsets, the diameter, and the $35.0^\circ$ angle, then multiplies the centre fluence by the face area and reports $1.25$.

That count treats the face as if it stood square to the incoming particles. The picture shows the normal $35.0^\circ$ off the line of sight, so the face catches only the projected part of the beam.

The entry rate with that projection is $1.02$ in the requested unit. Dropping the cosine makes the rate about $23\%$ high.

## Fairness check

The prompt states a point source, isotropic emission, an empty path, and a count of particles that enter the front face. It also says to take the distance and the direction at the centre of that face. The picture gives both offsets, the face diameter, and the $35.0^\circ$ angle. A reader who drops the cosine gets $1.25$. A reader who projects the face reaches $1.02$ by hand. The two values differ by more than $2\%$.

A face integral over the $10.0\ \text{mm}$ disk changes the rate by well under $2\%$, and it still rounds to $1.02$.

The figure is a plain side view. Every length and the angle are written as numbers.

## Why this does not repeat the registry

The stepped-hole prompt was solved by a blind hand solver, because the outer narrow opening set the escape cone at once. That package is withdrawn.

This item asks for the entry rate at a tilted detector face. The miss is dropping the projection of the face, not a collimator cone, not a point-source disk fluence, not a lumped wave model, and not a stability check.

## Notes (not for the form)

- The blind Cursor Auto solver answered $1.60$ on the stepped-hole prompt. That prompt is replaced.
- `verify_task47v2.py` checks the centre rate and the 3 significant figure values.
- A numerical face integral for the $10.0\ \text{mm}$ disk gives $1.02363 \times 10^{6}\ \text{s}^{-1}$, which also rounds to $1.02$.
- Local Claude solvers were not run from this environment. The new prompt still needs a fresh blind check.
