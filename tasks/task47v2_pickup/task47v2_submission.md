# Task 47 slot (v2 pickup), picture task: output of a sampled loop with a feedback delay

Picture: `task47v2_diagram.png` (made by `make_diagram.py`). Check script: `verify_task47v2.py`.

## Subdomain

Control Systems. The answer is the loop output at a stated time.

## Prompt

The picture shows a sampled loop. The reference $r$ is a step of $1.00\ \text{V}$ at $t = 0$. Before the step the loop is at rest, with $y = 0$ and with the delay register at $0$. The zero-order hold keeps each sample constant until the next sample. What is $y$ at $t = 0.800\ \text{s}$?

The answer should be expressed in $\text{V}$. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.

## Answer type

Decimal.

## Final Answer field

```
$0.930$
```

## Image description

The picture is a block diagram of one sampled loop.

The reference $r$ enters from the left and goes to a summing junction. The summing junction is marked with a plus sign on the reference input and a minus sign on the feedback input.

The summing junction output goes to a block labelled $\text{Sampler}$. Under that block the picture gives the sample period as $T = 0.200\ \text{s}$.

The sampler output goes to a block labelled $\text{ZOH}$. The $\text{ZOH}$ output goes to a block labelled $K = 1.50$. That gain output goes to a block labelled $1/s$. The plant output is $y$, and $y$ leaves to the right.

A branch from $y$ turns down and then left, into a block labelled $z^{-1}$. The output of that delay block runs left and then up into the minus input of the summing junction.

The forward path is $r$, the summing junction, the sampler, the $\text{ZOH}$, the gain $K = 1.50$, the plant $1/s$, and $y$. The feedback path is $y$, the delay $z^{-1}$, and the minus input of the summing junction. A note under the diagram says that the delay holds the previous sample of $y$.

The summing junction plus input is the reference. The summing junction minus input is the delayed sample of $y$. The sampler sits after the summing junction and before the $\text{ZOH}$. The gain sits after the $\text{ZOH}$ and before the plant. The plant output is the only signal that enters the delay.

## Golden solution

Step 1: The picture gives the sample period as $T = 0.200000\ \text{s}$ and the gain as $K = 1.50000$.

Step 2: At the first sample the delayed feedback is $0$, so the held input is $u = 1.50000 \times 1.00000 = 1.50000\ \text{V}$.

Step 3: Over the first period, $y$ rises by $0.200000 \times 1.50000 = 0.300000\ \text{V}$, so $y = 0.300000\ \text{V}$ at $t = 0.200000\ \text{s}$.

Step 4: At the second sample the delayed feedback is still $0$, so $u = 1.50000\ \text{V}$ and $y = 0.600000\ \text{V}$ at $t = 0.400000\ \text{s}$.

Step 5: At the third sample the delayed feedback is $0.300000\ \text{V}$, so $u = 1.50000 \times 0.700000 = 1.05000\ \text{V}$.

Step 6: Then $y = 0.600000 + 0.200000 \times 1.05000 = 0.810000\ \text{V}$ at $t = 0.600000\ \text{s}$.

Step 7: At the fourth sample the delayed feedback is $0.600000\ \text{V}$, so $u = 1.50000 \times 0.400000 = 0.600000\ \text{V}$.

Step 8: Then $y = 0.810000 + 0.200000 \times 0.600000 = 0.930000\ \text{V}$ at $t = 0.800000\ \text{s}$.

Step 9: To 3 significant figures the answer is $0.930$.

Final Answer: $0.930$

## Distractors

```
$0.657$
$0.699$
$0.760$
$0.810$
$1.20$
```

- $0.657$: traces the loop with no delay and stops one sample early.
- $0.699$: uses the continuous closed-loop step response at $0.800\ \text{s}$.
- $0.760$: traces the loop with no delay through $t = 0.800\ \text{s}$.
- $0.810$: traces the delayed loop and stops one sample early.
- $1.20$: leaves the loop open and adds four steps of $0.300\ \text{V}$.

## Trap answer

$0.760$

## Error type

Reasoning error (image read correctly).

## Failure justification (draft until a platform block is picked)

The mistake is in the feedback step. The response reads the sampler, the hold, the gain, and the plant, then feeds the current $y$ straight back and reports $0.760$.

The picture puts a delay in the feedback path. The minus input sees the previous sample of $y$, not the current sample. That delay changes every held input after the second sample.

The delayed trace gives $0.930\ \text{V}$ at $0.800\ \text{s}$. Dropping the delay makes the output about $18\%$ low.

## Fairness check

The prompt states the step, the rest condition, and the hold. The picture shows the sampler period, the gain, the plant, and the delay in the feedback path. A reader who ignores the delay gets $0.760$. A reader who traces the delayed loop reaches $0.930$ by hand. The two values differ by more than $2\%$.

The figure is a plain block diagram. Each block is labelled, the summing signs are marked, and the feedback path is the only return path.

## Why this does not repeat the registry

The heated-tube bypass prompt is withdrawn. It was a fluids and thermal problem, outside this lane, and the laminar split is a standard formula.

This item is a control diagram. The miss is dropping the feedback delay while tracing a sampled loop. It is not a stability or margin check, not core saturation, and not a lumped wave model.

## Notes (not for the form)

- The heated-tube candidate was withdrawn before the external test.
- `verify_task47v2.py` checks the delayed trace, the no-delay trace, and the continuous value.
- This prompt still needs the external blind check.
