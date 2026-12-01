#!/usr/bin/env python3
"""
VMAD Extreme Planetary Environment & Metrology Consistency Suite (Audited v2026.12.01)
======================================================================================
Executable numerical consistency checks for the 7 Solar-System physical environments
audited in the VMAD v2026.12.01 dossier, generating the ZERO-NEW-PHYSICS-DEPENDENCE
3D Solar-System Thermodynamic, Deep-Time Retention & Observability Frontier figure
(assets/solar_system_node_pareto.png) — explicitly decoupled from Branch B' gravitational AD.

Key v2026.12.01 upgrades:
  1. Exact complex-permittivity 3.3 GHz seawater skin depth (static eps_r=80 -> 11.98 mm;
     15 C Debye relaxation -> 7.30 mm; replacing the invalid good-conductor approx 4.38 mm
     since loss tangent sigma/(omega*eps0*eps') = 0.27 < 1).
  2. Pure 3D zero-conflict Solar-System Pareto figure plotting Steady-State Thermal Ceiling
     P_max [W] vs Arrhenius Deep-Time Diffusion Suppression (18 K - 275 K), annotated with
     relativistic light-time, radiation dose floors, and satellite radiometric vetoes.
  3. Retains exact per-body tidal crossovers and Jacobs-Starkman-Lynn compact macro window checks.
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Fundamental constants (SI)
c = 2.99792458e8
G = 6.67430e-11
k_B = 1.380649e-23
eV = 1.602176634e-19
sigma_SB = 5.670374419e-8
eps0 = 8.8541878128e-12
mu0 = 4.0 * np.pi * 1e-7
AU = 1.495978707e11
yr = 3.15576e7

print("=== [1] Thermodynamic, Conduction & Radiometric Observability Ceilings ===")
j_30K = sigma_SB * 30.0**4
A_100MW_30K_km2 = (1e8 / j_30K) / 1e6
A_100MW_300K_km2 = (1e8 / (sigma_SB * 300.0**4)) / 1e6
j_18K = 0.9 * sigma_SB * (18.10**4 - 3.0**4)
A_10mW_18K = 0.01 / j_18K
print(f"30 K blackbody flux = {j_30K:.5f} W/m^2 -> 100 MW requires {A_100MW_30K_km2:.1f} km^2 (vs {A_100MW_300K_km2:.4f} km^2 at 300 K)")
print(f"18.1 K passive plate (eps=0.9) flux = {j_18K*1e3:.2f} mW/m^2 -> 10 mW requires {A_10mW_18K:.2f} m^2")
assert abs(j_30K - 0.04593) < 1e-4
assert abs(A_100MW_30K_km2 - 2177.2) < 2.0

# Lunar PSR active heat-pump veto (100 MW, 30 K -> 300 K, 20% Carnot)
COP_real = 0.20 * (30.0 / (300.0 - 30.0))
P_elec_GW = (100e6 / COP_real) / 1e9
A_rim_km2 = ((100e6 + P_elec_GW * 1e9) / (0.9 * sigma_SB * 300.0**4)) / 1e6
print(f"Lunar PSR 100 MW heat pump (30->300 K, 20% Carnot): P_elec = {P_elec_GW:.2f} GW, 300 K rim radiator = {A_rim_km2:.2f} km^2")
assert abs(P_elec_GW - 4.50) < 0.01
assert abs(A_rim_km2 - 11.13) < 0.1

# LRO Diviner 240 m pixel observability ceilings
A_div = 240.0 * 240.0
P_1K_20K = A_div * sigma_SB * (21.0**4 - 20.0**4)
P_1K_40K = A_div * sigma_SB * (41.0**4 - 40.0**4)
T_div_10kW_40K = (40.0**4 + 1e4 / (A_div * sigma_SB))**0.25
print(f"LRO Diviner 240 m pixel dT=+1 K ceiling: {P_1K_20K:.1f} W (20 K), {P_1K_40K:.1f} W (40 K) | +10 kW @ 40 K -> {T_div_10kW_40K:.2f} K")
assert abs(P_1K_20K - 112.6) < 1.0
assert abs(P_1K_40K - 868.0) < 2.0
assert abs(T_div_10kW_40K - 48.69) < 0.05

# Seawater convection & Mariana pressure
mdot_1MW = 1e6 / 4200.0
P_mariana_MPa = 1025.0 * 9.80665 * 10900.0 / 1e6
print(f"Seawater convective flow (1 MW, dT=1 K) = {mdot_1MW:.1f} kg/s; 10.9 km pressure = {P_mariana_MPa:.1f} MPa")
assert abs(mdot_1MW - 238.1) < 0.2

# East Antarctic cold-based zero-melt cap & ICESat-2 basal melt veto
kappa_eff = 0.5 * (2.3 + 2.8)
P_nomelt_10m_kW = 4.0 * np.pi * kappa_eff * 10.0 * 10.0 / 1e3
P_nomelt_100m_kW = 4.0 * np.pi * kappa_eff * 100.0 * 10.0 / 1e3
melt_100MW_Mt_yr = (1e8 * yr / 3.34e5) / 1e9
V_100MW_m3_yr = (1e8 * yr / 3.34e5) / 917.0
dh_3km_cm_yr = (V_100MW_m3_yr / (np.pi * 3000.0**2)) * 100.0
dh_12km_cm_yr = (V_100MW_m3_yr / (np.pi * 12000.0**2)) * 100.0
print(f"Antarctic zero-melt cap: {P_nomelt_10m_kW:.2f}-{P_nomelt_100m_kW:.2f} kW | 100 MW melt = {melt_100MW_Mt_yr:.2f} Mt/yr ({dh_12km_cm_yr:.2f}-{dh_3km_cm_yr:.1f} cm/yr)")
assert abs(P_nomelt_100m_kW - 32.04) < 0.1
assert abs(melt_100MW_Mt_yr - 9.45) < 0.05

print("\n=== [2] Shielding (Exact Complex-Permittivity Skin Depth), Arrhenius & PLOB ===")
sigma_sw, eps_r_sw = 4.0, 80.0
tau_e = eps0 * eps_r_sw / sigma_sw
f_33 = 3.3e9
w_33 = 2.0 * np.pi * f_33
loss_tan_33 = sigma_sw / (w_33 * eps0 * eps_r_sw)
# Exact complex permittivity skin depth 1 / Im(k):
k_static = w_33 * np.sqrt(mu0 * eps0 * (eps_r_sw - 1j * sigma_sw / (w_33 * eps0)))
skin_33_static_mm = 1e3 / abs(k_static.imag)
# With 15 C Debye water relaxation (eps_s=81, eps_inf=4.9, tau_D=9.3 ps):
eps_debye = 4.9 + (81.0 - 4.9) / (1.0 + 1j * w_33 * 9.3e-12)
k_debye = w_33 * np.sqrt(mu0 * eps0 * (eps_debye - 1j * sigma_sw / (w_33 * eps0)))
skin_33_debye_mm = 1e3 / abs(k_debye.imag)
delta_76Hz = 1.0 / np.sqrt(np.pi * 76.0 * mu0 * sigma_sw)  # at 76 Hz loss_tan ~ 1.2e7 >> 1 -> good conductor exact!
atten_ELF_4km = np.exp(-2.0 * 4000.0 / delta_76Hz)
plob_ocean_4km = np.exp(-0.04 * 4000.0) / np.log(2.0)
eta_vac_EM = (np.pi * 0.5**2 / (1550e-9 * 3.844e8))**2
plob_vac_EM = -np.log1p(-eta_vac_EM) / np.log(2.0)
print(f"Seawater tau_e = {tau_e:.2e} s | 3.3 GHz loss tangent = {loss_tan_33:.2f} (<1 -> good-conductor 4.38 mm invalid!)")
print(f"  Exact complex-permittivity 3.3 GHz skin depth = {skin_33_debye_mm:.2f} mm (15 C Debye) to {skin_33_static_mm:.2f} mm (static eps=80)")
print(f"  76 Hz ELF 4 km atten = {atten_ELF_4km:.2e} | PLOB 4 km ocean = {plob_ocean_4km:.2e} vs Earth-Moon = {plob_vac_EM:.2e} ebits/mode")
assert 7.0 < skin_33_debye_mm < 7.6
assert 11.8 < skin_33_static_mm < 12.2
assert 1e-122 < atten_ELF_4km < 1e-120

# Basalt thermal skin, hadronic cascade extinction, and Arrhenius retention
X_50m = 50.0 * 3000.0 * 0.1
hadronic_50m = np.exp(-X_50m / 160.0)
l_skin = np.sqrt(7.1e-7 * (29.53 * 86400.0) / np.pi)
thermal_damp_50m = np.exp(-50.0 / l_skin)

def arrhenius_suppression_vs_275K(T_K: float, Ea_eV: float = 0.35) -> float:
    """Factor by which solid-state diffusion (Ea=0.35 eV) is suppressed relative to 275 K deep ocean."""
    return float(np.exp((Ea_eV * eV / k_B) * (1.0 / T_K - 1.0 / 275.0)))

arrh_18_vs_250 = np.exp(-(0.35 * eV / k_B) * (1.0 / 18.0 - 1.0 / 250.0))
print(f"50 m basalt: hadronic exp(-X/160) = {hadronic_50m:.2e} [total floor: muons + KREEP] | thermal skin = {l_skin:.3f} m")
print(f"Arrhenius diffusion ratio (18 K vs 250 K, Ea=0.35 eV) = {arrh_18_vs_250:.2e}")
assert 1e-91 < arrh_18_vs_250 < 2e-91

print("\n=== [3] Relativistic Light-Time Stratification & Compact Macro Window ===")
D_EM = 3.844e8
R_moon = 1.7374e6
t_EM_oneway = D_EM / c
arc_ar_sp = R_moon * np.deg2rad(113.7)
theta_earth_deg = np.rad2deg(2.0 * np.arcsin(6.371e6 / D_EM))
M_macro, rho_nuc = 1e14, 1e17
R_macro = (3.0 * M_macro / (4.0 * np.pi * rho_nuc))**(1.0 / 3.0)
a_rad_1AU = (1361.0 * np.pi * R_macro**2 / c) / M_macro
print(f"Earth-Moon one-way = {t_EM_oneway:.3f} s (RTT = {2*t_EM_oneway:.3f} s) | Earth dia = {theta_earth_deg:.4f} deg | Ar-SP = {arc_ar_sp/1e3:.1f} km")
print(f"10^17 g macro DM (Jacobs-Starkman-Lynn 2015): R = {R_macro*100:.2f} cm, a_rad(1 AU) = {a_rad_1AU:.3e} m/s^2")
assert abs(t_EM_oneway - 1.282) < 0.002
assert a_rad_1AU < 1e-21

print("\n=== [4] Generating Pure 3D Zero-Conflict Solar-System Frontier Figure (Decoupled from Branch B') ===")
out_dir = Path(__file__).parent.parent / "assets"
out_dir.mkdir(parents=True, exist_ok=True)

fig, ax = plt.subplots(figsize=(11.2, 6.4), dpi=200)

# Pure classical/quantum-info axes (ZERO dependence on Branch B' or A1-A5):
#   X-axis: Background-consistent steady-state thermal rejection ceiling P_max [W]
#   Y-axis: Cryogenic Arrhenius solid-state diffusion suppression relative to 275 K (Ea = 0.35 eV) — log10 scale!
#   Annotations encode 3rd axis: Relativistic light-time latency & radiation/observability floors.
sites = [
    # (label, P_ref, P_lo, P_hi, T_K, color, marker, tx, ty)
    ("1. Lunar South Pole PSR (18.1 K)\nDeep-Time Cryo Seed & Zero-CTE Si Metrology\n[10 mW plate ↔ 113–868 W Diviner; 1.28 s lag]",
     112.6, 1e-2, 868.0, 18.1, "#1d4ed8", "D", 4e-3, 73.0),
    ("7. Sun–Earth L4/L5 & Lunar DRO (30 K Wing)\nFree-Fall Metrology & Macro-DM Orbit (55 g–10¹⁷ g)\n[100 W / 2,178 m² wing; zero crustal weight wall]",
     100.0, 10.0, 1e3, 30.0, "#d97706", "*", 2.5e4, 58.0),
    ("2. East Antarctic Gamburtsev Craton (263 K)\nLow-Seismic Passive Cold Archive\n[3.2–32 kW zero-melt ↔ 1–10 MW ICESat-2 veto]",
     3.2e4, 3.2e3, 3.0e6, 263.0, "#0284c7", "s", 1.5e0, 36.0),
    ("3. Aristarchus Lava Tube (250 K, 50 m Roof)\nEarth-Facing Optical Baseline & Periodic Forge\n[360 W @ 1,000 m²; 2.56 s RTT; PLOB 2.5×10⁻⁶]",
     360.0, 100.0, 1e3, 250.0, "#7c3aed", "^", 2.5e-3, 17.0),
    ("6. Enceladus Subsurface Ocean (273 K)\nOuter-System Mid-Power Cryo-Ocean Bridge\n[~100 kW convective; 68–89 min light-time]",
     1e5, 1e4, 1e6, 273.0, "#059669", "v", 1.2e3, 22.0),
    ("4. Earth Abyssal Basalt / Hydrothermal (275 K)\n<1 ms High-Power Convective FTQC Corner\n[238 kg/s/MW; 100–1,000 MW vents; ELF 10⁻¹²¹]",
     1e8, 1e8, 1e9, 275.0, "#b91c1c", "o", 4e5, 38.0),
    ("5. Europa Subsurface Ocean* (273 K)\nAutonomous High-Power Corner (*Unfalsifiable)\n[10¹¹–10¹² W tidal; 35–52 min lag; ~10⁷ yr ice lag]",
     1e10, 1e9, 1e11, 273.0, "#0f766e", "P", 7e6, 16.0),
]

for label, p_w, p_lo, p_hi, T_K, col, mk, tx, ty in sites:
    y_log = np.log10(arrhenius_suppression_vs_275K(T_K))
    ms = 14 if mk == "*" else 9
    ax.semilogx(p_w, y_log, marker=mk, markersize=ms, color=col, markeredgecolor="#0f172a", markeredgewidth=0.85, zorder=6)
    ax.plot([p_lo, p_hi], [y_log, y_log], color=col, lw=2.3, alpha=0.55, zorder=4)
    ax.plot([p_lo, p_hi], [y_log, y_log], marker="|", markersize=7, color=col, ls="none", alpha=0.85, zorder=5)
    rad = 0.08 if ty > y_log else -0.08
    ax.annotate(
        label, xy=(p_w, y_log), xytext=(tx, ty), fontsize=8.0, color="#0f172a",
        arrowprops=dict(arrowstyle="->", color=col, lw=1.0, alpha=0.85, connectionstyle=f"arc3,rad={rad}"),
        bbox=dict(boxstyle="round,pad=0.32", fc="#ffffff", ec=col, lw=0.85, alpha=0.96),
        zorder=7,
    )

# Shade cryogenic radiative forbidden corner (high power + ultra-cold vacuum <=30 K)
ax.axvspan(1e6, 1e12, ymin=0.48, ymax=1.0, color="#fee2e2", alpha=0.38, zorder=1)
ax.text(
    3.5e8, 76.0,
    "Cryogenic Radiative Wall (≤30 K Vacuum)\nStefan–Boltzmann 30 K = 0.046 W/m² → 100 MW\nneeds 2,177 km² (300 K still needs 0.22 km² exposed)",
    fontsize=8.3, color="#991b1b", ha="center", va="center",
    bbox=dict(boxstyle="round,pad=0.36", fc="#fff1f2", ec="#fca5a5", lw=0.9),
)

# Pure classical Pareto frontier (Power vs Cryogenic Arrhenius Retention)
pf_x = [112.6, 100.0, 1e8, 1e10]
pf_y = [np.log10(arrhenius_suppression_vs_275K(t)) for t in (18.1, 30.0, 275.0, 273.0)]
ax.semilogx([112.6, 1e8, 1e10], [pf_y[0], pf_y[2], pf_y[3]], color="#334155", ls="--", lw=1.4, alpha=0.75,
            label="Pure-Physics Pareto Frontier (Decoupled from Branch B′ · Bars: design ↔ satellite veto)")

ax.set_xlim(1e-3, 1e12)
ax.set_ylim(-6, 105)
ax.set_xlabel("Background-Consistent Steady-State Thermal Rejection Ceiling  $P_{\\max}$  [W]", fontsize=10.3)
ax.set_ylabel(r"Arrhenius Solid-State Retention Gain  $\log_{10}(D_{275\,\mathrm{K}} / D_{T})$  ($E_a=0.35\,\mathrm{eV}$)", fontsize=10.3)
ax.set_title("Pure-Physics Solar-System Extreme Information & Metrology Frontier (v2026.12.01)\n(Zero New-Physics Dependence · 3rd Axis Annotated: Light-Time Causality & Radiation Floors)", fontsize=10.7, fontweight="bold", pad=10)
ax.grid(True, which="both", ls="--", lw=0.5, alpha=0.38)
ax.legend(loc="upper center", bbox_to_anchor=(0.45, 0.99), frameon=True, facecolor="white", framealpha=0.95, fontsize=8.2)

fig.tight_layout()
out_path = out_dir / "solar_system_node_pareto.png"
fig.savefig(out_path, dpi=200)
print(f"VERIFIED: Generated assets/{out_path.name} ({out_path.stat().st_size} bytes)")
print("\nALL v2026.12.01 PLANETARY & METROLOGY CONSISTENCY ASSERTIONS PASSED.")
