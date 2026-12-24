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

    print("Molten carbonate check")
    print(f"  Raoult, a = x = {x_li:.6f}")
    print(f"    liquidus T = {t_raoult:.6f} K")
    print(f"    drop       = {drop_raoult:.6f} K  ->  {drop_raoult:.3f} K")
    print(f"  dilute Raoult drop = {dilute_raoult:.6f} K  ->  {dilute_raoult:.3f} K")
    print(f"  Temkin, a = x^2 = {x_li * x_li:.6f}")
    print(f"    liquidus T = {t_temkin:.6f} K")
    print(f"    drop       = {drop_temkin:.6f} K  ->  {drop_temkin:.3f} K")
    return drop_raoult, drop_temkin


def catalyst_check():
    """Zero-order plate with a gas film and a dead core."""
    thickness = 4.00e-3  # m
    half = thickness / 2.0
    diffusivity = 1.00e-6  # m^2/s
    k0 = 8.00  # mol/m^3/s
    c_bulk = 20.0  # mol/m^3
    kg = 2.00e-3  # m/s

    internal_drop = k0 * half * half / (2.0 * diffusivity)
    c_mid_no_film = c_bulk - internal_drop
    c_face_full = c_bulk - (k0 * half) / kg
    c_mid_full = c_face_full - internal_drop

    # kg (Cb - Cs) = sqrt(2 D k0 Cs), with u = sqrt(Cs)
    root_term = math.sqrt(2.0 * diffusivity * k0)
    b = root_term / kg
    u = (-b + math.sqrt(b * b + 4.0 * c_bulk)) / 2.0
    c_face = u * u
    delta = math.sqrt(2.0 * diffusivity * c_face / k0)
    eta = delta / half
    flux_film = kg * (c_bulk - c_face)
    flux_pore = k0 * delta

    # Bisection on the same flux balance, as a second route to Cs.
    lo, hi = 0.0, c_bulk
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        residual = kg * (c_bulk - mid) - math.sqrt(2.0 * diffusivity * k0 * mid)
        if residual > 0.0:
            lo = mid
        else:
            hi = mid
    c_face_bisect = 0.5 * (lo + hi)

    # Traps.
    k1 = k0 / c_bulk
    phi = half * math.sqrt(k1 / diffusivity)
    biot = kg * half / diffusivity
    eta_first = math.tanh(phi) / phi
    eta_first_film = math.tanh(phi) / (phi * (1.0 + phi * math.tanh(phi) / biot))
    eta_wrong_cs = math.sqrt(2.0 * diffusivity * c_face_full / k0) / half

    print("Catalyst plate with film")
    print(f"  half thickness L = {half:.6e} m")
    print(f"  no-film midplane concentration = {c_mid_no_film:.6f} mol/m^3")
    print(f"  full-penetration face concentration = {c_face_full:.6f} mol/m^3")
    print(f"  full-penetration midplane concentration = {c_mid_full:.6f} mol/m^3")
    print(f"  face concentration = {c_face:.6f} mol/m^3")
    print(f"  bisection face concentration = {c_face_bisect:.6f} mol/m^3")
    print(f"  active depth = {delta:.6e} m")
    print(f"  film flux = {flux_film:.6e} mol/m^2/s")
    print(f"  pore flux = {flux_pore:.6e} mol/m^2/s")
    print(f"  effectiveness = {eta:.6f}  ->  {eta:.3f}")
    print(f"  ignore film, fully penetrated: 1.00")
    print(f"  first-order, no film: {eta_first:.6f}  ->  {eta_first:.3f}")
    print(f"  first-order, with film: {eta_first_film:.6f}  ->  {eta_first_film:.3f}")
    print(f"  dead core with the full-penetration Cs: {eta_wrong_cs:.6f}  ->  {eta_wrong_cs:.3f}")

    assert c_mid_no_film > 0.0
    assert c_mid_full < 0.0
    assert delta < half
    assert abs(c_face - c_face_bisect) < 1e-9
    assert abs(flux_film - flux_pore) < 1e-12
    assert abs(eta - 0.895644) < 5e-6
    return eta


def main():
    drop_raoult, drop_temkin = carbonate_check()
    eta = catalyst_check()
    assert abs(drop_raoult - 50.287855) < 5e-4
    assert abs(drop_temkin - 95.741728) < 5e-4
    assert abs(eta - 0.895644) < 5e-6
    print("All checks passed.")


if __name__ == "__main__":
    main()
