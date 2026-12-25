# Task 47 slot (v2 pickup), picture task: anodic current density of a galvanic couple

Picture: `task47v2_diagram.png` (made by `make_diagram.py`). Check script: `verify_task47v2.py`.

## Subdomain

Materials Science. The answer is the anodic current density of a galvanic couple.

## Prompt

The picture shows the anodic and cathodic current-density curves of a galvanic couple. The anode area is $1.00\ \text{cm}^{2}$ and the cathode area is $10.0\ \text{cm}^{2}$. What is the anodic current density of the couple?

The answer should be expressed in $10^{-6}\ \text{A}\,\text{cm}^{-2}$. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.

## Answer type

Decimal.

## Final Answer field

```
$46.4$
```

## Image description

The picture is a polarization plot. The horizontal axis is $\log_{10}(i\,/\,\mathrm{A\,cm^{-2}})$. The vertical axis is $E$ versus SHE, in $\text{V}$.

The horizontal axis is marked from $-6.5$ to $-3.5$ in steps of $0.5$. The vertical axis is marked from $-0.7$ to $-0.1$ in steps of $0.1$.

Two straight lines cross on the plot. The line that rises toward the right is labelled Anodic. The line that falls toward the right is labelled Cathodic. A black dot marks the crossing.

The label near the upper left reads $b_a = 0.0600\ \text{V}$. The label near the lower left reads $b_c = 0.120\ \text{V}$.

A label to the left of the crossing reads Intersection, then $i = 1.00 \times 10^{-5}$, then $E = -0.400$. A short arrow runs from that label to the black dot.

The anodic line passes through the black dot and continues up to the right. The cathodic line passes through the same black dot and continues down to the right. The black dot sits at $\log_{10}(i\,/\,\mathrm{A\,cm^{-2}}) = -5.0$ and at $E = -0.400\ \text{V}$. The anodic label sits above the rising line on the right. The cathodic label sits below the falling line on the right.

The rising line starts near the left side of the plot, below $E = -0.2\ \text{V}$, and ends near the right side, near $E = -0.3\ \text{V}$. The falling line starts near the left side, near $E = -0.5\ \text{V}$, and ends near the right side, near $E = -0.6\ \text{V}$.

## Golden solution

Step 1: The picture gives the equal-area intersection current density as $i_0 = 1.00000 \times 10^{-5}\ \text{A}\,\text{cm}^{-2}$.

Step 2: The anodic Tafel slope is $b_a = 0.0600000\ \text{V}$ and the cathodic Tafel slope is $b_c = 0.120000\ \text{V}$.

Step 3: The area ratio is $\frac{A_c}{A_a} = \frac{10.0}{1.00} = 10.0000$.

Step 4: Equal total current shifts the cathodic current density by $\log_{10}\left(\frac{i_c}{i_0}\right) = -\frac{0.0600000 \times \log_{10}(10.0000)}{0.0600000 + 0.120000} = -0.333333$.

Step 5: So $i_c = 1.00000 \times 10^{-5} \times 10^{-0.333333} = 4.64159 \times 10^{-6}\ \text{A}\,\text{cm}^{-2}$.

Step 6: The anodic current density is $i_a = 10.0000 \times 4.64159 \times 10^{-6} = 4.64159 \times 10^{-5}\ \text{A}\,\text{cm}^{-2}$.

Step 7: In the requested unit that is $46.4159$. To 3 significant figures the answer is $46.4$.

Final Answer: $46.4$

## Distractors

```
$10.0$
$21.5$
$29.2$
$31.6$
$73.7$
```

- $10.0$: reads the intersection current density and stops there.
- $21.5$: swaps the two Tafel slopes.
- $29.2$: uses an area ratio of $5.00$.
- $31.6$: multiplies the intersection current density by $\sqrt{10.0}$.
- $73.7$: uses an area ratio of $20.0$.

## Trap answer

$10.0$

## Error type

Reasoning error (image read correctly).

## Failure justification (draft until a platform block is picked)

The mistake is in the step that sets the couple current. The response reads the intersection at $i = 1.00 \times 10^{-5}$ and reports $10.0$ in the requested unit.

That intersection is the point where the two current densities are equal. The cathode area is ten times the anode area, so equal total current needs a larger anodic current density than the cathodic one.

The anodic current density of the couple is $46.4$ in the requested unit. The intersection value is less than a quarter of that.

## Fairness check

The prompt gives the anode area and the cathode area. The picture gives the two Tafel slopes and the equal-area intersection. A reader who stops at the intersection gets $10.0$. A reader who sets the total anodic current equal to the total cathodic current reaches $46.4$ by hand. The two values differ by more than $2\%$.

The figure is a plain polarization plot. The crossing is marked, and both slopes are written on the plot.

## Why this does not repeat the registry

The phase-diagram prompt is withdrawn. Its liquidus lines were missing, and the primary-alpha question is a textbook lever-rule example.

This item is a corrosion polarization diagram with unequal electrode areas. The miss is reading the equal current-density intersection in place of the area-corrected anodic current density. It is not a phase-diagram lever rule, not a sampled loop, and not a solid-angle problem.

## Notes (not for the form)

- The phase-diagram candidate was withdrawn after the diagram check.
- `verify_task47v2.py` checks the area-corrected anodic current density and the intersection trap.
- This prompt still needs the external blind check.
