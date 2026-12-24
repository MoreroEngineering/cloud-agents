#!/usr/bin/env python3
"""Verify Task 58 siphon flow rate and the main trap answers."""

import math

rho = 998.0  # kg/m^3
g = 9.81  # m/s^2
p_atm = 101.3e3  # Pa
p_vap = 2.34e3  # Pa
D = 0.0500  # m
z_upper = 3.20  # m
z_crest = 12.60  # m
z_lower = 1.70  # m
z_exit = 0.850  # m

area = math.pi * D * D / 4.0
head_free = z_upper - z_lower
v_free = math.sqrt(2.0 * g * head_free)

# Crest limit: absolute pressure at the crest cannot fall below vapor pressure.
# p_atm + rho*g*z_upper = p_vap + rho*g*z_crest + 0.5*rho*v^2
v2_crest = 2.0 * (p_atm - p_vap) / rho + 2.0 * g * (z_upper - z_crest)
v_crest = math.sqrt(v2_crest)

# If the pipe tried to run at the free-surface speed, crest pressure would be
# below vapor pressure, so the crest cap binds.
p_crest_at_v_free = (
    p_atm + rho * g * (z_upper - z_crest) - 0.5 * rho * v_free * v_free
)

v = min(v_free, v_crest)
q_lps = v * area * 1000.0

# Independent check from the crest Bernoulli equation solved for v.
v_check = math.sqrt(
    2.0 * ((p_atm - p_vap) / rho + g * (z_upper - z_crest))
)

# Trap: ignore the crest and use only the free-surface head.
q_trap_free = v_free * area * 1000.0

# Trap: treat the submerged exit elevation as the downstream head.
v_exit = math.sqrt(2.0 * g * (z_upper - z_exit))
q_trap_exit = v_exit * area * 1000.0

# Trap: apply the crest cap but set vapor pressure to zero.
v_vap0 = math.sqrt(2.0 * p_atm / rho + 2.0 * g * (z_upper - z_crest))
q_trap_vap0 = v_vap0 * area * 1000.0


def sig3(x: float) -> str:
    return f"{x:.3g}"


def main() -> None:
    print(f"area_m2 = {area:.6e}")
    print(f"head_free_m = {head_free:.6f}")
    print(f"v_free_m_s = {v_free:.6f}")
    print(f"v2_crest = {v2_crest:.6f}")
    print(f"v_crest_m_s = {v_crest:.6f}")
    print(f"v_check_m_s = {v_check:.6f}")
    print(f"p_crest_at_v_free_Pa = {p_crest_at_v_free:.6f}")
    print(f"q_L_s = {q_lps:.6f}")
    print(f"answer_3sig = {sig3(q_lps)}")
    print(f"trap_free_surface_3sig = {sig3(q_trap_free)}")
    print(f"trap_exit_elevation_3sig = {sig3(q_trap_exit)}")
    print(f"trap_zero_vapor_3sig = {sig3(q_trap_vap0)}")

    assert abs(v_crest - v_check) < 1e-12
    assert p_crest_at_v_free < p_vap
    assert v_crest < v_free
    assert sig3(q_lps) == "7.32"
    assert sig3(q_trap_free) == "10.7"
    assert sig3(q_trap_exit) == "13.3"
    assert sig3(q_trap_vap0) == "8.46"
    print("verification_ok")


if __name__ == "__main__":
    main()
