# Golden solution

The plate is $4.00\ \text{mm}$ thick and both faces are open, so the half thickness is

$$
L = \frac{4.00\ \text{mm}}{2} = 2.00000 \times 10^{-3}\ \text{m}.
$$

The kinetics are zero order. While the reactant is present the rate stays at $k_0 = 8.00\ \text{mol/m}^3/\text{s}$. The face concentration is not the bulk concentration, because the film has a finite coefficient.

First check the case with no film, just to see the size of the internal drop. If the face sat at the bulk value $20.0\ \text{mol/m}^3$ and the plate stayed fully active, the drop from face to midplane would be

$$
\frac{k_0 L^2}{2D} = \frac{8.00 \times (2.00000 \times 10^{-3})^2}{2 \times 1.00 \times 10^{-6}} = 16.0000\ \text{mol/m}^3.
$$

The midplane would still hold $4.00000\ \text{mol/m}^3$, so that case is fully penetrated. The film changes this.

Assume for a moment that the plate is still fully penetrated. The flux into one face is then $k_0 L$, and the film balance is

$$
k_g (C_b - C_s) = k_0 L.
$$

$$
C_s = 20.0 - \frac{8.00 \times 2.00000 \times 10^{-3}}{2.00 \times 10^{-3}} = 12.0000\ \text{mol/m}^3.
$$

The same internal drop of $16.0000\ \text{mol/m}^3$ would drive the midplane to $12.0000 - 16.0000 = -4.00000\ \text{mol/m}^3$. That is impossible. The reactant runs out before the midplane, and the plate has a dead core.

Put $s = 0$ at the front where the concentration first hits zero, and let $s$ increase toward the nearer face. At that front, $C = 0$ and $C' = 0$. In the active layer,

$$
D \frac{d^2 C}{ds^2} = k_0,
$$

so

$$
C(s) = \frac{k_0}{2D} s^2.
$$

The active depth and the face concentration are then related by

$$
\delta = \sqrt{\frac{2 D C_s}{k_0}}.
$$

The flux into one face equals the reaction in that active layer, $k_0 \delta$, and it also equals the film flux:

$$
k_g (C_b - C_s) = \sqrt{2 D k_0 C_s}.
$$

Let $u = \sqrt{C_s}$. Then

$$
k_g u^2 + \sqrt{2 D k_0}\, u - k_g C_b = 0.
$$

$$
\sqrt{2 D k_0} = \sqrt{2 \times 1.00 \times 10^{-6} \times 8.00} = 4.00000 \times 10^{-3}\ \text{mol}^{1/2}/(\text{m}^{1/2}\,\text{s}).
$$

$$
u^2 + 2.00000\, u - 20.0000 = 0.
$$

$$
u = -1.00000 + \sqrt{21.0000} = 3.58258\ \text{mol}^{1/2}/\text{m}^{3/2}.
$$

$$
C_s = 12.8348\ \text{mol/m}^3.
$$

$$
\delta = \sqrt{\frac{2 \times 1.00 \times 10^{-6} \times 12.8348}{8.00}} = 1.79128 \times 10^{-3}\ \text{m}.
$$

This depth is smaller than the half thickness, so the dead core is real.

The actual rate per face is $k_0 \delta$. The reference rate per face is $k_0 L$. The effectiveness factor is

$$
\eta = \frac{\delta}{L} = \frac{1.79128 \times 10^{-3}}{2.00000 \times 10^{-3}} = 0.895640.
$$

To 3 significant figures the effectiveness factor is $0.896$.

The first-order slab formula does not apply. The prompt says the rate stays constant until the concentration is zero.

## Check

`verify_task57v2.py` solves the same quadratic, checks the film flux against $k_0 \delta$, and confirms that the full-penetration guess drives the midplane negative. It also repeats the carbonate check: all three platform blocks returned $50.3\ \text{K}$, which is the exact ideal-solution drop.
