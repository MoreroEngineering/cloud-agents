# Task 57 v2 submission

## Why the catalyst plate was replaced

I read the Hurricane memory at `/cursor/stores/bot/hurricane-memory/`, including the error type registry and the form rules.

The catalyst plate prompt, answer $0.896$, trap $1.00$, does not pass that audit.

The main trap leaves out the gas film. The film coefficient is named in the prompt. That is the used "missed real effect" family: a stated correction is dropped and the answer moves. The second trap puts the first-order slab formula on zero-order kinetics. That is the used "textbook formula used without its condition" family.

The package also broke form rules. The closing paragraph was not the four required sentences. The golden was not in Step N form. The distractor $1.00$ is outside the decade of $0.896$ and does not have the same number of decimal places.

So I replaced the task. The new prompt is below.

The carbonate check from the earlier pickup still stands. All three platform blocks returned $50.3\ \text{K}$, which is the ideal-solution liquidus drop. That prompt is dead.

## Subdomain

Fluid mechanics.

## Prompt

```
Two straight horizontal pipes are joined end to end. The first pipe has an inside diameter of $40.0\ \text{mm}$ and a length of $10.0\ \text{m}$. The second pipe has an inside diameter of $20.0\ \text{mm}$ and a length of $5.00\ \text{m}$. The same oil flows steadily through both pipes. The flow is laminar and fully developed in each pipe. The oil is Newtonian and incompressible. The pressure at the inlet of the first pipe is $60.0\ \text{kPa}$ above the pressure at the outlet of the second pipe. Entrance and exit losses are negligible. What is the shear stress at the wall of the second pipe?

The answer should be expressed in $\text{Pa}$. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.
```

Answer type: Decimal. Final answer: $53.3$.

## Golden solution

```
Step 1: I convert the first diameter to metres. $D_A = 0.0400\ \text{m}$.

Step 2: I convert the second diameter to metres. $D_B = 0.0200\ \text{m}$.

Step 3: I convert the pressure drop to pascals. $\Delta P = 60000.0\ \text{Pa}$.

Step 4: The flow is laminar, Newtonian, steady and fully developed, so the pressure drop on a pipe is proportional to $\frac{L}{D^4}$. The viscosity and the flow rate are the same in both pipes, so they cancel in the ratio.

Step 5: The fourth power of the first diameter is $D_A^4 = (0.0400)^4 = 2.56000 \times 10^{-6}\ \text{m}^4$.

Step 6: The fourth power of the second diameter is $D_B^4 = (0.0200)^4 = 1.60000 \times 10^{-7}\ \text{m}^4$.

Step 7: For the first pipe, $\frac{L_A}{D_A^4} = \frac{10.0}{2.56000 \times 10^{-6}} = 3.90625 \times 10^{6}\ \text{m}^{-3}$.

Step 8: For the second pipe, $\frac{L_B}{D_B^4} = \frac{5.00}{1.60000 \times 10^{-7}} = 3.12500 \times 10^{7}\ \text{m}^{-3}$.

Step 9: The ratio of the two pressure drops is $\frac{\Delta P_A}{\Delta P_B} = \frac{3.90625 \times 10^{6}}{3.12500 \times 10^{7}} = 0.125000$.

Step 10: The two drops add up to the given total, so $\Delta P_B = \frac{60000.0}{1.12500} = 53333.3\ \text{Pa}$.

Step 11: In fully developed pipe flow the wall shear follows from a force balance on the oil in the pipe. It does not need the viscosity. For the second pipe, $\tau_B = \frac{\Delta P_B D_B}{4 L_B}$.

Step 12: I put in the numbers from the displayed drop: $\tau_B = \frac{53333.3 \times 0.0200}{4 \times 5.00} = 53.3333\ \text{Pa}$.

Step 13: To $3$ significant figures the wall shear stress is $53.3\ \text{Pa}$.

Final Answer: $53.3$
```

Final Answer field: `$53.3$`

## Trap answer

$30.0$.

The total drop is split equally between the two pipes, $30.0\ \text{kPa}$ each. The second pipe then has wall shear $30.0\ \text{Pa}$. The laminar drop is not equal. It follows $L/D^4$, so the second pipe takes $53.3333\ \text{kPa}$ and the wall shear is $53.3\ \text{Pa}$.

## Distractors

```
$20.0$
$30.0$
$40.0$
$48.0$
$60.0$
```

- $20.0$: the drop is split by length alone, so the second pipe takes $20.0\ \text{kPa}$.
- $30.0$: the drop is split equally. This is the trap.
- $40.0$: the drop is split by $L/D^2$ instead of $L/D^4$.
- $48.0$: the drop is split by $L/D^3$ instead of $L/D^4$.
- $60.0$: the whole $60.0\ \text{kPa}$ is put on the second pipe.

Each value has one decimal place, sits between $10.0$ and $99.9$, and is more than 2 percent from $53.3$ and from the other distractors.

## Error type

Conceptual or reasoning error.

The mistake is implicit data inference. The prompt does not give the viscosity or the flow rate. A solver that treats those as missing data stops, or guesses them. They are not needed. The laminar drops split in the ratio $L/D^4$, and the wall shear then follows from the force balance on the second pipe.

Kinship, said plainly: Task 57 v1 used a cousin of this family, a describing word that carried a radiation condition. This prompt does not use a describing word, and it does not use mirror walls. The missing-looking data are the viscosity and the flow rate, and the stated laminar series closes both.

This is not a missed real effect, not a formula used outside its condition, not core saturation, and not a stability problem.

## Fairness check

- Every number the golden uses is in the prompt.
- Laminar, Newtonian, steady, fully developed, horizontal flow is stated, so the $L/D^4$ split is the right one.
- Entrance and exit losses are stated as negligible.
- The pipes are horizontal, so the golden does not use $g$.
- The wall shear does not need the viscosity.
- The answer is unique.
- A person can do it by hand with a calculator.
- `verify_task57v2.py` checks the displayed golden lines and the five distractors.

## Why this does not repeat the registry

I checked the new prompt against every type listed in `hurricane-error-type-registry.md`.

Kept off:

- picture reads, counting, sampled records
- stability family and core saturation timing
- missed real effect, including friction heating
- rainflow and cycle pairing
- stroke-start value held for the whole stroke
- added mass and co-moving fluid
- fibre or thread layer treated as a sheet
- tension field in a thin film
- lumped model for a fast event
- mirror walls
- ion migration
- overlap joints and shear lag
- shell edge bending
- welded joints as pins
- default layout
- photon-assisted tunnelling
- body diode and other threshold parts
- hydrogen isotopes sharing sites in a metal
- carbonate Temkin activity
- sealed-cell $c_p/c_v$
- catalyst effectiveness and pore diffusion

## QC answers, if a judge asks

If asked why viscosity is not given:
```
The viscosity cancels. Both pipes carry the same laminar flow, so the pressure drops split as $L/D^4$. The wall shear on the second pipe is then $\Delta P_B D_B / (4 L_B)$, which is a force balance and does not use the viscosity.
```

If asked why the drops are not equal:
```
The pipes have different diameters and lengths. In laminar flow the narrower pipe takes most of the drop. Here the second pipe takes $53.3333\ \text{kPa}$ of the $60.0\ \text{kPa}$, not half.
```
