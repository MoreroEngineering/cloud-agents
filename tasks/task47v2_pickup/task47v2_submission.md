# Task 47 slot (v2 pickup), picture task: steady output of a feedback loop

Picture: `task47v2_diagram.png` (made by `make_diagram.py`). Check script: `verify_task47v2.py`.

## Subdomain

Control Systems. The answer is the steady plant output of a feedback loop.

## Prompt

The picture shows a feedback loop. The reference is $1.50$. The loop has been running for a long time. What is the steady value of the plant output $y$?

The answer should be expressed as a pure number. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.

## Answer type

Decimal.

## Final Answer field

```
$3.00$
```

## Image description

The picture shows a feedback loop drawn from left to right. The reference value $1.50$ is written at the left. An arrow runs from that value to a summing junction. The label on that arrow is $r$.

The summing junction is a circle. A plus sign is drawn on the left side of the circle, next to the reference arrow. A second plus sign is drawn on the lower side of the circle, next to the feedback arrow. An arrow leaves the right side of the circle. The label on that arrow is $e$.

The arrow labeled $e$ enters a block. The block is labeled $\frac{1}{s}$. An arrow leaves the right side of that block. The label on that arrow is $x$.

The arrow labeled $x$ enters a block. The block is labeled $2.00$. An arrow leaves the right side of that block. The label on that arrow is $y$. The arrow labeled $y$ ends at a dot on the right.

A line leaves the arrow labeled $y$ and runs downward. That line turns left and enters a block. The block is labeled $-0.500$. An arrow leaves the left side of that block and runs left. The arrow then turns upward and enters the lower side of the summing junction. The plus sign on the lower side of the circle sits next to that upward arrow.

The integrator block sits between the summing junction and the block labeled $2.00$. The feedback block labeled $-0.500$ sits on the lower path. The output $y$ is the signal on the right-hand arrow. The signal $x$ is the signal between the integrator block and the block labeled $2.00$.

## Golden solution

Step 1: The reference entering the summing junction is $1.50000$.

Step 2: The feedback block multiplies $y$ by $-0.500000$, so the feedback signal is $-0.500000\, y$.

Step 3: Both inputs of the summing junction are marked plus, so the junction output is $1.50000 - 0.500000\, y$.

Step 4: After a long time the integrator input is zero, so $1.50000 - 0.500000\, y = 0$.

Step 5: Then $0.500000\, y = 1.50000$.

Step 6: The steady plant output is $y = \frac{1.50000}{0.500000} = 3.00000$.

Step 7: To 3 significant figures the output is $3.00$.

Final Answer: $3.00$

## Distractors

```
$1.50$
$2.00$
$4.50$
$6.00$
$7.50$
```

- $1.50$: sets the plant output equal to the reference and leaves out the feedback gain.
- $2.00$: reports the plant gain as the output.
- $4.50$: uses a feedback gain of $0.333$ in place of $0.500$.
- $6.00$: uses a feedback gain of $0.250$ in place of $0.500$.
- $7.50$: multiplies the reference by the plant gain and leaves out the feedback gain.

## Trap answer

$1.50$

## Error type

Reasoning error (image read correctly).

## Failure justification (draft until a platform block is picked)

The mistake is at the summing junction. The response treats the loop as ordinary unity negative feedback and reports the plant output as $1.50$.

The feedback block is labeled $-0.500$, and both summing-junction inputs are marked plus. The steady junction output is $1.50 - 0.500\, y$. Setting that input to zero gives $y = 3.00$.

Leaving out the feedback gain makes the output equal to the reference. The reported value is half the steady plant output.

## Fairness check

The picture gives the reference, both summing-junction signs, the integrator, the plant gain, and the feedback gain. The prompt asks for the steady plant output. A reader who sets the output equal to the reference gets $1.50$. A reader who uses the drawn signs and the feedback gain gets $3.00$. The two values differ by more than $2\%$.

A time step of the same loop, started from rest, settles to $3.00000$. A small kick away from that output decays back to $3.00000$. The loop is stable.

The figure is a plain block diagram. Each gain and each sign is written next to the block or junction it belongs to.

## Why this does not repeat the registry

The ramp-channel prompt is withdrawn. Both blind solvers treated it as the standard shock-reflection example and solved $258$ on the first try.

This item asks for the steady output of a feedback loop. The miss is using the textbook unity-feedback diagram in place of the signs and the feedback gain drawn in the picture. It is not a shock reflection, not a content mix, and not a lumped wave model.

## Notes (not for the form)

- Hand check: steady junction input $1.50 - 0.500\, y = 0$, so $y = 3.00$.
- Unity negative-feedback trap: $y = 1.50$.
- `verify_task47v2.py` settles the loop to $3.00000$ and checks that a kick decays.
- The prompt does not restate the summing-junction signs or the feedback gain. Those are only in the picture.
- This prompt still needs the external blind vision check.
