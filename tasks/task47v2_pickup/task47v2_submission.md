# Task 47 slot (v2 pickup), picture task: wall pressure above a channel ramp

Picture: `task47v2_diagram.png` (made by `make_diagram.py`). Check script: `verify_task47v2.py`.

## Subdomain

Aerospace Engineering. The answer is the air pressure on the upper wall of a supersonic channel.

## Prompt

The picture shows a ramp in a straight channel. Air flows from the left at Mach $2.50$. The freestream pressure is $80.0\ \text{kPa}$. The ratio of specific heats is $1.40$. The flow is steady. What is the air pressure on the upper wall at station $\text{P}$?

The answer should be expressed in $\text{kPa}$. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.

## Answer type

Decimal.

## Final Answer field

```
$258$
```

## Image description

The picture is a side view of a straight channel with a ramp on the lower wall. A note says that the dimensions are in $\text{mm}$.

Air enters from the left. A flow arrow in the inlet points to the right. The label above the arrow reads Flow.

The upper wall is straight and horizontal. It runs from the inlet to the right end of the channel. The lower wall is straight and horizontal in the inlet, then rises on a ramp, then runs straight and horizontal again.

The ramp starts at a corner on the lower wall. A horizontal reference line leaves that corner, and an arc between the reference line and the ramp gives the ramp angle as $10.0^\circ$.

A vertical dimension at the ramp corner gives the inlet height from the lower wall to the upper wall as $80.0\ \text{mm}$.

Station $\text{P}$ is marked on the upper wall. A tick and a dot mark the station. A horizontal dimension above the upper wall runs from the ramp corner to station $\text{P}$ and gives that distance as $180\ \text{mm}$.

A horizontal dimension under the ramp gives the horizontal run of the ramp as $240\ \text{mm}$. The ramp ends at that run, and the lower wall is horizontal after the ramp.

The inlet height is measured at the ramp corner. Station $\text{P}$ lies on the upper wall, downstream of the ramp corner and above the ramp. The ramp run of $240\ \text{mm}$ ends before the right end of the channel. The upper wall continues past station $\text{P}$ to the right end of the channel.

The lower wall upstream of the ramp is horizontal. The upper wall is horizontal over the whole channel. The flow arrow sits in the inlet, upstream of the ramp corner. The $180\ \text{mm}$ dimension is measured along the channel from the ramp corner to station $\text{P}$.

## Golden solution

Step 1: The ramp angle is $10.0000^\circ$, the inlet height is $80.0000\ \text{mm}$, and station $\text{P}$ is $180.000\ \text{mm}$ downstream of the ramp corner.

Step 2: At Mach $2.50000$ and a deflection of $10.0000^\circ$, the weak wave angle is $31.8506^\circ$.

Step 3: At that wave angle the shock relation returns a deflection of $10.0000^\circ$.

Step 4: The upstream normal Mach number is $2.50000 \times \sin 31.8506^\circ = 1.31927$.

Step 5: The square of that normal Mach number is $1.31927^{2} = 1.74047$.

Step 6: The pressure ratio across the first wave is $1 + 1.16667 \times (1.74047 - 1) = 1.86388$.

Step 7: The pressure behind the first wave is $80.0000 \times 1.86388 = 149.110\ \text{kPa}$.

Step 8: The normal Mach number behind the first wave is $0.776353$.

Step 9: The flow angle behind the first wave is $31.8506^\circ - 10.0000^\circ = 21.8506^\circ$.

Step 10: The Mach number behind the first wave is $\frac{0.776353}{\sin 21.8506^\circ} = 2.08592$.

Step 11: At Mach $2.08592$ the returning wave turns the flow by $10.0000^\circ$, and the weak wave angle is $37.6827^\circ$.

Step 12: At that wave angle the shock relation returns a deflection of $10.0000^\circ$.

Step 13: The normal Mach number into the returning wave is $2.08592 \times \sin 37.6827^\circ = 1.27510$.

Step 14: The square of that normal Mach number is $1.27510^{2} = 1.62588$.

Step 15: The pressure ratio across the returning wave is $1 + 1.16667 \times (1.62588 - 1) = 1.73020$.

Step 16: The pressure behind the returning wave is $149.110 \times 1.73020 = 257.990\ \text{kPa}$.

Step 17: The first wave meets the upper wall at $\frac{80.0000}{\tan 31.8506^\circ} = 128.773\ \text{mm}$.

Step 18: The returning wave leaves the upper wall at $37.6827^\circ - 10.0000^\circ = 27.6827^\circ$ to that wall.

Step 19: The returning wave meets the ramp at $210.510\ \text{mm}$.

Step 20: The Mach number behind the returning wave is $1.71967$.

Step 21: The next wave angle on the ramp is $46.5013^\circ$.

Step 22: That next wave returns to the upper wall at $251.201\ \text{mm}$.

Step 23: Station $\text{P}$ is at $180.000\ \text{mm}$, after $128.773\ \text{mm}$ and before $251.201\ \text{mm}$, so the wall pressure there is $257.990\ \text{kPa}$.

Step 24: To 3 significant figures the pressure is $258\ \text{kPa}$.

Final Answer: $258$

## Distractors

```
$149$
$133$
$278$
$425$
$570$
```

- $149$: uses the pressure behind the first wave and stops there.
- $133$: uses the linearized ramp pressure rise.
- $278$: applies the first-wave pressure ratio a second time.
- $425$: carries the wave train one step past station $\text{P}$.
- $570$: uses a normal shock at Mach $2.50$.

## Trap answer

$149$

## Error type

Reasoning error (image read correctly).

## Failure justification (draft until a platform block is picked)

The mistake is at station $\text{P}$. The response computes the pressure behind the ramp wave, gets $149\ \text{kPa}$, and reports that pressure on the upper wall.

The first wave meets the upper wall at $128.8\ \text{mm}$. Station $\text{P}$ is at $180\ \text{mm}$, so the returning wave has already crossed the channel. The wall pressure at $\text{P}$ is $258\ \text{kPa}$.

Stopping after the first wave leaves out the second pressure rise. The reported pressure is well below the wall pressure at $\text{P}$.

## Fairness check

The picture gives the ramp angle, the inlet height, the ramp run, and the station. The prompt gives the Mach number, the freestream pressure, and the ratio of specific heats. A reader who stops after the first wave gets $149\ \text{kPa}$. A reader who follows the returning wave to station $\text{P}$ gets $258\ \text{kPa}$. The two values differ by more than $2\%$.

The first wave meets the upper wall at $128.773\ \text{mm}$. The next wave returns to the upper wall at $251.201\ \text{mm}$. Station $\text{P}$ lies between those two places. A direct evaluation of the same wave angles gives $257.990\ \text{kPa}$.

The figure is a plain channel section. Each dimension is tied to the feature it measures.

## Why this does not repeat the registry

The lung-mixing prompt is withdrawn. The prompt listed the content constants and the saturation table, and the blind solver used the textbook mixing formula at once.

This item asks for the upper-wall pressure above a ramp. The miss is stopping after the first wave, when the station sits behind the returning wave. It is not a content mix, not a shield path, and not a lumped wave model.

## Notes (not for the form)

- Hand check: first wave angle $31.8506^\circ$, pressure $149.110\ \text{kPa}$, returning wave angle $37.6827^\circ$, wall pressure $257.990\ \text{kPa}$, which rounds to $258$.
- Station window: $128.773\ \text{mm}$ to $251.201\ \text{mm}$. Station $\text{P}$ is at $180\ \text{mm}$.
- `verify_task47v2.py` repeats the rounded chain and a direct evaluation.
- No local blind solver is installed in this workspace. This prompt still needs the external blind check.
