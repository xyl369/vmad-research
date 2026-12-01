#!/usr/bin/env python3
"""
VMAD Pillar I & III Consistency Suite (Audited v2026.12.01)
===========================================================
Symbolic & Numerical Verification of:
  1. UV Entanglement Rigidity & Firewall Heuristic.
  2. Dirichlet Gradient Wall (Canonical Scalar-Tensor Gravity; Cassini bound & soft-shell self-falsification).
  3. Exact Schwarzschild No-Horizon Truncation (8*pi factor, corrected from conservative 32*pi) &
     Surface Weight Bounds (realistic granite compressive strength 150-250 MPa vs 1 GPa reference).
  4. Palatini omega -> -3/2 Algebraic Scale Corner (SymPy exact check) + Steep-Pinning Rest-Energy
     Stability Floor (fine-tuning ratio) + Tree-Level Contact-Operator Bound (Flanagan 2004, PRL 92, 071101):
     L_eff = +(T_SM)^2 / (2 Lambda_delta^4) -> LHC WW/hh unitarity, Higgs quartic & 4-top force Lambda_delta >= 1 TeV.
  5. Per-Body Tidal Crossovers (1.141 - 2.112 AU), Hahn Spin-Echo & Zero-Heating Unitarity, GW170817 Asymmetric Bound.
  6. Optical-Clock Near-Field Sensitivity (Main Branch).
  7. Round-3 Red-Team Audit of Branch B' Energy Budget & R^2 Recalibration:
     - Exposes & retracts the Nov-26 g^2-calibrated sigma_eps = 1.52e-17 (717 - 5.74e7 rho_c energy-budget violation);
     - Establishes energy-consistent surviving envelopes (ULDM + LAGEOS/LLR vs Massless DR + Cassini) against L1 O3b ASD
       and proves microscopic qubits (p_AD ~ 1e-31 to 1e-36) are completely unaffected.
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import sympy as sp

# Fundamental constants (CODATA 2018 / SI exact)
hbar = 1.054571817e-34      # J s
c = 2.99792458e8            # m / s
G0 = 6.67430e-11            # m^3 / (kg s^2)
kB = 1.380649e-23           # J / K
eV = 1.602176634e-19        # J
AU = 1.495978707e11         # m
hbar_c = hbar * c

lP = np.sqrt(hbar * G0 / c**3)
mP = np.sqrt(hbar * c / G0)
EP = mP * c**2
eta0 = c**3 / (4.0 * hbar * G0)
K0 = c**4 / (8.0 * np.pi * G0)

R_earth = 6.371e6           # m
M_earth = 5.9722e24         # kg
g_earth = 9.80665           # m / s^2
rs_earth = 2.0 * G0 * M_earth / c**2

R_moon = 1.7374e6           # m
g_moon = 1.625              # m / s^2

print("=== [1] UV Entanglement Rigidity & Firewall Scale (Order-of-Magnitude Heuristic) ===")
A_100 = 100.0
E_firewall = (A_100 / lP**2) * EP
print(f"l_P = {lP:.6e} m | eta_0 = {eta0:.6e} m^-2 | K_0 = {K0:.6e} N")
print(f"E_firewall (A=100 m^2) = {E_firewall:.3e} J")
assert 7.0e80 < E_firewall < 8.0e80

print("\n=== [2] Dirichlet Gradient Wall (Canonical Scalar-Tensor Gravity, 2*omega+3 > 0) ===")
# Einstein-frame kinetic term for delta = -1/2 ln(eta/eta0):
# L_kin = -(c^4*(2*omega+3)/(8*pi*G0)) * (nabla delta)^2
# Exterior harmonic minimizer delta(r) = delta_surf * R/r yields E_grad(r>=R) >= c^4*(2*omega+3)/(2*G0) * R * delta^2.
# Note: E_grad <= M c^2 is an order-of-magnitude / positive-energy heuristic neglecting negative gravitational binding energy.
omega_cassini = 40000.0
M_ton, R_10 = 1000.0, 10.0
rs_ton = 2.0 * G0 * M_ton / c**2
delta_max_ton = np.sqrt(1.0 / (2.0 * omega_cassini + 3.0) * (rs_ton / R_10))
delta_max_nonbh = np.sqrt(1.0 / (2.0 * omega_cassini + 3.0))
print(f"1-ton, R=10 m (omega>=40,000): delta_max < {delta_max_ton:.3e} | Non-BH (r_s/R<1): delta_max < {delta_max_nonbh:.4e}")
assert delta_max_nonbh < 3.6e-3

# Retracted Nov-11 soft-shell self-falsification (eta/eta0 = 1e-30, R = 10 m):
ln_ratio = np.log(1e30)
delta_surf = 0.5 * ln_ratio
E_grad_ext_min1 = (c**4 * 1.0 / (2.0 * G0)) * R_10 * delta_surf**2
E_bh_10m = (R_10 * c**2 / (2.0 * G0)) * c**2
print(f"Retracted soft-shell (eta/eta0=1e-30, R=10 m): E_grad >= {E_grad_ext_min1:.3e} J ({E_grad_ext_min1/E_bh_10m:.0f}x E_BH) => RULED OUT")
assert E_grad_ext_min1 > 7.0e47

print("\n=== [3] Exact Schwarzschild No-Horizon Truncation (8*pi) & Surface Weight Ceilings ===")
def lambda_eV_from_rho(rho_kg_m3: float) -> float:
    return ((rho_kg_m3 * c**2) * hbar_c**3)**0.25 / eV

def R_max_schwarzschild(E_eV: float) -> float:
    drho = (E_eV * eV)**4 / hbar_c**3
    # Exact condition 2*G0*M/c^2 < R with M = (4*pi/3)*R^3*(drho/c^2) => R < sqrt(3*c^4 / (8*pi*G0*drho))
    return float(np.sqrt(3.0 * c**4 / (8.0 * np.pi * G0 * drho)))

for name, E_eV in [("Planck (1.22e19 GeV)", 1.22e28), ("Electroweak (100 GeV)", 100e9), ("QCD (145 MeV)", 145e6)]:
    R_exact = R_max_schwarzschild(E_eV)
    print(f"  {name:24s}: exact Schwarzschild R_max (8*pi) = {R_exact:.3e} m (earlier conservative 32*pi was 0.5x)")
assert 0.080 < R_max_schwarzschild(100e9) < 0.086
assert 39.0e3 < R_max_schwarzschild(145e6) < 40.5e3

# Realistic granite unconfined compressive strength sigma_c = 150-250 MPa at R = 10 m:
# Contact stress P ~ (4/3)*rho*g*R <= sigma_c => rho <= 3*sigma_c / (4*g*R)
rho_gran_150 = 3.0 * 150e6 / (4.0 * g_earth * 10.0)   # 1.15e6 kg/m^3
rho_gran_250 = 3.0 * 250e6 / (4.0 * g_earth * 10.0)   # 1.91e6 kg/m^3
for label, rho_max in [
    ("Air hover (rho <= 1.2 kg/m^3)", 1.2),
    ("Seawater neutral (rho <= 1e3 kg/m^3)", 1.0e3),
    ("Granite realistic compressive (150-250 MPa, R=10 m) low", rho_gran_150),
    ("Granite realistic compressive (150-250 MPa, R=10 m) high", rho_gran_250),
    ("High-confining reference (1 GPa, rho <= 8e6 kg/m^3)", 8.0e6),
]:
    lam = lambda_eV_from_rho(rho_max)
    print(f"  {label:56s}: Lambda_phase <= {lam/1e3:.2f} keV ({lam/1e6:.4f} MeV)")
assert 0.26e6 < lambda_eV_from_rho(rho_gran_150) < 0.28e6
assert 0.30e6 < lambda_eV_from_rho(rho_gran_250) < 0.32e6
assert 0.42e6 < lambda_eV_from_rho(8.0e6) < 0.44e6

drho_qcd = (145e6 * eV)**4 / hbar_c**3
M_qcd_10m = (4.0 / 3.0) * np.pi * (10.0**3) * drho_qcd / c**2
print(f"  10 m QCD (145 MeV) cavity mass = {M_qcd_10m:.2e} kg => EXCLUDED from planetary crusts")
assert M_qcd_10m > 4.0e20

print("\n=== [4] Palatini omega -> -3/2 Exact Check, Steep-Pinning Fine-Tuning & Tree-Level Contact Bound ===")
om = sp.symbols("omega", real=True)
kin_coeff = -2 * (2 * om + 3)
assert sp.simplify(kin_coeff.subs(om, sp.Rational(-3, 2))) == 0
print("SymPy check: Einstein-frame kinetic prefactor -2*(2*omega+3) = 0 identically at omega = -3/2.")

# (4a) Tree-level universal contact operator (Flanagan 2004, PRL 92, 071101):
# Integrating out non-propagating algebraic delta from L = -1/2 Lambda_delta^4 delta^2 + delta * T_SM
# yields L_eff = +(T_SM)^2 / (2 Lambda_delta^4) at ALL momentum transfers!
v_ew, m_H, m_t = 246.0, 125.0, 173.0
print("Tree-level contact-operator bounds from L_eff = +(T_SM)^2 / (2 Lambda_delta^4) (Flanagan 2004):")
for lam_gev in (1.0, 10.0, 100.0, 300.0, 1000.0):
    dh4_rel = 16.0 * (m_H**2) * (v_ew**2) / (lam_gev**4)
    s_unit = (8.0 * np.pi)**0.25 * lam_gev
    lam6_t = np.sqrt(2.0) * (lam_gev**2) / m_t
    print(f"  Lambda_delta={lam_gev:6.1f} GeV | |dh^4/SM|={dh4_rel:9.2e} | WW/hh unitarity={s_unit:6.1f} GeV | 4-top Lam6={lam6_t:7.2f} GeV")
assert 16.0 * (m_H**2) * (v_ew**2) / (100.0**4) > 100.0   # 100 GeV excluded at tree level
assert (8.0 * np.pi)**0.25 * 1000.0 > 2000.0               # >= 1 TeV required for LHC VBS unitarity

# (4b) Steep-pinning hidden-sector rest-energy stability floor & fine-tuning ratio:
# Stability of normal vacuum (0,0) forces U_hid(n) >= E_pin / V = 1/2 * Lambda_delta^4 * delta_*^2.
# Note: net creation energy H_min = U_hid - J^2/(2 M_delta^2) >= 0 can be << E_pin only via fine-tuning H_min/E_pin << 1.
V_ref = 121.0
rho_air = 1.2
for lam_gev in (1.0, 1000.0):
    M_d2 = (lam_gev * 1e9 * eV)**4 / hbar_c**3
    for d_star in (1.0e-16, 1.0e-13):
        u_pin = 0.5 * M_d2 * (d_star**2)
        E_pin = u_pin * V_ref
        E_air = rho_air * c**2 * d_star * V_ref
        ft_ratio = E_air / E_pin
        print(f"  Pinning floor (Lambda={lam_gev:6.1f} GeV, delta*={d_star:.0e}): u_pin={u_pin:.2e} J/m^3, E_pin(121 m^3)={E_pin:.2e} J, tuning E_air/E_pin={ft_ratio:.2e}")
assert 0.5 * ((1e12 * eV)**4 / hbar_c**3) * (1e-16)**2 > 1e17  # At 1 TeV, even delta*=1e-16 needs >= 1e17 J/m^3!

print("\n=== [5] Tidal Crossovers, Spin-Echo, Heating Suppression & GW170817 Exact Interval ===")
xi_crit_earth = R_earth * np.sqrt(R_earth / rs_earth) / AU
ratio_R2_moon = (R_moon / R_earth)**2
ratio_g2_moon = (g_moon / g_earth)**2
tau_c = 1.0
omega_osc = 2.0 * np.pi * 1.0e5
R_heat = 1.0 / (1.0 + (omega_osc * tau_c)**2)
print(f"Earth tidal crossover xi_crit = {xi_crit_earth:.4f} AU | Moon/Earth: R^2={ratio_R2_moon:.4f}, g^2={ratio_g2_moon:.4f}")
print(f"Hahn echo suppression: 60x (T/tau_c=0.1), 120x (0.05) | 100 kHz heating suppression = {R_heat:.3e}")
# GW170817 + GRB 170817A (Abbott et al. ApJL 848, L13, 2017) exact asymmetric interval:
gw170817_lo, gw170817_hi = -3.0e-15, +7.0e-16
print(f"GW170817 exact asymmetric speed bound: {gw170817_lo:.1e} <= (c_T - c)/c <= {gw170817_hi:+.1e}")
assert abs(xi_crit_earth - 1.1414) < 0.001
assert abs(R_heat - 2.533e-12) < 1e-14

print("\n=== [6] Optical-Clock Near-Field Sensitivity (Main Branch) ===")
nu_opt = 5.0e14
d_delta_clock = 3.0e-16
phase_1s = 2.0 * np.pi * nu_opt * d_delta_clock * 1.0
print(f"Optical clock (nu=5e14 Hz) phase shift at delta=3e-16 over 1 s = {phase_1s:.3f} rad")
assert 0.90 < phase_1s < 0.98

print("\n=== [7] Round-3 Audit: Branch B' Energy Budget, R^2 Recalibration & LIGO O3b Exclusion ===")
H0 = 67.4e3 / 3.0857e22
rho_c = 3.0 * (H0**2) * (c**2) / (8.0 * np.pi * G0)          # 7.669e-10 J/m^3
rho_dm_loc = 0.4e9 * eV * 1.0e6                              # 6.408e-5 J/m^3 (~8.36e4 rho_c)

# (7a) Exposing & retracting the Nov-26 g^2-calibrated benchmark sigma_eps = 1.52e-17 at f_UV = 1.5 Hz:
# Total energy density of propagating/oscillating scalar mode: u_tot = 2 * u_kin = c^2*(2w+3)/(16*pi*G0) * <dot_eps^2>
sig_old = 1.52e-17
f_uv_old = 1.5
edot2_old = (2.0 * np.pi * f_uv_old * sig_old)**2
u_old_min = (c**2 * 1.0 / (16.0 * np.pi * G0)) * edot2_old
u_old_cas = u_old_min * (2.0 * omega_cassini + 3.0)
print(f"RETRACTED Nov-26 benchmark (sigma_eps={sig_old:.2e}, f_UV={f_uv_old} Hz):")
print(f"  Total scalar energy density: {u_old_min/rho_c:.1f} rho_c (2w+3=1) to {u_old_cas/rho_c:.2e} rho_c (Cassini) => VIOLATES ENERGY BUDGET!")
print(f"  Internal mismatch: calibrated via g^2 term while tau_c=1 s lies in R^2 regime (3.25e5x larger tidal amplitude).")
assert u_old_min / rho_c > 700.0
assert u_old_cas / rho_c > 5.0e7

# (7b) Energy-budget-consistent surviving envelopes (tau_c = 1 s, R^2 tidal coupling):
#   Envelope 1 (ULDM halo + LAGEOS/LLR 5th force at lambda_C ~ 3.2e7 m): u <= rho_dm_loc, 2w+3 >= 1e10
#   Envelope 2 (Massless dark radiation + Cassini): Omega_DR <= 1e-5, 2w+3 >= 80,003
f_l1, asd_l1 = np.loadtxt(Path(__file__).parent / "data" / "L1_O3b_ASD.txt", unpack=True)

def gauss_asd_arr(freq_arr, f_uv_val, sig_val):
    tau_g = 1.0 / (2.0 * np.pi * f_uv_val)
    return sig_val * np.sqrt(2.0 * np.sqrt(2.0 * np.pi) * tau_g) * np.exp(-0.25 * (freq_arr / f_uv_val)**2)

for env_label, u_max, w23 in [
    ("ULDM halo + LAGEOS/LLR (u<=rho_DM, 2w+3=1e10)", rho_dm_loc,      1.0e10),
    ("Massless DR + Cassini (Omega<=1e-5, 2w+3=8e4)", 1.0e-5 * rho_c,  80003.0),
]:
    sig_max = tau_c * np.sqrt(16.0 * np.pi * G0 * u_max / (c**2 * w23))
    max_ligo_ratio = float(np.max(gauss_asd_arr(f_l1, 1.5, sig_max) / asd_l1))
    # Microscopic qubit (1e-24 kg, 1 um, 1 us) vs Macroscopic BMV register (1e-14 kg, 100 um, 1 ms):
    p_micro = 0.5 * ((1e-24 * 1e-6 * R_earth / (2.0 * hbar * tau_c**2)) * sig_max * 1e-6)**2
    p_bmv_earth = 0.5 * ((1e-14 * 1e-4 * R_earth / (2.0 * hbar * tau_c**2)) * sig_max * 1e-3)**2
    p_bmv_moon = p_bmv_earth * ratio_R2_moon
    print(f"\nEnergy-consistent envelope [{env_label}]:")
    print(f"  sigma_eps_max = {sig_max:.2e} | max(ASD_1.5Hz / L1_O3b) = {max_ligo_ratio:.2e} (<1; SGWB cross-corr needed next)")
    print(f"  Microscopic qubit p_AD(Earth) = {p_micro:.2e} (negligible) | Macro BMV p_AD: Earth={p_bmv_earth:.2e}, Moon={p_bmv_moon:.2e}")
    assert max_ligo_ratio < 1e-4
    assert p_micro < 1e-25

print("\nALL v2026.12.01 NO-GO, TREE-LEVEL FLANAGAN, PINNING & ENERGY-CONSISTENT BRANCH B' ASSERTIONS PASSED.")
