# Task 47 slot (v2 pickup), picture task: lift with a canted thrust line

Picture: `task47v2_diagram.png` (made by `make_diagram.py`). Check script: `verify_task47v2.py`.

## Subdomain

Aerospace flight. The answer is the lift in steady flight.

## Prompt

The picture shows an aircraft in steady flight. The weight is $80.0\ \text{kN}$ and the thrust is $18.0\ \text{kN}$. The lift is perpendicular to the flight path. What is the lift?

The answer should be expressed in $\text{kN}$. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.

## Answer type

Decimal.

## Final Answer field

```
$75.5$
```

## Image description

The picture is a side view of an aircraft in flight. A horizontal line runs across the lower part of the picture. The label at the right end of that line reads Horizontal.

A dashed line starts at the left end of the horizontal line and rises toward the right. The label at the right end of the dashed line reads Flight path. An arc joins the horizontal line and the flight path. The angle on that arc is $8.00^\circ$.

The aircraft is drawn above the flight path. The label above the aircraft reads Aircraft. The fuselage is a long rectangle. A wing crosses the fuselage near the middle.

A second dashed line runs along the fuselage. An arc joins the flight path and that fuselage line. The angle on that arc is $5.00^\circ$.

An arrow leaves the tail and points forward and up. The label at the arrow tip reads Thrust. A third arc joins the fuselage line and the thrust arrow. The angle on that arc is $7.00^\circ$.

The flight path is $8.00^\circ$ above the horizontal. The fuselage is $5.00^\circ$ above the flight path. The thrust arrow is $7.00^\circ$ above the fuselage. The wing is drawn square to the fuselage. The nose of the fuselage points up and to the right. The tail is the left end of the fuselage, and the thrust arrow starts at the tail.

## Golden solution

Step 1: The picture gives the flight path as $8.00^\circ$ above the horizontal.

Step 2: The fuselage is $5.00^\circ$ above the flight path, and the thrust line is $7.00^\circ$ above the fuselage.

Step 3: The thrust line is $5.00 + 7.00 = 12.0000^\circ$ above the flight path.

Step 4: The weight component perpendicular to the flight path is $80.0 \times \cos 8.00^\circ = 80.0 \times 0.990268 = 79.2214\ \text{kN}$.

Step 5: The thrust component along the lift direction is $18.0 \times \sin 12.0000^\circ = 18.0 \times 0.207912 = 3.74242\ \text{kN}$.

Step 6: The lift is $79.2214 - 3.74242 = 75.4790\ \text{kN}$.

Step 7: To 3 significant figures the answer is $75.5$.

Final Answer: $75.5$

## Distractors

```
$73.1$
$76.3$
$77.7$
$79.2$
$80.0$
```

- $73.1$: measures the thrust angle from the horizontal instead of from the flight path.
- $76.3$: uses $W - T\sin 12.0000^\circ$ and leaves out the flight-path cosine.
- $77.7$: uses only the $5.00^\circ$ fuselage angle for the thrust component.
- $79.2$: leaves out the thrust component and uses $W\cos 8.00^\circ$.
- $80.0$: reports the weight as the lift.

## Trap answer

$79.2$

## Error type

Reasoning error (image read correctly).

## Failure justification (draft until a platform block is picked)

The mistake is in the lift balance. The response reads the flight-path angle, sets the lift equal to $W\cos 8.00^\circ$, and reports $79.2$.

The picture shows the thrust line above the fuselage, and the fuselage above the flight path. The thrust therefore has a component along the lift direction. That component carries part of the weight.

The lift is $75.5\ \text{kN}$. Leaving out the thrust component makes the lift about $5\%$ high.

## Fairness check

The prompt gives the weight and the thrust, and says the lift is perpendicular to the flight path. The picture gives the three angles. A reader who ignores the thrust component gets $79.2$. A reader who adds the two thrust angles and resolves the thrust reaches $75.5$ by hand. The two values differ by more than $2\%$.

The figure is a plain side view. Each angle has its own arc and its own pair of reference lines.

## Why this does not repeat the registry

The pipeline prompt is withdrawn. Its simulator count was wrong, and a blind solver still found the missing forwarding path.

This item is an aerospace flight diagram. The miss is leaving out the lift component of a thrust line that the picture shows is not along the flight path. It is not a pipeline trace, not a corrosion plot, and not a lumped wave model.

## Notes (not for the form)

- Hand check: $\cos 8.00^\circ = 0.990268$, $80.0 \times 0.990268 = 79.2214$. $\sin 12.0000^\circ = 0.207912$, $18.0 \times 0.207912 = 3.74242$. Difference $75.4790$, which rounds to $75.5$.
- `verify_task47v2.py` checks the same lift and the $79.2$ trap.
- This prompt still needs the external blind check.
