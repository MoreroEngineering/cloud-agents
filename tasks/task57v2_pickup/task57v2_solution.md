# Golden solution

The plate is $4.00\ \text{mm}$ thick and both faces are open, so the half thickness is

$$
L = \frac{4.00\ \text{mm}}{2} = 2.00\ \text{mm} = 2.00000 \times 10^{-3}\ \text{m}.
$$

The kinetics are zero order. The rate stays at $k_0 = 8.00\ \text{mol/m}^3/\text{s}$ until the reactant is gone, and then it stops. Diffusion and reaction together can empty the pores before the midplane.

Put $s = 0$ at the front where the concentration first hits zero, and let $s$ increase toward the nearer face. At that front the concentration and its slope are both zero. In the active layer the balance is

$$
D \frac{d^2 C}{ds^2} = k_0.
$$

Integrate twice with $C(0) = 0$ and $C'(0) = 0$:

$$
C(s) = \frac{k_0}{2D} s^2.
$$

At the face, $s = \delta$ and $C = C_s = 10.0\ \text{mol/m}^3$, so

$$
\delta = \sqrt{\frac{2 D C_s}{k_0}} = \sqrt{\frac{2 \times 1.00 \times 10^{-6} \times 10.0}{8.00}} = \sqrt{2.50000 \times 10^{-6}} = 1.58114 \times 10^{-3}\ \text{m}.
$$

This depth is smaller than the half thickness:

$$
1.58114 \times 10^{-3}\ \text{m} < 2.00000 \times 10^{-3}\ \text{m}.
$$

So the plate has a dead core. From the midplane out to $L - \delta$ the concentration is zero and nothing reacts. Only the two outer layers of thickness $\delta$ are active.

The actual rate, per unit face area, is $k_0 \delta$ on each face. The rate with no diffusion limit would be $k_0 L$ on each face. The effectiveness factor is therefore

$$
\eta = \frac{\delta}{L} = \frac{1.58114 \times 10^{-3}}{2.00000 \times 10^{-3}} = 0.790569.
$$

To 3 significant figures the effectiveness factor is $0.791$.

The first-order slab formula does not apply. That formula needs a rate proportional to concentration. Here the rate does not fall as the concentration falls, so the profile is a parabola that hits zero, not a cosh curve that stays positive.

## Check

`verify_task57v2.py` repeats the arithmetic, rebuilds the face concentration from the parabola, marches the same balance by finite differences, and recovers $\eta$ from the face flux. The face concentration comes back as $10.0\ \text{mol/m}^3$, and both routes give $\eta = 0.790569$.
