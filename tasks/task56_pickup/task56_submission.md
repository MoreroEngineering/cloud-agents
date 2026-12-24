# Task 56 submission, text only, thick toroid

Lane: 34539 Text, Task 56.
Answer type: Decimal.
Subdomain: Electrical Engineering, Electromagnetics.
Final answer field: `$657$`
Error type of the failing response: Conceptual or reasoning error.

## Prompt

```
A toroidal core of rectangular section is wound with $250$ turns. The core is non-magnetic. Its inner radius is $12.0\ \text{mm}$, its outer radius is $84.0\ \text{mm}$, and its height is $18.0\ \text{mm}$. The winding is spread evenly around the core, and it carries $1.50\ \text{A}$. Take the permeability of free space as $1.257 \times 10^{-6}\ \text{H/m}$. Leakage flux is left out. What is the flux linkage of the winding?

The answer should be expressed in $\mu\text{Wb}$. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.
```

## Final answer

```
$657$
```

## Trap answer

```
$506$
```

The mean radius is $48.0\ \text{mm}$. A uniform field at that radius, times the section area, gives $506.395\ \mu\text{Wb}$, which is $506$ to 3 significant figures.

## Error type

The thin-toroid shortcut is used on a core whose radial thickness is large.

This is a new kin of the implicitly broken approximation family. Sandro allowed one new kin of that family for Task 56 on 2026-12-23. It is not lumped-wave travel, mirror walls, shell edge bending, ion migration, an overlap joint, photon tunnelling, a body diode, thread as a sheet, or a tension field.

The core runs from $12.0\ \text{mm}$ to $84.0\ \text{mm}$. The field falls as $1/r$, so a single value at the mean radius is outside its range. The flux needs the log. The prompt never says thin, mean radius, or uniform field.

## Distractors

```
$506$
$766$
$591$
$338$
$289$
```

$506$: field taken as uniform at the mean radius $48.0\ \text{mm}$.

$766$: field taken as uniform at the geometric mean radius $\sqrt{12.0 \times 84.0} = 31.7490\ \text{mm}$.

$591$: mean-radius field times the wrong area $h b$, with the outer radius used as the radial width.

$338$: path radius taken as the radial width $72.0\ \text{mm}$.

$289$: field taken as uniform at the outer radius $84.0\ \text{mm}$.

## Failure justification

The response uses the mean radius. It puts the field at $48.0\ \text{mm}$, multiplies by the section area, and reports $506\ \mu\text{Wb}$.

The turns, the current and $\mu_0$ can all be right. The wrong piece is the uniform field.

The core is thick. $B$ falls as $1/r$ from the inner radius to the outer radius, so the flux is the log integral, not $B$ at the mean radius times the area. That integral gives $656.935\ \mu\text{Wb}$, which is $657$ to 3 significant figures.

The miss is the thin-core shortcut on a thick core. It is not a slip in the arithmetic.

## Golden solution

```
Step 1: The inner radius is $a = 12.0\ \text{mm} = 0.0120000\ \text{m}$.

Step 2: The outer radius is $b = 84.0\ \text{mm} = 0.0840000\ \text{m}$.

Step 3: The height is $h = 18.0\ \text{mm} = 0.0180000\ \text{m}$.

Step 4: The radius ratio is $\frac{b}{a} = \frac{0.0840000}{0.0120000} = 7.00000$.

Step 5: The log of that ratio is $\ln 7.00000 = 1.94591$.

Step 6: The ampere-turns are $N I = 250 \times 1.50 = 375.000\ \text{A}$.

Step 7: Then $\mu_0 N I = 1.25700 \times 10^{-6} \times 375.000 = 4.71375 \times 10^{-4}\ \text{T}\cdot\text{m}$.

Step 8: The full turn is $2\pi = 6.28319$.

Step 9: So $\frac{\mu_0 N I}{2\pi} = \frac{4.71375 \times 10^{-4}}{6.28319} = 7.50216 \times 10^{-5}\ \text{T}\cdot\text{m}$.

Step 10: On a circle of radius $r$ inside the core, Ampere's law gives $B(r) = \frac{\mu_0 N I}{2\pi r}$. The field is larger near the hole than at the outer rim.

Step 11: A strip of the section has area $h\, dr$, so the flux through one turn is $\Phi_1 = \frac{\mu_0 N I}{2\pi} h \ln\frac{b}{a}$.

Step 12: The height factor is $7.50216 \times 10^{-5} \times 0.0180000 = 1.35039 \times 10^{-6}\ \text{Wb}$.

Step 13: One turn then links $\Phi_1 = 1.35039 \times 10^{-6} \times 1.94591 = 2.62774 \times 10^{-6}\ \text{Wb}$.

Step 14: The $250$ turns link $\lambda = 250 \times 2.62774 \times 10^{-6} = 6.56935 \times 10^{-4}\ \text{Wb}$.

Step 15: That is $656.935\ \mu\text{Wb}$, which is $657\ \mu\text{Wb}$ to 3 significant figures.

Final Answer: $657$
```

## Notes, not for the form

The tilted search-coil package did not pass the audit. Its trap keeps the flat textbook span after the prompt says the coil is swung. That is the default-layout type in the registry. The package also left $\mu_0$ out of the prompt, used distractors $72.8$ and $400$ beside the integer answer $146$, and packed several calculations into one golden step.

The Claude CLI is not installed in this environment, so the clean Opus and Sonnet gate was not run. The numbers above were checked with `verify_task56.py`.
