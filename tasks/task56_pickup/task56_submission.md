# Task 56 submission, text only, finite-wire force

Lane: 34539 Text, Task 56.
Answer type: Decimal.
Subdomain: Electromagnetics.
Final answer field: `$1.56$`
Error type of the failing response: Conceptual or reasoning error.

## Prompt

```
Two straight parallel wires are each $80.0\ \text{mm}$ long. The distance between their centres is $20.0\ \text{mm}$. Each wire carries $50.0\ \text{A}$, in opposite directions. The wires are thin. No other conductor is within $2.00\ \text{m}$ of either wire. Take the permeability of free space as $1.257 \times 10^{-6}\ \text{H/m}$. What is the magnitude of the force on one wire?

The answer should be expressed in $\text{mN}$. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.
```

## Final answer

```
$1.56$
```

## Trap answer

```
$2.00$
```

The infinite-wire formula $\frac{\mu_0 I^2 L}{2\pi d}$ gives $2.00057\ \text{mN}$, which is $2.00$ to 3 significant figures.

## Error type

The infinite straight-wire force formula is used on wires whose length is only four times the spacing.

This is a kin of the implicitly broken approximation family. The wires are $80.0\ \text{mm}$ long and $20.0\ \text{mm}$ apart, so the field of one wire is not constant along the other. The force needs the finite-wire factor $\sqrt{L^2+d^2}-d$. The prompt never says infinite, long-wire, or uniform field.

Grok 4.6 gave the trap value $2.00$. Grok 4.7 gave the finite-wire value $1.56$ on the same wording.

## Distractors

```
$1.00$
$2.00$
$2.06$
$3.12$
$4.00$
```

$1.00$: half of the infinite-wire force.

$2.00$: infinite-wire formula $\frac{\mu_0 I^2 L}{2\pi d}$.

$2.06$: finite factor taken as $\sqrt{L^2+d^2}$, without subtracting $d$.

$3.12$: the forces on the two wires added together.

$4.00$: infinite-wire force doubled.

## Failure justification

The response uses the infinite-wire formula. It puts $B = \frac{\mu_0 I}{2\pi d}$, multiplies by $I L$, and reports $2.00\ \text{mN}$.

The currents, the spacing and $\mu_0$ can all be right. The wrong piece is the uniform field.

Each wire is only $80.0\ \text{mm}$ long, and the spacing is $20.0\ \text{mm}$. The field of one finite wire falls toward the ends of the other, so the force is $\frac{\mu_0 I^2}{2\pi d}\left(\sqrt{L^2+d^2}-d\right)$. That gives $1.56200\ \text{mN}$, which is $1.56$ to 3 significant figures.

The miss is the infinite-wire shortcut on short wires. It is not a slip in the arithmetic.

## Golden solution

```
Step 1: The length of each wire is $L = 80.0\ \text{mm} = 0.0800000\ \text{m}$.

Step 2: The centre spacing is $d = 20.0\ \text{mm} = 0.0200000\ \text{m}$.

Step 3: Then $L^2 + d^2 = 0.00640000 + 0.000400000 = 0.00680000\ \text{m}^2$.

Step 4: The diagonal is $\sqrt{0.00680000} = 0.0824621\ \text{m}$.

Step 5: The finite-length factor is $0.0824621 - 0.0200000 = 0.0624621\ \text{m}$.

Step 6: The product of the currents is $I^2 = 50.0 \times 50.0 = 2500.00\ \text{A}^2$.

Step 7: Then $\mu_0 I^2 = 1.25700 \times 10^{-6} \times 2500.00 = 0.00314250\ \text{N}$.

Step 8: The full turn is $2\pi = 6.28319$.

Step 9: Then $2\pi d = 6.28319 \times 0.0200000 = 0.125664\ \text{m}$.

Step 10: The force per metre of a long pair would be $\frac{\mu_0 I^2}{2\pi d} = \frac{0.00314250}{0.125664} = 0.0250072\ \text{N/m}$.

Step 11: The wires are finite, so the force is $F = 0.0250072 \times 0.0624621 = 0.00156200\ \text{N}$.

Step 12: That is $1.56200\ \text{mN}$, which is $1.56\ \text{mN}$ to 3 significant figures.

Final Answer: $1.56$
```
