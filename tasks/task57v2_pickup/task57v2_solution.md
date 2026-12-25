Step 1: I convert the tube diameter to metres. $D = 0.0200\ \text{m}$.

Step 2: I take $\pi = 3.142$. The tube area is $A = \frac{\pi D^2}{4} = \frac{3.142 \times (0.0200)^2}{4} = 0.000314200\ \text{m}^2$.

Step 3: The laminar friction group starts with $32\mu L = 32 \times 0.0800 \times 6.40 = 16.3840\ \text{Pa}\cdot\text{s}\cdot\text{m}$.

Step 4: The denominator of that group is $\rho D^2 = 900 \times (0.0200)^2 = 0.360000\ \text{kg}/\text{m}$.

Step 5: The friction coefficient is $\frac{32\mu L}{\rho D^2} = \frac{16.3840}{0.360000} = 45.5111\ \text{m}/\text{s}$.

Step 6: The available head term is $gH = 9.81 \times 3.00 = 29.4300\ \text{m}^2/\text{s}^2$.

Step 7: I first use the fully developed laminar energy balance and then check that choice. With $\alpha = 2$ and negligible entrance loss, $gH = V^2 + 45.5111\, V$.

Step 8: The square of the friction coefficient is $(45.5111)^2 = 2071.26\ \text{m}^2/\text{s}^2$.

Step 9: Four times the head term is $4 \times 29.4300 = 117.720\ \text{m}^2/\text{s}^2$.

Step 10: The discriminant is $2071.26 + 117.720 = 2188.98\ \text{m}^2/\text{s}^2$.

Step 11: The square root of the discriminant is $\sqrt{2188.98} = 46.7865\ \text{m}/\text{s}$.

Step 12: The mean speed is $V = \frac{-45.5111 + 46.7865}{2} = 0.637700\ \text{m}/\text{s}$.

Step 13: The Reynolds number is $\mathrm{Re} = \frac{900 \times 0.637700 \times 0.0200}{0.0800} = 143.483$. The flow is laminar.

Step 14: The laminar entrance length is about $0.0600\,\mathrm{Re}\,D$, so $\frac{L_e}{D} = 0.0600 \times 143.483 = 8.60898$.

Step 15: That entrance length is $L_e = 8.60898 \times 0.0200 = 0.172180\ \text{m}$. The tube is $6.40\ \text{m}$ long, so the exit profile is fully developed.

Step 16: Let $\xi = \frac{r}{R}$. The laminar profile is $\frac{u}{V} = 2(1-\xi^2)$.

Step 17: The kinetic-energy factor is $\alpha = \int_0^1 \left[2(1-\xi^2)\right]^3 2\xi\, d\xi = 8\int_0^1 w^3\, dw = 2$, with $w = 1-\xi^2$.

Step 18: The momentum factor is $\beta = \int_0^1 \left[2(1-\xi^2)\right]^2 2\xi\, d\xi = 8\left[\frac{1}{2}-\frac{1}{2}+\frac{1}{6}\right] = \frac{4}{3}$.

Step 19: I take a control volume around the tank, the tube and the oil. Gauge pressure is zero on the free surface and on the free jet, and the wall shear is internal, so the holding force equals the jet momentum flux.

Step 20: The mass flow rate is $\dot{m} = \rho A V = 900 \times 0.000314200 \times 0.637700 = 0.180329\ \text{kg}/\text{s}$.

Step 21: The holding force is $F = \beta \dot{m} V = \frac{4}{3} \times 0.180329 \times 0.637700 = 0.153328\ \text{N}$.

Step 22: To $3$ significant figures the force is $0.153\ \text{N}$.

Final Answer: $0.153$
