# Task 58 submission

## Subdomain

Mechanical Engineering

## Prompt

A helical compression spring has a mean coil diameter of $40.0\ \text{mm}$ and a wire diameter of $5.00\ \text{mm}$. It has $8$ active coils. An axial load of $200\ \text{N}$ is applied. Take $G = 80.0\ \text{GPa}$. Find the maximum shear stress in the wire, in $\text{MPa}$.

The answer should be expressed in $\text{MPa}$. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.

## Final Answer

$193$

## Golden solution

Step 1: The spring index is $\frac{40.0}{5.00} = 8.00000$.

Step 2: The wire section gives $d^3 = 5.00^3 = 125.000\ \text{mm}^3$.

Step 3: With $\pi = 3.14159$, $\pi d^3 = 3.14159 \times 125.000 = 392.699\ \text{mm}^3$.

Step 4: The uncorrected torsional shear stress is $\frac{8 \times 200 \times 40.0}{392.699} = 162.975\ \text{MPa}$.

Step 5: The Wahl factor for this index is $\frac{4 \times 8.00000 - 1}{4 \times 8.00000 - 4} + \frac{0.615}{8.00000} = 1.18402$.

Step 6: The maximum shear stress, at the inner side of the coil, is $1.18402 \times 162.975 = 192.966\ \text{MPa}$.

Step 7: To 3 significant figures that stress is $193\ \text{MPa}$.

Final Answer: $193$

## Trap answer

$163$

That is the uncorrected torsional shear stress $\frac{8PD}{\pi d^3}$.

## Distractors

$163$
$173$
$183$
$205$
$220$

$163$: uses $\frac{8PD}{\pi d^3}$ with no correction.
$173$: adds only the direct-shear correction $1 + \frac{d}{2D}$.
$183$: uses a guessed correction of $1.12$.
$205$: multiplies the uncorrected stress by $1.26$.
$220$: uses the outer coil diameter $45.0\ \text{mm}$ in place of the mean diameter.

## Error type

Conceptual or reasoning error

## New error type

Helical-spring maximum stress taken without the coil-curvature correction.

The largest shear stress in the wire is on the inner side of the coil. Coil curvature raises that stress above the plain torsion value. With the Wahl factor the stress is $193\ \text{MPa}$. The plain torsion value is $163\ \text{MPa}$. Adding only direct shear gives $173\ \text{MPa}$.

## Fairness check

The prompt gives the mean diameter, the wire diameter, the coil count, the load, and $G$. The maximum shear stress is the inner-fibre value, so the curvature correction belongs in the answer. A person can compute the index and the corrected stress by hand. The prompt does not name the correction.

## Screen

Blind hand-only Grok 4.7 on the exact prompt gave $173$. That run added the direct-shear correction and stopped. The Wahl value is $193$.

The earlier crane-hook prompt is dead: the platform runs all gave $126$.

## Registry check

This type is not the Task 43 v2 tension field, not a wrinkled film, and not a thin web in shear. It is not the stability family and not core saturation timing. It is not the Task 58 shell, cage, lathe, or crane hook.
