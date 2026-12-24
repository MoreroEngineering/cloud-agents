# Task 47 slot (v2 pickup), picture task: particles leaving a stepped hole in a concrete shield

Picture: `task47v2_diagram.png` (made by `make_diagram.py`). Check script: `verify_task47v2.py`.

## Subdomain

Nuclear Engineering. The answer is a particle leak rate through a shield hole.

## Prompt

The picture shows a concrete shield with a stepped hole. A point source sits on the axis at the inner face. Its activity is $1.60\ \text{GBq}$. The source emits particles isotropically. Concrete absorbs every particle that reaches it. There is no scatter, and the hole is empty. How many particles leave the shield each second through the opening on the outer face?

The answer should be expressed in $10^{5}\ \text{s}^{-1}$. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.

## Answer type

Decimal.

## Final Answer field

```
$1.60$
```

## Image description

The picture has two views of a concrete shield. A note says that the dimensions are in $\text{mm}$.

The left view shows the outer face. The face is square. A circular opening sits at the centre of that face. Crossed centre lines mark the middle of the opening. The label under the face reads $\text{Narrow opening}$. A horizontal dimension under that label gives the opening diameter as $16.0$.

The right view is a section through the shield. The inner face is on the left of this view, and the outer face is on the right. A centre line runs along the axis from the inner face to past the outer face. A black dot sits on the inner face, on that centre line. The label next to the dot reads $\text{Source}$.

The hole through the shield has two bores. From the inner face, a wide bore runs inward to a step. The label in the concrete above that bore reads $\text{Wide bore}$. A vertical dimension to the left of the inner face gives the wide bore diameter as $40.0$. The extension lines of that dimension meet the top and bottom of the wide bore at the inner face.

At the step, the hole becomes narrower. From the step to the outer face, a narrow bore continues. The label in the concrete above that bore reads $\text{Narrow bore}$. The narrow bore opens on the outer face. The outer-face view is the view of that same opening.

A horizontal dimension under the section gives the distance from the inner face to the step as $250.0$. A second horizontal dimension under that one gives the distance from the inner face to the outer face as $400.0$.

The concrete fills the shield above the wide bore, below the wide bore, above the narrow bore, and below the narrow bore. The source dot lies on the axis, in the plane of the inner face. The wide bore is open from the inner face to the step. The narrow bore is open from the step to the outer face. The step is the flat face where the wide bore ends and the narrow bore begins. The axis passes through the centre of both bores and through the centre of the opening on the outer face.

## Golden solution

Step 1: The outer-face view gives the narrow opening diameter as $16.0\ \text{mm}$, so the narrow radius is $r = 8.00000\ \text{mm} = 0.00800000\ \text{m}$.

Step 2: The section gives the shield thickness as $400.0\ \text{mm}$, so the distance from the source to the outer face is $L = 0.400000\ \text{m}$.

Step 3: The wide bore diameter is $40.0\ \text{mm}$, so its radius is $20.0000\ \text{mm}$.

Step 4: The step is $250.0\ \text{mm}$ from the inner face.

Step 5: A ray from the source to the rim of the outer opening is $5.00000\ \text{mm}$ off the axis at the step.

Step 6: That offset is inside the $8.00000\ \text{mm}$ narrow radius, so the outer rim sets the limiting angle.

Step 7: The half-angle obeys $\frac{r}{L} = \frac{0.00800000}{0.400000} = 0.0200000$.

Step 8: So $\alpha = \arctan(0.0200000) = 0.0199973\ \text{rad}$.

Step 9: Half of that angle is $\frac{\alpha}{2} = 0.00999865\ \text{rad}$.

Step 10: Then $\sin\left(\frac{\alpha}{2}\right) = 0.00999848$.

Step 11: The share of isotropic emissions that enter the cone is $\sin^{2}\left(\frac{\alpha}{2}\right) = 9.99696 \times 10^{-5}$.

Step 12: The activity is $A = 1.60\ \text{GBq} = 1.60000 \times 10^{9}\ \text{s}^{-1}$.

Step 13: The exit rate is $1.60000 \times 10^{9} \times 9.99696 \times 10^{-5} = 1.59951 \times 10^{5}\ \text{s}^{-1}$.

Step 14: In the requested unit that is $1.59951$. To 3 significant figures the answer is $1.60$.

Final Answer: $1.60$

## Distractors

```
$3.20$
$4.09$
$4.99$
$6.39$
$9.98$
```

- $3.20$: uses $1 - \cos\alpha$ and drops the factor $\frac{1}{2}$.
- $4.09$: sets the limiting angle at the step, with length $250.0\ \text{mm}$ and the narrow radius.
- $4.99$: takes half of the wide-bore rate.
- $6.39$: uses the $16.0\ \text{mm}$ diameter as the radius.
- $9.98$: uses the $40.0\ \text{mm}$ wide bore over the full $400.0\ \text{mm}$ thickness.

## Trap answer

$9.98$

## Error type

Reasoning error (image read correctly).

## Failure justification (draft until a platform block is picked)

The mistake is in the step that picks the opening. The response reads the $40.0\ \text{mm}$ wide bore and the $400.0\ \text{mm}$ thickness, then uses that wide cone and reports $9.98$.

That rate counts every ray that clears the wide bore. The picture shows a step, and past the step the hole is only $16.0\ \text{mm}$ across.

A ray that clears the wide bore can still hit the step or the narrow wall. Only rays inside the narrow outer rim leave the shield.

The exit rate from the narrow cone is $1.60$ in the requested unit. The wide-bore value is more than six times that rate.

## Fairness check

The prompt states a point source, isotropic emission, no scatter, and absorption in the concrete. The picture gives both bore diameters, the step position, and the shield thickness. A reader who uses the wide bore is using an opening that the drawing shows is not the exit. A reader who checks the step and uses the narrow rim reaches $1.60$ by hand. The two values differ by far more than $2\%$.

The figure is a plain face view and a plain section. Labels are large, and every length needed for the solve is written as a number.

## Why this does not repeat the registry

The disk-source fluence draft used a point-source formula on a finite disk. That is the near-zone inverse-square miss, and a light-panel near-zone probe is already on the dead list. It also let one comparison of the disk radius and the standoff give the trap away.

This item asks for the particle rate through a stepped shield hole. The miss is the wrong aperture, not a point-source fluence, not a lumped wave model, not rotor growth, and not a stability or saturation check. The Task 47 slot may use one new kin of a broken approximation. This package does not reuse the kins already logged.

## Notes (not for the form)

- Read `/cursor/stores/bot/hurricane-memory/` before this audit, including the registry, the picture rules, and the Task 47 files.
- The disk-source package was replaced. Its answer $4.96$ and trap $7.16$ are withdrawn.
- `verify_task47v2.py` checks the cone fraction, the step clearance, and the 3 significant figure values.
- Platform models and local Claude solvers were not run from this environment.
- Golden values use the half-angle identity so $1 - \cos\alpha$ does not lose the rate when $\cos\alpha$ is rounded to 6 significant figures.
