# Task 47 slot (v2 pickup), picture task: steady output of a two-loop controller

Picture: `task47v2_diagram.png` (made by `make_diagram.py`). Check script: `verify_task47v2.py`.

## Subdomain

Control Systems. The answer is the steady plant output of a two-loop controller.

## Prompt

The picture shows a two-loop controller. The reference is $2.40$ and the disturbance is $0.800$. Both have been constant for a long time. What is the steady value of the plant output $y$?

The answer should be expressed as a pure number. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.

## Answer type

Decimal.

## Final Answer field

```
$1.60$
```

## Image description

The picture shows a two-loop controller. The reference $2.40$ enters the first summing junction from the left. A plus sign sits above that left input. The first summing junction output enters a block labeled $\frac{1}{s}$.

The integrator output enters the second summing junction from the left. A plus sign sits above that left input. A minus sign sits below the second summing junction, next to the upward feedback arrow. The second summing junction output enters a block labeled $3.00$.

The output of the block labeled $3.00$ is marked by a filled dot. The label $u$ sits just to the right of that dot. From the dot, the forward arrow continues into the third summing junction. A plus sign sits above that left input. The disturbance $0.800$ enters the third summing junction from above. A plus sign sits below that junction.

The third summing junction output enters the plant block labeled $\frac{1}{s+2}$. The plant output arrow is labeled $y$ and ends at a filled dot.

The outer feedback starts at the dot marked $u$. The line runs upward, then left above the forward path, then downward into the top of the first summing junction. A minus sign sits to the right of the first summing junction, next to that downward arrow.

The inner feedback starts at the dot on the plant output $y$. The line runs downward, then left into a block labeled $0.500$. From that block the line runs left and then upward into the bottom of the second summing junction.

The outer return path stays above the forward blocks. The inner return path stays below the forward blocks. The dot marked $u$ lies after the block labeled $3.00$ and before the third summing junction. The dot marked $y$ lies after the plant block.

## Golden solution

Step 1: After a long time the integrator input is zero, so the outer feedback signal equals the reference $2.40000$.

Step 2: The outer feedback is tapped at $u$, so the steady value of $u$ is $2.40000$.

Step 3: The disturbance summer adds $0.800000$, so the plant input is $2.40000 + 0.800000 = 3.20000$.

Step 4: The plant block is $\frac{1}{s+2}$, so at steady state $2.00000\, y = 3.20000$.

Step 5: The steady plant output is $y = \frac{3.20000}{2.00000} = 1.60000$.

Step 6: To 3 significant figures the output is $1.60$.

Final Answer: $1.60$

## Distractors

```
$1.20$
$2.40$
$3.20$
$4.00$
$4.80$
```

- $1.20$: leaves out the disturbance and sets $y = \frac{2.40}{2}$.
- $2.40$: takes the outer feedback from $y$ and sets the plant output equal to the reference.
- $3.20$: reports the plant input and stops before dividing by $2$.
- $4.00$: uses the inner gain in place of the plant constant.
- $4.80$: doubles the reference and leaves out the plant balance.

## Trap answer

$2.40$

## Error type

Reasoning error (image read correctly).

## Failure justification (draft until a platform block is picked)

The mistake is the outer feedback tap. The response treats the outer loop as ordinary plant-output feedback and reports $y = 2.40$.

The picture taps the outer feedback at $u$, after the block labeled $3.00$ and before the disturbance summer. At steady state $u = 2.40$. The disturbance raises the plant input to $3.20$, and the plant block gives $y = 1.60$.

Setting the plant output equal to the reference ignores the tap point and the disturbance. The reported value is the reference, not the steady plant output.

## Fairness check

The picture gives the reference, the disturbance, both feedback paths, the tap dot at $u$, and every block gain. The prompt asks for the steady plant output and does not restate the tap point. A reader who sets $y$ equal to the reference gets $2.40$. A reader who follows the tap at $u$ gets $1.60$. The two values differ by more than $2\%$.

The closed-loop poles are $-1.11400$ and $-5.38600$, both in the open left half-plane. A time step settles to $y = 1.60000$, and a kick decays back to the same output.

The figure is a plain block diagram. Each sign, dot, and gain is drawn clear of the arrowheads.

## Why this does not repeat the registry

The single-loop prompt is withdrawn. One summing-junction sign was covered by an arrow, and the steady output was one line of arithmetic.

This item is a two-loop controller with a disturbance. The miss is taking the outer feedback from the plant output when the picture taps it at $u$. The solve then needs the steady integrator condition, the disturbance sum, and the plant balance. It is not a shock reflection and not a lumped wave model.

## Notes (not for the form)

- Hand check: steady $u = 2.40$, plant input $3.20$, $y = 1.60$.
- Trap: plant-output feedback gives $y = 2.40$.
- Poles: $-1.11400$ and $-5.38600$.
- `verify_task47v2.py` checks the poles, the settled output, and the hand chain.
- This prompt still needs the external blind vision check.
