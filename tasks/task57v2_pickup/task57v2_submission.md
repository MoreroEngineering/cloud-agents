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

Platform result, 2026-12-24: blocks 1, 2 and 3 all returned $50.3$. All three blocks used the stated ideal-solution model and solved the problem. The carbonate prompt is dead, 0 of 3 failed.

The sealed argon cell stays out as well. Its golden uses $c_p/c_v = 5/3$, and the prompt does not give that ratio.

The first catalyst draft gave the face concentration and asked only for the zero-order depth. That is one square root. This version hides the face concentration behind a gas film, and the film is what creates the dead core.

## Subdomain

Chemical reaction engineering (catalysis).

## Prompt

```
A flat porous catalyst plate is $4.00\ \text{mm}$ thick. The edges are sealed. Both faces sit in a gas whose bulk reactant concentration is $20.0\ \text{mol/m}^3$. Reactant reaches each face through a gas film with mass-transfer coefficient $2.00 \times 10^{-3}\ \text{m/s}$. Inside the pores the reactant moves only by diffusion, with effective diffusivity $1.00 \times 10^{-6}\ \text{m}^2/\text{s}$. The plate is isothermal and the pores are at steady state.

Wherever the reactant concentration is above zero, the reaction rate is $8.00\ \text{mol}$ per cubic metre of plate per second. Where the concentration has fallen to zero, the rate is zero.

The effectiveness factor is the actual rate of reaction in the plate divided by the rate the same plate would have if the reactant concentration were $20.0\ \text{mol/m}^3$ everywhere in the pores. What is the effectiveness factor?

The answer is a dimensionless number. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.
```

Answer type: Decimal. Final answer: $0.896$.

## Golden solution

See `task57v2_solution.md`. Short form:

1. Half thickness $L = 2.00000 \times 10^{-3}\ \text{m}$.
2. With no film the plate would stay fully penetrated, and the effectiveness would be $1$.
3. With the film, a full-penetration guess puts the face at $12.0000\ \text{mol/m}^3$ and the midplane at $-4.00000\ \text{mol/m}^3$. That guess fails.
4. Dead-core balance: $k_g (C_b - C_s) = \sqrt{2 D k_0 C_s}$.
5. $C_s = 12.8348\ \text{mol/m}^3$, $\delta = 1.79128 \times 10^{-3}\ \text{m}$.
6. $\eta = \delta / L = 0.895640$, which is $0.896$.

## Trap answer

$1.00$.

Zero-order kinetics keep the rate constant while any reactant remains. With no film, the midplane stays at $4.00\ \text{mol/m}^3$, the whole plate reacts, and the effectiveness is $1$. The film lowers the face concentration far enough for the reactant to run out inside the plate. The active depth is then $1.79\ \text{mm}$, not $2.00\ \text{mm}$, and the effectiveness falls to $0.896$.

A second trap is the first-order slab formula. Linearising the rate at the bulk concentration gives $0.674$ with no film, or $0.531$ with the film Biot number. Both use the wrong kinetics.

## Distractors

$1.00$, $0.674$, $0.531$, $0.866$, $0.791$.

- $1.00$: film ignored, or full penetration kept after the film drop (the trap).
- $0.674$: first-order slab, face taken at the bulk concentration.
- $0.531$: first-order slab with the given film coefficient.
- $0.866$: dead-core depth from the inconsistent face value $12.0\ \text{mol/m}^3$.
- $0.791$: the earlier draft, face fixed at $10.0\ \text{mol/m}^3$ and no film.

## Error type

New type: a gas film ignored on a zero-order catalyst, so a dead core created by the film is missed.

The model sees zero-order kinetics, checks the bulk concentration, finds the plate fully penetrated, and returns $1$. The stated film coefficient drops the face concentration. The full-penetration profile then asks for a negative midplane concentration, so the core is dead and the effectiveness is $0.896$.

No material constant is missing. Bulk concentration, film coefficient, diffusivity, rate, and thickness are all given. The effectiveness factor is defined in the prompt.

This is not core saturation timing and not a stability problem.

## Fairness check

- Every number the golden uses is in the prompt.
- The kinetics are stated, including the cutoff at zero concentration.
- The film coefficient is stated, so the face concentration is determined.
- Isothermal and steady state are stated.
- The asked quantity is defined against the bulk concentration.
- The answer is unique: the full-penetration guess is inconsistent, and the dead-core balance has one positive root.
- Hand solution is a quadratic and a square root.
- `verify_task57v2.py` matches the golden, and a bisection on the same flux balance gives the same face concentration.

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

The old Task 57 note about diffusion-limited pellets gave effectiveness factors in the prompt and asked for a yield. This prompt gives no effectiveness factor.

## QC answers, if a judge asks

If asked why the effectiveness is not 1:
```
Zero-order kinetics give an effectiveness of 1 only while the reactant stays above zero everywhere. The film balance and the pore balance have to hold together. The full-penetration guess puts the face at 12.0 mol/m3, and the internal drop is 16.0 mol/m3, so the midplane would be negative. The reactant runs out inside the plate, and the effectiveness is 0.896.
```

If asked why the first-order formula is wrong:
```
The prompt says the rate is 8.00 mol per cubic metre per second wherever the concentration is above zero, and zero where the concentration is zero. That is zero-order kinetics with a cutoff. The first-order slab formula assumes the rate is proportional to concentration, which this plate does not do.
```
