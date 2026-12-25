# Task 58 submission

## Subdomain

Mechanical Engineering

## Prompt

A steel crane hook has a rectangular section at the throat. The section is $20.0\ \text{mm}$ wide. The inner radius is $40.0\ \text{mm}$ and the outer radius is $80.0\ \text{mm}$. The hook carries $8.00\ \text{kN}$, and the line of the load passes through the centre of curvature of that section. Find the largest tensile stress in the throat section, in $\text{MPa}$.

The answer should be expressed in $\text{MPa}$. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.

## Final Answer

$126$

## Golden solution

Step 1: The throat depth is $80.0 - 40.0 = 40.0000\ \text{mm}$.

Step 2: The section area is $20.0 \times 40.0000 = 800.000\ \text{mm}^2$.

Step 3: The centroid radius of the rectangular section is $\frac{40.0 + 80.0}{2} = 60.0000\ \text{mm}$.

Step 4: The neutral radius of the curved rectangle is $\frac{40.0000}{\ln 2} = \frac{40.0000}{0.693147} = 57.7078\ \text{mm}$.

Step 5: The neutral radius sits inside the centroid by $60.0000 - 57.7078 = 2.29220\ \text{mm}$.

Step 6: The load line passes through the centre of curvature, so the moment at the throat is $8000.00 \times 60.0000 = 480000\ \text{N·mm}$.

Step 7: The direct tensile stress is $\frac{8000.00}{800.000} = 10.0000\ \text{MPa}$.

Step 8: The inner fibre is $57.7078 - 40.0 = 17.7078\ \text{mm}$ from the neutral radius.

Step 9: The bending stress at the inner fibre is $\frac{480000 \times 17.7078}{800.000 \times 2.29220 \times 40.0} = 115.879\ \text{MPa}$ in tension.

Step 10: The total stress at the inner fibre is $10.0000 + 115.879 = 125.879\ \text{MPa}$.

Step 11: The outer fibre is $80.0 - 57.7078 = 22.2922\ \text{mm}$ from the neutral radius, and its bending stress is $\frac{480000 \times 22.2922}{800.000 \times 2.29220 \times 80.0} = 72.9394\ \text{MPa}$ in compression.

Step 12: The total stress at the outer fibre is $10.0000 - 72.9394 = -62.9394\ \text{MPa}$, so the largest tensile stress is the inner-fibre value $125.879\ \text{MPa}$.

Step 13: To 3 significant figures that stress is $126\ \text{MPa}$.

Final Answer: $126$

## Trap answer

$100$

That is the straight-beam result: $\frac{P}{A} + \frac{M c}{I} = 10 + 90 = 100\ \text{MPa}$.

## Distractors

$100$
$115$
$131$
$141$
$158$

$100$: uses the straight-beam formula $\frac{P}{A} + \frac{M c}{I}$.
$115$: keeps only the curved-beam bending stress and drops the direct tension $\frac{P}{A}$.
$131$: uses the centroid radius, not the neutral radius, in the curved-beam bending term, and drops $\frac{P}{A}$.
$141$: uses the centroid radius in the curved-beam bending term and then adds $\frac{P}{A}$.
$158$: adds the straight-beam bending stress to a doubled direct stress.

## Error type

Conceptual or reasoning error

## New error type

Straight-beam throat stress used on a curved crane hook.

The throat of a crane hook is curved, and the load line does not pass through the centroid of that section. The section carries direct tension plus a curved-beam bending stress. The largest tensile stress is at the inner fibre, $126\ \text{MPa}$. The straight-beam formula gives $100\ \text{MPa}$.

## Fairness check

The prompt gives the hook, the rectangular throat, both radii, the width, the load, and the load line. No extra constant is needed. A person can compute the neutral radius and the two fibre stresses by hand. The prompt does not name the curved-beam formula.

## Screen

Blind hand-only runs on the exact prompt:

Grok 4.7: $126$, right.
Grok 4.6: $141$, wrong.
Composer 2.5: $115$, wrong.

The pass gate for this hunt is a miss by Grok 4.7, or a miss by both Grok 4.6 and Composer 2.5. Both of those two missed.

## Registry check

This type is not the Task 43 v2 tension field, not a wrinkled film, and not a thin web in shear. It is not the stability family and not core saturation timing. It is not the Task 58 shell, cage, or lathe.
