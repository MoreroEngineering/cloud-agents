# Task 58 submission

## Subdomain

Mechanical Engineering

## Prompt

A stepped steel shaft sits in two bearings. Call the gear seat $\text{G}$ and the pulley seat $\text{P}$. The shaft stays linear elastic, and the bearings do not move.

In the first test a downward load of $400\ \text{N}$ is put at $\text{G}$ only. Seat $\text{G}$ moves down $0.200\ \text{mm}$ and seat $\text{P}$ moves down $0.120\ \text{mm}$. That load is then removed.

In the second test a downward load of $650\ \text{N}$ is put at $\text{P}$ only. Find the downward movement of seat $\text{G}$ in this second test, in $\text{mm}$.

The answer should be expressed in $\text{mm}$. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.

## Final Answer

$0.195$

## Golden solution

Step 1: In the first test the load $400\ \text{N}$ at $\text{G}$ moves $\text{P}$ by $0.120000\ \text{mm}$, so the cross flexibility is $\frac{0.120000}{400.000} = 0.000300000\ \text{mm/N}$.

Step 2: The shaft is linear elastic, so Maxwell reciprocity gives the other cross flexibility as the same value, $0.000300000\ \text{mm/N}$.

Step 3: In the second test the load $650\ \text{N}$ at $\text{P}$ moves $\text{G}$ by $0.000300000 \times 650.000 = 0.195000\ \text{mm}$.

Step 4: To 3 significant figures that movement is $0.195\ \text{mm}$.

Final Answer: $0.195$

## Trap answer

$0.325$

That comes from scaling the direct movement of $\text{G}$ in the first test, $0.200 \times \frac{650}{400} = 0.325$.

## Distractors

$0.325$
$0.120$
$0.074$
$0.200$
$0.280$

$0.325$: scales the direct movement at $\text{G}$ by the load ratio.
$0.120$: reports the first-test movement at $\text{P}$ with no load scaling.
$0.074$: scales the cross movement by the inverted load ratio $\frac{400}{650}$.
$0.200$: reports the first-test movement at $\text{G}$.
$0.280$: adds the two first-test movements and scales by a guessed factor.

## Error type

Conceptual or reasoning error

## New error type

Cross flexibility taken from the direct reading, not from the measured movement at the other seat.

The first test gives two movements. The movement of $\text{G}$ under a load at $\text{G}$ is the direct flexibility of $\text{G}$. The movement of $\text{P}$ under that same load is the cross flexibility. The second test loads $\text{P}$ and asks for the movement at $\text{G}$, so only the cross flexibility applies, scaled by reciprocity. A solver who scales the direct reading gets $0.325$. The true movement is $0.195$.

## Why the siphon package was replaced

The earlier siphon prompt, answer $7.32$, trap $10.7$, does not pass this audit.

The prompt said the pipe stays full of water, then the golden set the crest pressure at the vapor pressure. At vapor pressure the liquid column can break, so those two statements fight each other.

The vapor-pressure and crest numbers also point straight at the cavitation check.

Pipeline-summit vapor pressure was already a dead probe in the Task 46 notes. Cavitating venturi and pore-water cavitation probes were solved as well.

The form text had no KaTeX, no four-sentence closing block, no Step N golden, and no five distractors.

## Fairness check

Both loads, both first-test movements, the linear-elastic shaft, and the fixed bearings are in the prompt. No extra constant is needed. A person can do the three arithmetic steps by hand. The direct reading is there because the first test reports both seats, and the wrong path uses it.

## Registry check

I read `/cursor/stores/bot/hurricane-memory/hurricane-error-type-registry.md`. This type is not in Types used. It is not stability, not core saturation timing, not the Task 58 shell, cage, or lathe, and not the Task 60 thread-sheet type. The guide lists implicit data inference as a strategy nobody had built. This task uses one measured cross movement to get the movement the second test asks for.

Claude CLI is not on this machine, so I could not run the clean Opus and Sonnet gate.
