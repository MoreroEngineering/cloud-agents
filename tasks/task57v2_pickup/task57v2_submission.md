# Task 57 v2 submission package

Lane: text, fluids, thermodynamics, chemical engineering. Slot 57a1e.

## Molten-carbonate check

The Dec 24 carbonate prompt asked how far below $996\ \text{K}$ solid first appears in a $75.0\ \text{mol}\%$ $\text{Li}_2\text{CO}_3$ / $25.0\ \text{mol}\%$ $\text{K}_2\text{CO}_3$ melt. Pure $\text{Li}_2\text{CO}_3$ melts at $996\ \text{K}$, the enthalpy of fusion is $44.8\ \text{kJ/mol}$, the solid is pure $\text{Li}_2\text{CO}_3$, and the melt is an ideal solution.

Schröder-van Laar with activity equal to the formula mole fraction:

$$
\ln 0.750 = -\frac{44800}{8.314}\left(\frac{1}{T} - \frac{1}{996}\right).
$$

That gives $T = 945.712\ \text{K}$, so the drop is $50.2879\ \text{K}$, which is $50.3\ \text{K}$ to 3 significant figures. The dilute form $R T_m^2 (1-x)/\Delta H_{\text{fus}}$ gives $46.0\ \text{K}$, a different number. So $50.3\ \text{K}$ is the exact ideal-solution result for the prompt as written.

Temkin mixing of the ions would set $a = 0.750^2 = 0.5625$ and give a drop of $95.7\ \text{K}$. The prompt never says the melt is ionic and never names Temkin. The earlier draft that keyed $95.7$ and treated $50.3$ as the trap is not judge-safe.

Platform result, 2026-12-24: blocks 1 and 2 both returned $50.3$. Both blocks used the stated ideal-solution model and solved the problem. The carbonate prompt is dead. Block 3 was not reported.

The sealed argon cell stays out as well. Its golden uses $c_p/c_v = 5/3$, and the prompt does not give that ratio.

## Subdomain

Chemical reaction engineering (catalysis).

## Prompt

```
A flat porous catalyst plate is $4.00\ \text{mm}$ thick. The edges are sealed, and both faces sit in a gas that holds the reactant at $10.0\ \text{mol/m}^3$. That same concentration is the concentration at each face. Inside the pores the reactant moves only by diffusion, with effective diffusivity $1.00 \times 10^{-6}\ \text{m}^2/\text{s}$. The plate is isothermal and the pores are at steady state.

Wherever the reactant concentration is above zero, the reaction rate is $8.00\ \text{mol}$ per cubic metre of plate per second. Where the concentration has fallen to zero, the rate is zero.

The effectiveness factor is the actual rate of reaction in the plate divided by the rate the same plate would have if the reactant concentration were $10.0\ \text{mol/m}^3$ everywhere in the pores. What is the effectiveness factor?

The answer is a dimensionless number. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.
```

Answer type: Decimal. Final answer: $0.791$.

## Golden solution

See `task57v2_solution.md`. Short form:

1. Half thickness $L = 2.00000 \times 10^{-3}\ \text{m}$.
2. Zero-order balance $D C'' = k_0$, with $C = 0$ and $C' = 0$ at the front where the reactant runs out.
3. Active depth $\delta = \sqrt{2 D C_s / k_0} = 1.58114 \times 10^{-3}\ \text{m}$.
4. $\delta < L$, so the core is dead.
5. $\eta = \delta / L = 0.790569$, which is $0.791$.

## Trap answer

$0.529$.

A common slip is to turn the given rate into a first-order constant $k_1 = k_0 / C_s = 0.800\ \text{s}^{-1}$ and then use the flat-plate formula

$$
\phi = L \sqrt{k_1 / D} = 1.78885, \qquad \eta = \tanh \phi / \phi = 0.528629.
$$

That is $0.529$ to 3 significant figures. It is the wrong kinetics. The prompt says the rate stays at $8.00\ \text{mol/m}^3/\text{s}$ until the concentration is zero. A first-order rate would fall as the concentration falls, and the reactant would never hit zero inside the plate.

## Distractors

$0.529$, $1.00$, $0.395$, $0.836$, $0.559$.

- $0.529$: first-order slab with $k_1 = k_0/C_s$ (the trap).
- $1.00$: diffusion ignored, full plate taken as active.
- $0.395$: the full $4.00\ \text{mm}$ thickness used as $L$.
- $0.836$: sphere first-order formula with radius $2.00\ \text{mm}$.
- $0.559$: first-order asymptote $1/\phi$ with the first-order $\phi$.

## Error type

New type: a stated zero-order catalyst rate treated with the first-order Thiele formula.

The model reads a porous catalyst and writes the textbook first-order effectiveness. The prompt states zero-order kinetics in plain words, including the cutoff at zero concentration. Those words fix a dead core and $\eta = \delta/L$. No material constant is missing. Diffusivity, face concentration, rate, and thickness are all given. The effectiveness factor is defined in the prompt.

This is not core saturation timing and not a stability problem.

## Fairness check

- Every number the golden uses is in the prompt.
- The kinetics are stated, including what happens at zero concentration.
- Face concentration is stated, so no film coefficient is needed.
- Isothermal and steady state are stated.
- The asked quantity is defined.
- The answer is unique: $\delta < L$, so $\eta = 0.791$ and not $1$.
- Hand solution is a square root and a ratio.
- `verify_task57v2.py` matches the golden to more than 6 figures.

## Why this does not repeat the registry

The cloud-agents repo has no Hurricane registry file. The synced practice notes and `picture_claims.md` were checked instead.

Used or banned types kept off this prompt:

- mirror walls and specular radiation (Task 57 v1)
- continuum transport used in free-molecular flow
- sealed-cell conduction with the constant-pressure diffusivity
- ionic activity counted as a formula mole fraction, including the carbonate Temkin draft
- salt dissociation in a centrifuge
- square-entry rotational gap flow
- ion migration, skin depth, plating
- shell-edge bending and end restraint
- a part that the solver's own result switches on
- fibre layer treated as a continuous sheet
- missed effect, added mass, cycle pairing
- core saturation timing
- stability family

The old Task 57 note about diffusion-limited pellets gave effectiveness factors in the prompt and asked for a yield. This prompt gives no effectiveness factor and asks for the factor itself, from stated zero-order kinetics.

## QC answers, if a judge asks

If asked why the first-order formula is wrong:
```
The prompt says the rate is 8.00 mol per cubic metre per second wherever the concentration is above zero, and zero where the concentration is zero. That is zero-order kinetics with a cutoff. The first-order slab formula assumes the rate is proportional to concentration, which this plate does not do.
```

If asked whether the core can stay active:
```
The active depth is 1.58 mm and the half thickness is 2.00 mm. The parabola that starts from zero concentration and zero slope at the front reaches 10.0 mol/m3 at 1.58 mm, so the reactant is already gone before the midplane. The core cannot stay at the face concentration.
```
