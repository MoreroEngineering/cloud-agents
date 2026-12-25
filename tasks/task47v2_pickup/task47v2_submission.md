# Task 47 slot (v2 pickup), picture task: primary alpha in a eutectic alloy

Picture: `task47v2_diagram.png` (made by `make_diagram.py`). Check script: `verify_task47v2.py`.

## Subdomain

Materials Science. The answer is the mass percent of primary alpha.

## Prompt

The picture is the phase diagram of a binary alloy. The marked alloy is cooled slowly and stays in equilibrium. What is the mass percent of primary $\alpha$ in that alloy just below the eutectic temperature?

The answer should be expressed in $\%$. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.

## Answer type

Decimal.

## Final Answer field

```
$62.5$
```

## Image description

The picture is a binary phase diagram. The horizontal axis is composition in $\text{wt\% B}$. The vertical axis is temperature in $^\circ\text{C}$.

The composition axis is marked at $0$, $20.0$, $35.0$, $60.0$, $90.0$, and $100$. The temperature axis is marked at $0$, $180$, $450$, and $650$.

A dashed vertical line stands at $35.0\ \text{wt\% B}$. The label at the top of that line reads Alloy. The label under that line reads $35.0$.

The left boundary starts at $650$ on the temperature axis and runs down to the point at $20.0\ \text{wt\% B}$ and $180$. From that point a line runs down and to the left. The field to the left of those lines is labelled $\alpha$.

The right boundary starts at $450$ on the right side and runs down to the point at $90.0\ \text{wt\% B}$ and $180$. From that point a line runs down and to the right. The field to the right of those lines is labelled $\beta$.

A horizontal line runs from $20.0\ \text{wt\% B}$ to $90.0\ \text{wt\% B}$ at $180$. The field above that line and between the two sloping boundaries is labelled Liquid. The field between the left boundary and the alloy line, above $180$, is labelled $\alpha$ + liquid. The field between the alloy line and the right boundary, above $180$, is labelled liquid + $\beta$. The field below $180$ is labelled $\alpha + \beta$.

The alloy line crosses the liquid field, then the $\alpha$ + liquid field, then the horizontal line at $180$, and then the $\alpha + \beta$ field. The horizontal line meets the left boundary at $20.0\ \text{wt\% B}$ and the right boundary at $90.0\ \text{wt\% B}$. The liquid field meets that horizontal line at $60.0\ \text{wt\% B}$.

## Golden solution

Step 1: The picture gives the alloy composition as $C_0 = 35.0\ \text{wt\% B}$.

Step 2: At the eutectic temperature, $\alpha$ holds $20.0\ \text{wt\% B}$ and the liquid holds $60.0\ \text{wt\% B}$.

Step 3: Just above the eutectic temperature, the mass fraction of liquid is $\frac{35.0 - 20.0}{60.0 - 20.0} = 0.375000$.

Step 4: The mass fraction of primary $\alpha$ is $1.00000 - 0.375000 = 0.625000$.

Step 5: As a mass percent that is $62.5000$. To 3 significant figures the answer is $62.5$.

Final Answer: $62.5$

## Distractors

```
$21.4$
$37.5$
$50.0$
$78.6$
$81.3$
```

- $21.4$: gives the total mass percent of $\beta$ just below the eutectic temperature.
- $37.5$: gives the mass percent of the eutectic microconstituent.
- $50.0$: splits the alloy equally between primary $\alpha$ and the eutectic.
- $78.6$: gives the total mass percent of $\alpha$ just below the eutectic temperature.
- $81.3$: uses $100$ and $20.0$ as the ends of the tie line.

## Trap answer

$78.6$

## Error type

Reasoning error (image read correctly).

## Failure justification (draft until a platform block is picked)

The mistake is in the step that names the alpha. The response reads the alloy at $35.0$ and the tie line from $20.0$ to $90.0$, then reports the total alpha percent $78.6$.

That total includes the alpha that forms later from the eutectic liquid. Primary alpha is only the alpha that is already solid just before the eutectic reaction.

The primary alpha is $62.5\%$. The total alpha is about $26\%$ higher.

## Fairness check

The prompt asks for primary alpha just below the eutectic temperature, after slow equilibrium cooling. The picture gives the alloy composition and the three compositions on the eutectic line. A reader who reports the total alpha gets $78.6$. A reader who takes the alpha that is already solid just above the eutectic reaches $62.5$. The two values differ by more than $2\%$.

The figure is a plain phase diagram. The alloy line and the eutectic compositions sit on marked axis values.

## Why this does not repeat the registry

The sampled-loop prompt was solved by a blind hand solver, and its delay caption pointed at the trap. That package is withdrawn.

This item is a materials phase diagram. The miss is reporting total alpha in place of primary alpha. It is not a solid-angle problem, not a sampled-loop trace, not a stability check, and not a fluids problem.

## Notes (not for the form)

- The sampled-loop candidate was withdrawn after the blind solver answered $0.930$.
- `verify_task47v2.py` checks the primary-alpha fraction and the total-alpha trap.
- This prompt still needs the external blind check.
