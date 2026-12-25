# Task 47 slot (v2 pickup), picture task: fluence behind a stepped lead shield

Picture: `task47v2_diagram.png` (made by `make_diagram.py`). Check script: `verify_task47v2.py`.

## Subdomain

Nuclear Engineering. The answer is an uncollided fluence rate behind a lead shield.

## Prompt

The picture shows a lead shield between a source and a detector. The source activity is $2.00\ \text{GBq}$. The source emits particles isotropically. The lead attenuation coefficient is $0.0200\ \text{mm}^{-1}$. There is no scatter, and the space outside the lead is empty. What is the uncollided particle fluence rate at the detector?

The answer should be expressed in $10^{9}\ \text{m}^{-2}\ \text{s}^{-1}$. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.

## Answer type

Decimal.

## Final Answer field

```
$2.94$
```

## Image description

The picture is a side view of a lead shield. A note says that the dimensions are in $\text{mm}$. A horizontal base line runs under the shield.

The source is a black dot to the left of the shield. The label above the dot reads Source. A vertical dimension to the left of the source gives the source height above the base as $6.00$.

The shield has two lead blocks. The lower block runs from the left face of the shield to the right face. The label inside the lower block reads Lead. A vertical dimension to the right of the shield gives the lower block height as $18.0$. A horizontal dimension under the shield gives the lower block length as $60.0$.

The upper block sits on the right part of the lower block. The label inside the upper block reads Lead. A vertical dimension to the right of the upper block gives its height as $32.0$. A horizontal dimension above the open recess gives the recess length as $30.0$. The recess is the open space above the left part of the lower block and to the left of the upper block.

A horizontal dimension above the source and the shield gives the distance from the source to the left face of the shield as $40.0$.

The detector is an open circle to the right of the shield. The label above the circle reads Detector. A vertical dimension to the right of the detector gives the detector height above the base as $42.0$. A horizontal dimension under the base gives the distance from the source to the detector as $150$.

The source, the shield, and the detector all stand on the same side of the base line. The upper block starts $30.0\ \text{mm}$ to the right of the left face of the lower block. The right face of the upper block is the right face of the shield.

## Golden solution

Step 1: The detector is $150\ \text{mm}$ from the source and $36.0\ \text{mm}$ above it, so the line of sight rises by $0.240000\ \text{mm}$ for each $1\ \text{mm}$ of travel.

Step 2: At the source face of the shield, $40.0\ \text{mm}$ from the source, the line of sight is $15.6000\ \text{mm}$ above the base. The lower lip is $18.0\ \text{mm}$ high, so the line enters the lead.

Step 3: The line leaves the top of the lip at $18.0\ \text{mm}$, which is $50.0\ \text{mm}$ from the source. It then crosses the recess and enters the upper block at $70.0\ \text{mm}$ from the source.

Step 4: The line stays in the upper block to the far face at $100\ \text{mm}$. The lead spans $10.0\ \text{mm} + 30.0\ \text{mm} = 40.0000\ \text{mm}$ along the horizontal.

Step 5: The slant factor is $\sqrt{1 + 0.240000^{2}} = 1.02840$, so the lead path is $40.0000 \times 1.02840 = 41.1360\ \text{mm}$.

Step 6: Then $\mu x = 0.0200000 \times 41.1360 = 0.822720$, and $e^{-\mu x} = 0.439235$.

Step 7: The source-to-detector distance is $\sqrt{150^{2} + 36.0^{2}} = 154.260\ \text{mm} = 0.154260\ \text{m}$.

Step 8: The unattenuated fluence rate is $\frac{2.00000 \times 10^{9}}{4\pi \times 0.154260^{2}} = 6.68827 \times 10^{9}\ \text{m}^{-2}\ \text{s}^{-1}$.

Step 9: The fluence rate at the detector is $6.68827 \times 10^{9} \times 0.439235 = 2.93772 \times 10^{9}\ \text{m}^{-2}\ \text{s}^{-1}$.

Step 10: In the requested unit that is $2.93772$. To 3 significant figures the answer is $2.94$.

Final Answer: $2.94$

## Distractors

```
$1.95$
$3.11$
$3.61$
$5.44$
$6.69$
```

- $1.95$: takes the lead path as the full $60.0\ \text{mm}$ shield length.
- $3.11$: uses the $150\ \text{mm}$ horizontal span as the source-to-detector distance.
- $3.61$: counts only the upper block and leaves out the lower lip.
- $5.44$: counts only the lower lip and leaves out the upper block.
- $6.69$: treats the line of sight as clear and leaves out the lead.

## Trap answer

$6.69$

## Error type

Reasoning error (image read correctly).

## Failure justification (draft until a platform block is picked)

The mistake is in the path from the source to the detector. The response reads the recess, treats the line of sight as clear, and reports $6.69$.

The picture shows the detector above the source and a lower lip in front of the recess. The line of sight enters that lip, crosses the recess, and then passes through the upper block. The lead on that line attenuates the beam.

The fluence rate at the detector is $2.94$ in the requested unit. Leaving out the lead makes the rate more than twice as high.

## Fairness check

The prompt gives the activity, the attenuation coefficient, and says there is no scatter. The picture gives every length needed to trace the line of sight. A reader who treats the line as clear gets $6.69$. A reader who follows the line through the lip and the upper block reaches $2.94$ by hand. The two values differ by more than $2\%$.

A separate ray check of the same rectangles gives a lead path of $41.136\ \text{mm}$, matching the hand path.

The figure is a plain section. Each dimension is tied to the feature it measures.

## Why this does not repeat the registry

The aircraft-lift prompt is withdrawn. Its angle labels floated, and the lift was a one-line balance.

This item is a stepped shield. The miss is treating the line of sight as clear when the drawing puts lead on that line. The solve then needs the clipped path, the slant length, and the attenuation. It is not a one-line lift balance, not a pipeline trace, and not a lumped wave model.

## Notes (not for the form)

- Hand check: slope $0.240000$, path $41.1360\ \text{mm}$, $\mu x = 0.822720$, transmission $0.439235$, distance $0.154260\ \text{m}$, fluence $2.93772 \times 10^{9}$, which rounds to $2.94$.
- `verify_task47v2.py` ray-traces the lead rectangles and matches the hand path.
- This prompt still needs the external blind check.
