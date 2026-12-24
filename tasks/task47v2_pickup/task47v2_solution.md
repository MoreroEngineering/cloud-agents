# Golden solution

Step 1: From the picture the active disk has a diameter of $40.0\ \text{mm}$, so its radius is $R = 20.0\ \text{mm} = 0.0200000\ \text{m}$. The detector face sits $20.0\ \text{mm}$ from the disk face, so the axial distance is $d = 0.0200000\ \text{m}$.

Step 2: The activity is $A = 3.60\ \text{GBq} = 3.60000 \times 10^{9}\ \text{Bq}$. Spread uniformly over the disk, the activity per unit area is
$$\sigma = \frac{A}{\pi R^{2}} = \frac{3.60000 \times 10^{9}}{\pi \times (0.0200000)^{2}} = 2.86479 \times 10^{12}\ \text{m}^{-2}\ \text{s}^{-1}.$$

Step 3: The disk radius equals the standoff, so a point-source model does not hold. Each surface element is at its own distance from P. Take a ring of radius $\rho$ and width $d\rho$. Its activity is $\sigma \cdot 2\pi\rho\, d\rho$, and every point on the ring is at distance $\sqrt{d^{2}+\rho^{2}}$ from P.

Step 4: With isotropic emission and no attenuation, the fluence rate at P is
$$\phi = \int_{0}^{R} \frac{\sigma \cdot 2\pi\rho\, d\rho}{4\pi (d^{2}+\rho^{2})} = \frac{\sigma}{2} \int_{0}^{R} \frac{\rho\, d\rho}{d^{2}+\rho^{2}}.$$

Step 5: The integral is $\frac{1}{2}\ln(d^{2}+R^{2}) - \frac{1}{2}\ln(d^{2})$, so
$$\phi = \frac{\sigma}{4} \ln\left(1+\frac{R^{2}}{d^{2}}\right).$$

Step 6: Here $R/d = 1.00000$, so
$$\phi = \frac{2.86479 \times 10^{12}}{4} \ln(2) = 7.16197 \times 10^{11} \times 0.693147 = 4.96430 \times 10^{11}\ \text{m}^{-2}\ \text{s}^{-1}.$$

Step 7: In the requested unit that is $4.96430$. To 3 significant figures the answer is $4.96$.

A direct midpoint sum of the same ring integral, with $200000$ rings, gives $4.96430 \times 10^{11}\ \text{m}^{-2}\ \text{s}^{-1}$ as well.

Final Answer: $4.96$

# Python verification

```python
import math

A = 3.60e9
R = 0.0200
d = 0.0200
sigma = A / (math.pi * R * R)
phi = (sigma / 4.0) * math.log(1.0 + (R / d) ** 2)
print(sigma, phi, phi / 1e11)
```

The printed fluence rate is $4.96430 \times 10^{11}\ \text{m}^{-2}\ \text{s}^{-1}$.
