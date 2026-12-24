# Task 56 golden solution

The coil is swung about its near side. The far side is therefore not $64.0\ \text{mm}$ farther from the wire. Its distance from the wire axis comes from the triangle formed by the wire, the near side and the far side.

## Step 1

Write the given lengths in metres.

$$
a = 16.0\ \text{mm} = 0.0160000\ \text{m}
$$

$$
b = 64.0\ \text{mm} = 0.0640000\ \text{m}
$$

$$
L = 50.0\ \text{mm} = 0.0500000\ \text{m}
$$

The near side stays $a$ from the wire. The coil width is $b$. The swing angle is $80.0^\circ$.

## Step 2

Find the distance $\rho$ from the wire axis to the far side. The wire, the near side and the far side form a triangle with sides $a$, $b$ and $\rho$. The angle at the near side, between the line back to the wire and the coil, is $180^\circ - 80.0^\circ$. The law of cosines then gives

$$
\rho^{2} = a^{2} + b^{2} + 2ab\cos 80.0^\circ
$$

$$
\cos 80.0^\circ = 0.173648
$$

$$
a^{2} = 2.56000 \times 10^{-4}\ \text{m}^{2}
$$

$$
b^{2} = 4.09600 \times 10^{-3}\ \text{m}^{2}
$$

$$
2ab\cos 80.0^\circ = 2 \times 0.0160000 \times 0.0640000 \times 0.173648 = 3.55631 \times 10^{-4}\ \text{m}^{2}
$$

$$
\rho^{2} = 4.70763 \times 10^{-3}\ \text{m}^{2}
$$

$$
\rho = 0.0686122\ \text{m}
$$

The flat reading would have put the far side at $a + b = 0.0800000\ \text{m}$. The swing pulls it in to $0.0686122\ \text{m}$.

## Step 3

The wire field is azimuthal. At a point a distance $s$ out along the coil, the field component normal to the coil is

$$
B_n = \frac{\mu_0 I}{2\pi\rho(s)^{2}}\left(s + a\cos 80.0^\circ\right)
$$

with

$$
\rho(s)^{2} = a^{2} + s^{2} + 2as\cos 80.0^\circ
$$

The two sides that run across the coil add no extra term. The field has no component along the wire.

## Step 4

Integrate $B_n$ across the width and along the length. The integrand is an exact derivative:

$$
\frac{d}{ds}\ln\rho(s) = \frac{s + a\cos 80.0^\circ}{\rho(s)^{2}}
$$

so the flux through one turn is

$$
\Phi_1 = \frac{\mu_0 I L}{2\pi}\ln\frac{\rho}{a}
$$

The swing enters only through $\rho$. It does not change the form of the log.

## Step 5

$$
\frac{\rho}{a} = \frac{0.0686122}{0.0160000} = 4.28826
$$

$$
\ln 4.28826 = 1.45588
$$

## Step 6

Use $\mu_0 = 4\pi \times 10^{-7}\ \text{H/m}$, so $\mu_0 / 2\pi = 2.00000 \times 10^{-7}\ \text{H/m}$.

$$
\frac{\mu_0 I L}{2\pi} = 2.00000 \times 10^{-7} \times 100 \times 0.0500000 = 1.00000 \times 10^{-6}\ \text{Wb}
$$

$$
\Phi_1 = 1.00000 \times 10^{-6} \times 1.45588 = 1.45588 \times 10^{-6}\ \text{Wb}
$$

## Step 7

The coil has $100$ turns, and the same flux links every turn.

$$
\lambda = 100 \times 1.45588 \times 10^{-6} = 1.45588 \times 10^{-4}\ \text{Wb} = 145.588\ \mu\text{Wb}
$$

To 3 significant figures the flux linkage is $146$.

## Step 8

Check the coplanar limit. If the swing is set to zero, $\rho = a + b = 0.0800000\ \text{m}$ and the same formula gives the textbook result for a flat coil in the plane of the wire. The swing is what changes the number.

A direct midpoint sum of $B_n$ over the tilted rectangle, with $200000$ strips, gives $145.588\ \mu\text{Wb}$ as well. The closed form and the sum agree.

If $\mu_0$ is taken to 4 significant figures as $1.257 \times 10^{-6}\ \text{H/m}$, the linkage is $145.630\ \mu\text{Wb}$, which is still $146$ to 3 significant figures.

## Final Answer

$146$

## Python verification

Run `python3 verify_task56.py`. The script recomputes $\rho$, the log, the flux linkage, the surface integral, the coplanar limit, the 4 significant figure value of $\mu_0$, and the trap answers. It also checks that the 3 significant figure key is $146$ under both values of $\mu_0$, and that the flat-width trap is $161$.
