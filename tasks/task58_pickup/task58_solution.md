# Task 58 solution

The pipe is full, frictionless, and already running. Two checks set the speed. The drop between the two free surfaces gives one candidate speed. The crest gives a second candidate, because the pressure there cannot fall below the vapor pressure. The running speed is the smaller of the two.

## Free-surface candidate

Both tanks are open, so the driving head is the difference of the free-surface elevations.

H = 3.20 - 1.70 = 1.50000 m

V_free = sqrt(2 * g * H) = sqrt(2 * 9.81 * 1.50000) = sqrt(29.4300) = 5.42494 m/s

The exit sits at 0.850 m, under the lower free surface. That exit height does not set the head. The lower tank free surface does.

## Crest candidate

At the upper free surface the pressure is atmospheric and the speed is negligible. At the crest the fastest allowed state is vapor pressure.

p_atm + rho * g * z_upper = p_vap + rho * g * z_crest + (1/2) * rho * V_crest^2

V_crest^2 = 2 * (p_atm - p_vap) / rho + 2 * g * (z_upper - z_crest)

p_atm - p_vap = 101300 - 2340 = 98960.0 Pa

2 * (p_atm - p_vap) / rho = 2 * 98960.0 / 998.0 = 198.317 m^2/s^2

2 * g * (z_upper - z_crest) = 2 * 9.81 * (3.20 - 12.60) = 2 * 9.81 * (-9.40000) = -184.428 m^2/s^2

V_crest^2 = 198.317 - 184.428 = 13.8886 m^2/s^2

V_crest = 3.72675 m/s

## Which limit binds

If the siphon ran at V_free, the crest pressure would be

p_crest = p_atm + rho * g * (z_upper - z_crest) - (1/2) * rho * V_free^2

p_crest = 101300 + 998.0 * 9.81 * (-9.40000) - 0.5 * 998.0 * (5.42494)^2

p_crest = -5415.14 Pa

That absolute pressure is below the vapor pressure of 2340 Pa, and it is not a possible liquid state. So the free-surface speed cannot occur. The crest cap binds.

V = 3.72675 m/s

This is the interaction. The lower tank level sets V_free = 5.42494 m/s. The crest height sets V_crest = 3.72675 m/s. Only after both numbers are in hand is it clear that the crest, not the free-surface drop, sets the flow.

## Flow rate

A = pi * (0.0500)^2 / 4 = 1.96350e-3 m^2

Q = V * A = 3.72675 * 1.96350e-3 = 7.31745e-3 m^3/s

Q = 7.31745 L/s

To three significant figures the answer is 7.32.

## Trap answers

If the crest check is skipped and only the free-surface head is used:

Q = 5.42494 * 1.96350e-3 * 1000 = 10.6518 L/s, which rounds to 10.7.

If the submerged exit elevation is used as the downstream head:

H = 3.20 - 0.850 = 2.35000 m

V = sqrt(2 * 9.81 * 2.35000) = 6.79021 m/s

Q = 13.3326 L/s, which rounds to 13.3.

If the crest is checked but vapor pressure is treated as zero:

V = 4.31022 m/s

Q = 8.46310 L/s, which rounds to 8.46.

## Python check

```python
import math

rho = 998.0
g = 9.81
p_atm = 101.3e3
p_vap = 2.34e3
D = 0.0500
z_upper = 3.20
z_crest = 12.60
z_lower = 1.70

area = math.pi * D * D / 4.0
v_free = math.sqrt(2.0 * g * (z_upper - z_lower))
v_crest = math.sqrt(
    2.0 * (p_atm - p_vap) / rho + 2.0 * g * (z_upper - z_crest)
)
p_crest_at_v_free = (
    p_atm + rho * g * (z_upper - z_crest) - 0.5 * rho * v_free ** 2
)
q_lps = min(v_free, v_crest) * area * 1000.0

print(f"{area:.6e}")
print(f"{v_free:.6f}")
print(f"{v_crest:.6f}")
print(f"{p_crest_at_v_free:.6f}")
print(f"{q_lps:.6f}")
print(f"{q_lps:.3g}")
```

Output:

```
1.963495e-03
5.424942
3.726746
-5415.142000
7.317448
7.32
```

The same numbers come from `verify_task58.py`.
