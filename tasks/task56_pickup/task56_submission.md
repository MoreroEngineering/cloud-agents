# Task 56 submission, text only, square-loop inductance

Lane: 34539 Text, Task 56.
Answer type: Decimal.
Subdomain: Electromagnetics.
Final answer field: `$247$`
Error type of the failing response: Conceptual or reasoning error.

## Prompt

```
A square loop is made of round wire. Each side, measured to the centre of the wire, is $80.0\ \text{mm}$. The wire radius is $1.00\ \text{mm}$. A steady current flows in the loop. Take the permeability of free space as $1.257 \times 10^{-6}\ \text{H/m}$. What is the inductance of the loop?

The answer should be expressed in $\text{nH}$. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.
```

## Final answer

```
$247$
```

## Trap answer

```
$262$
```

Subtracting each opposite-side mutual inductance only once gives $4L_s - 2M = 261.937\ \text{nH}$, which is $262$ to 3 significant figures. The loop inductance is $4(L_s - M) = 246.984\ \text{nH}$, which is $247$.

## Error type

Each opposite-side mutual inductance is counted once, not twice.

The inductance is the sum of the four side self inductances plus the mutual inductance of every pair. Each opposite pair appears twice in that double sum, so the loop value is $4(L_s - M)$. Counting the pair once leaves the answer at $262\ \text{nH}$. The prompt asks for the inductance of the loop and says the current is steady. It does not give the formula.

Grok 4.7 gave $262$. Grok 4.6 gave $247$. Composer 2.5 gave $293$.

## Distractors

```
$202$
$231$
$262$
$277$
$293$
```

$202$: a circular loop of radius $40.0\ \text{mm}$, the half-side, with the DC formula.

$231$: the high-frequency square-loop value, with the internal inductance left out.

$262$: each opposite-side mutual inductance subtracted only once.

$277$: four times the self inductance of one side, with the opposite-side mutual inductance left out.

$293$: the square-loop formula with the bracket $\ln(2a/r) - 1/2$.

## Golden solution

```
Step 1: Each side is $a = 80.0\ \text{mm} = 0.0800000\ \text{m}$, and the wire radius is $r = 1.00\ \text{mm} = 0.00100000\ \text{m}$.

Step 2: The ratio in the straight-wire formula is $\frac{2a}{r} = \frac{0.160000}{0.00100000} = 160.000$.

Step 3: Then $\ln 160.000 = 5.07517$.

Step 4: A steady current fills the wire, so the self inductance of one side is $L_s = \frac{\mu_0 a}{2\pi}\left[\ln\frac{2a}{r} - \frac{3}{4}\right]$, and the bracket is $5.07517 - 0.750000 = 4.32517$.

Step 5: The product $\mu_0 a = 1.25700 \times 10^{-6} \times 0.0800000 = 1.00560 \times 10^{-7}\ \text{H}$.

Step 6: With $2\pi = 6.28319$, the prefactor is $\frac{\mu_0 a}{2\pi} = \frac{1.00560 \times 10^{-7}}{6.28319} = 1.60046 \times 10^{-8}\ \text{H}$.

Step 7: One side has $L_s = 1.60046 \times 10^{-8} \times 4.32517 = 6.92226 \times 10^{-8}\ \text{H}$.

Step 8: Opposite sides are parallel and $a$ apart. With $\sqrt{2} = 1.41421$, the mutual bracket is $\ln(1 + 1.41421) - 1.41421 + 1.00000$.

Step 9: Then $\ln 2.41421 = 0.881372$, so the bracket is $0.881372 - 1.41421 + 1.00000 = 0.467162$.

Step 10: The mutual inductance of one opposite pair is $M = 1.60046 \times 10^{-8} \times 0.467162 = 7.47674 \times 10^{-9}\ \text{H}$.

Step 11: Adjacent sides are perpendicular, so their mutual inductance is zero.

Step 12: Each opposite pair enters twice in the inductance sum, so $L = 4(L_s - M)$.

Step 13: Then $L_s - M = 6.92226 \times 10^{-8} - 7.47674 \times 10^{-9} = 6.17459 \times 10^{-8}\ \text{H}$.

Step 14: So $L = 4 \times 6.17459 \times 10^{-8} = 2.46984 \times 10^{-7}\ \text{H} = 246.984\ \text{nH}$.

Step 15: To 3 significant figures the inductance is $247\ \text{nH}$.

Final Answer: $247$
```

## Check

`python3 tasks/task56_pickup/verify_task56.py` recomputes the golden from the displayed lines and gets `$247$`. The same chain on the Bureau of Standards example, side $100\ \text{cm}$ and wire radius $0.100\ \text{cm}$, gives $5.107\ \mu\text{H}$.
