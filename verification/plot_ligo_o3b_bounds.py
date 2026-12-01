#!/usr/bin/env python3
"""
Joint Multi-Constraint Spectral Exclusion of Scalar Vacuum-Stiffness Noise (v2026.12.01)
========================================================================================
Upgraded from the Nov-26 single-detector LIGO O3b plot to expose and incorporate the Round-3
Red-Team energy-budget & fifth-force audit:
  - Retracts the Nov-26 g^2-calibrated sigma_eps = 1.52e-17 curve (violates cosmological / ULDM
    energy budget at 717 - 5.74e7 rho_c AND miscalibrated vs the R^2 tidal regime at tau_c = 1 s).
  - Plots the energy-consistent surviving envelopes (ULDM halo + LAGEOS/LLR fifth-force bound
    sigma_eps_max = 1.55e-20; Massless dark radiation + Cassini sigma_eps_max = 5.98e-23)
    against LIGO H1/L1 O3b & aLIGO Design ASD, highlighting LVK SGWB scalar-polarization
    cross-correlation as the decisive Months 5-6 upgrade.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

here = Path(__file__).parent
data_dir = here / "data"
out_dir = here.parent / "assets"
out_dir.mkdir(parents=True, exist_ok=True)

f_h1, asd_h1 = np.loadtxt(data_dir / "H1_O3b_ASD.txt", unpack=True)
f_l1, asd_l1 = np.loadtxt(data_dir / "L1_O3b_ASD.txt", unpack=True)
f_des, asd_des = np.loadtxt(data_dir / "LIGO-P1200087-v18-aLIGO_DESIGN.txt", unpack=True)

f = np.logspace(-1, 3.5, 1200)
tau_c = 1.0

def ou_asd(freq, sig):
    return sig * np.sqrt(4.0 * tau_c / (1.0 + (2.0 * np.pi * freq * tau_c)**2))

def gauss_asd(freq, f_uv, sig):
    tau_g = 1.0 / (2.0 * np.pi * f_uv)
    return sig * np.sqrt(2.0 * np.sqrt(2.0 * np.pi) * tau_g) * np.exp(-0.25 * (freq / f_uv)**2)

# Retracted Nov-26 benchmark (sigma_eps = 1.52e-17)
sig_old = 1.52e-17
asd_ou_old = ou_asd(f, sig_old)
asd_g1p5_old = gauss_asd(f, 1.5, sig_old)

# Energy-consistent surviving envelopes (v2026.12.01, verified in verify_nogo_bounds.py §7)
sig_uldm = 1.55e-20    # ULDM halo (u <= rho_DM_loc) + LAGEOS/LLR (2w+3 >= 1e10)
sig_dr   = 5.98e-23    # Massless dark radiation (Omega_DR <= 1e-5) + Cassini (2w+3 >= 80,003)

asd_uldm_ou = ou_asd(f, sig_uldm)
asd_uldm_g  = gauss_asd(f, 1.5, sig_uldm)
asd_dr_ou   = ou_asd(f, sig_dr)

plt.rcParams.update({"font.size": 10.2, "axes.edgecolor": "#334155", "axes.linewidth": 0.9})
fig, ax = plt.subplots(figsize=(9.8, 5.6), dpi=200)

ax.fill_between(f_l1, asd_l1, 1e-16, color="#fee2e2", alpha=0.42, label="Excluded by LIGO O3b Single-Detector ASD")
ax.loglog(f_h1, asd_h1, color="#b91c1c", lw=1.5, alpha=0.82, label="LIGO Hanford (H1) O3b ASD")
ax.loglog(f_l1, asd_l1, color="#1d4ed8", lw=1.6, alpha=0.90, label="LIGO Livingston (L1) O3b ASD")
ax.loglog(f_des, asd_des, color="#111827", lw=1.1, ls="--", alpha=0.75, label="aLIGO Design ASD")

# Retracted curves
ax.loglog(f, asd_ou_old, color="#dc2626", lw=1.9, ls=":", label=r"RETRACTED: Nov-26 OU ($\sigma_\varepsilon=1.52\times 10^{-17}$; LIGO + Energy Excluded)")
ax.loglog(f, asd_g1p5_old, color="#ea580c", lw=1.9, ls="-.", label=r"RETRACTED: Nov-26 $1.5\,\mathrm{Hz}$ Gaussian (Energy Budget Excluded: $\geq 717\,\rho_c$)")

# Energy-consistent surviving envelopes
ax.loglog(f, asd_uldm_ou, color="#7c3aed", lw=1.7, ls="--", label=r"ULDM + LAGEOS Envelope ($\sigma_\varepsilon\leq 1.55\times 10^{-20}$): OU Tail Excluded")
ax.loglog(f, asd_uldm_g, color="#0f766e", lw=2.3, label=r"ULDM + LAGEOS Surviving: Smooth Cutoff ($f_{\mathrm{UV}}\leq 1.5\,\mathrm{Hz}$; BMV Macro Split)")
ax.loglog(f, asd_dr_ou, color="#0284c7", lw=1.9, label=r"Massless DR + Cassini Envelope ($\sigma_\varepsilon\leq 5.98\times 10^{-23}$; OU Clears L1)")

ax.annotate(
    "Round-3 Self-Falsification:\n"
    r"Nov-26 $\sigma_\varepsilon = 1.52\times 10^{-17}$ violates" "\n"
    r"CMB $\Delta N_{\mathrm{eff}}$ / LAGEOS+DM energy" "\n"
    r"budget ($717$ – $5.7\times 10^7\,\rho_c$)",
    xy=(1.2, 6.0e-18), xytext=(13.0, 2.3e-18),
    arrowprops=dict(arrowstyle="->", color="#9a3412", lw=1.2),
    fontsize=8.5, color="#9a3412",
    bbox=dict(boxstyle="round,pad=0.38", fc="#fff7ed", ec="#fdba74", lw=0.85),
)

ax.annotate(
    r"Main Branch ($\omega \to -3/2$):" "\n"
    r"$S_h(f) \equiv 0$, BUT tree-level" "\n"
    r"Flanagan $(T_{\mathrm{SM}})^2 / (2\Lambda_\delta^4)$" "\n"
    r"forces $\Lambda_\delta \geq 1\,\mathrm{TeV}$ (LHC)",
    xy=(160.0, 5e-27), xytext=(135.0, 2.6e-27),
    fontsize=8.4, color="#1e3a5f",
    bbox=dict(boxstyle="round,pad=0.38", fc="#f0f9ff", ec="#93c5fd", lw=0.85),
)

ax.set_xlim(0.2, 2500)
ax.set_ylim(1e-28, 1e-16)
ax.set_xlabel("Frequency  $f$  [Hz]")
ax.set_ylabel(r"Strain-Equivalent ASD  $S_h^{1/2}(f)$  [$\mathrm{Hz}^{-1/2}$]")
ax.set_title("Joint LIGO O3b, Energy-Budget & Fifth-Force Exclusion of Scalar Stiffness Noise (v2026.12.01)", fontweight="bold", pad=11)
ax.grid(True, which="both", ls="--", lw=0.5, alpha=0.4)
ax.legend(loc="lower left", frameon=True, facecolor="white", framealpha=0.94, fontsize=7.6)

fig.tight_layout()
out_path = out_dir / "ligo_o3b_vmad_bounds.png"
fig.savefig(out_path, dpi=200)
print(f"VERIFIED: Generated assets/{out_path.name} ({out_path.stat().st_size} bytes)")
