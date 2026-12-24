#!/usr/bin/env python3
"""Reproduce the Task 57 v2 numbers.

Run:
    python3 verify_task57v2.py
"""

import math


def carbonate_check():
    """Schröder-van Laar drop for the 75/25 carbonate melt."""
    r_gas = 8.314  # J/mol/K, 4 significant figures
    t_melt = 996.0  # K
    dh_fus = 44800.0  # J/mol
    x_li = 0.750

    def liquidus_drop(activity):
        inv_t = 1.0 / t_melt - (r_gas / dh_fus) * math.log(activity)
        t_liq = 1.0 / inv_t
        return t_liq, t_melt - t_liq

    t_raoult, drop_raoult = liquidus_drop(x_li)
    t_temkin, drop_temkin = liquidus_drop(x_li * x_li)
    dilute_raoult = r_gas * t_melt * t_melt * (1.0 - x_li) / dh_fus
    dilute_temkin = 2.0 * dilute_raoult

    print("Molten carbonate check")
    print(f"  Raoult, a = x = {x_li:.6f}")
    print(f"    liquidus T = {t_raoult:.6f} K")
    print(f"    drop       = {drop_raoult:.6f} K  ->  {drop_raoult:.3g} K")
    print(f"  dilute Raoult drop = {dilute_raoult:.6f} K  ->  {dilute_raoult:.3f} K")
    print(f"  Temkin, a = x^2 = {x_li * x_li:.6f}")
    print(f"    liquidus T = {t_temkin:.6f} K")
    print(f"    drop       = {drop_temkin:.6f} K  ->  {drop_temkin:.3g} K")
    print(f"  dilute Temkin drop = {dilute_temkin:.6f} K  ->  {dilute_temkin:.3g} K")
    return drop_raoult, drop_temkin


def catalyst_check():
    """Zero-order effectiveness of the flat catalyst plate."""
    thickness = 4.00e-3  # m
    half = thickness / 2.0
    diffusivity = 1.00e-6  # m^2/s
    c_surf = 10.0  # mol/m^3
    k0 = 8.00  # mol/m^3/s

    # Active depth from D C'' = k0, with C = 0 and C' = 0 at the front.
    delta = math.sqrt(2.0 * diffusivity * c_surf / k0)
    eta = delta / half
    c_face = (k0 / (2.0 * diffusivity)) * delta * delta

    # Rate check: flux into one face equals k0 * delta.
    flux = diffusivity * (k0 / diffusivity) * delta
    eta_rate = flux / (k0 * half)

    # Finite difference march from the front to the face.
    n = 200000
    ds = delta / n
    c_prev = 0.0
    conc = 0.5 * (k0 / diffusivity) * ds * ds
    for _ in range(1, n):
        c_next = 2.0 * conc - c_prev + (k0 / diffusivity) * ds * ds
        c_prev, conc = conc, c_next

    # Trap: first-order slab with k1 = k0 / Cs.
    k1 = k0 / c_surf
    phi = half * math.sqrt(k1 / diffusivity)
    eta_first = math.tanh(phi) / phi

    # Other near misses.
    eta_full = delta / thickness
    phi_sphere = half * math.sqrt(k1 / diffusivity)
    eta_sphere = (3.0 / phi_sphere) * (1.0 / math.tanh(phi_sphere) - 1.0 / phi_sphere)
    eta_asym = 1.0 / phi

    print("Catalyst plate")
    print(f"  half thickness L = {half:.6e} m")
    print(f"  active depth     = {delta:.6e} m")
    print(f"  face concentration from the parabola = {c_face:.6f} mol/m^3")
    print(f"  finite-difference face concentration = {conc:.6f} mol/m^3")
    print(f"  effectiveness from depth = {eta:.6f}  ->  {eta:.3g}")
    print(f"  effectiveness from rates = {eta_rate:.6f}")
    print(f"  first-order trap phi = {phi:.6f}, eta = {eta_first:.6f}  ->  {eta_first:.3g}")
    print(f"  full thickness used as L: eta = {eta_full:.6f}  ->  {eta_full:.3g}")
    print(f"  sphere first-order, R = 2.00 mm: eta = {eta_sphere:.6f}  ->  {eta_sphere:.3g}")
    print(f"  first-order 1/phi: {eta_asym:.6f}  ->  {eta_asym:.3g}")

    assert abs(c_face - c_surf) < 1e-9
    assert abs(conc - c_surf) < 1e-4
    assert abs(eta - eta_rate) < 1e-12
    assert delta < half
    return eta, eta_first


def main():
    drop_raoult, drop_temkin = carbonate_check()
    eta, eta_first = catalyst_check()
    assert abs(drop_raoult - 50.287855) < 5e-4
    assert abs(drop_temkin - 95.741728) < 5e-4
    assert abs(eta - 0.790569) < 5e-6
    assert abs(eta_first - 0.528629) < 5e-6
    print("All checks passed.")


if __name__ == "__main__":
    main()
