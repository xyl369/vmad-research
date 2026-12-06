# VMAD Research Portal & Reproducible Verification Suite (`v2026.12.01`)

[![Software DOI (2026.11.26 Archive)](https://zenodo.org/badge/DOI/10.5281/zenodo.24553243.svg)](https://doi.org/10.5281/zenodo.24553243)
[![Working Paper DOI (2026.11.26 Archive)](https://zenodo.org/badge/DOI/10.5281/zenodo.24553100.svg)](https://doi.org/10.5281/zenodo.24553100)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0000--0482--2376-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0000-0482-2376)

**Author:** Xiaoyi Li (Unaffiliated Independent Theoretical Physics & Quantum Information Researcher · Non-Commercial)  
**ORCID:** [0009-0000-0482-2376](https://orcid.org/0009-0000-0482-2376)  
**Live Portal:** [xyl369.github.io/vmad-research](https://xyl369.github.io/vmad-research/)  
**Active Edition:** `v2026.12.01` (1 December 2026 · Round-3 Adversarial Red-Team & Embodied FTQC Upgrade)  
**Archived Zenodo Baseline (`v2026.11.26`):** Working Paper [`10.5281/zenodo.24553100`](https://doi.org/10.5281/zenodo.24553100) *(concept `10.5281/zenodo.24553099`)* · Software [`10.5281/zenodo.24553243`](https://doi.org/10.5281/zenodo.24553243) *(concept `10.5281/zenodo.24553242`)* — *next Zenodo DOI reserved for standalone `quant-ph` Paper #1 preprint.*

### Latest Standalone QEC/FTQC Outputs (`2026-12-06`)
- **Surface-Code Burst Decoding (`v1.3.0`, primary):** *Soft-Halo and Bayesian-Marginalized Decoding of Spatiotemporally Correlated Error Bursts under Imperfect Localization in Rotated Surface Codes* — 8.01M circuit-level Stim trajectories (30.4M PyMatching evaluations, $d = 5$–$15$), Willow/Kurilovich-calibrated $Z$-biased phase bursts, bounded sliding-window updates, quiet-round false alarms, `6/6 pytest` ([GitHub](https://github.com/xyl369/surface-code-burst-decoding) · [DOI: `10.5281/zenodo.24884881`](https://doi.org/10.5281/zenodo.24884881); *submitted for double-anonymous peer review, awaiting initial editorial check*).
- **Superconducting FTQC Resource Bounds (`v2.2.0`, companion):** *Internal Background Limits, Modular Erasure Overhead, and Cryogenic Power Trade-offs in Superconducting Fault-Tolerant Quantum Computation* — radiation/PCB/mechanical burst benchmarks, stabilizer-valid outer erasure codes, 5-stage cryogenic heat loads, `<15 s` offline reproduction, `7/7 pytest` ([GitHub](https://github.com/xyl369/embodied-ftqc-bounds) · [DOI: `10.5281/zenodo.24885016`](https://doi.org/10.5281/zenodo.24885016)).

---

## Overview

This repository hosts the bilingual research portal, exact 4-page English submission statement (`VMAD_Research_Statement_2026-12-01.pdf`), 3-round adversarial red-team self-falsification trail (`evolution-and-audit.html`), 1,247-record curated foundational physics bibliography (`bibliography.html`), isolated conditional outlook (`frontier-outlook.html`), and **six executable Python/SymPy/SciPy verification scripts + 1 joint exclusion plotting script** for the **VMAD (Vacuum Metastability & Anomalous Decoherence)** programme.

Consolidated under a single primary background (**W2: $\Lambda>0$ de Sitter / closed-universe operator algebras & QRF** — retiring Jacobson equilibrium and the earlier Three-Channel Division), VMAD `v2026.12.01` comprises three conflict-free quantitative pillars:

1. **Pillar I — Local Spacetime Uncontrollability No-Go Bounds (`verify_nogo_bounds.py`, `verify_closure_theorems.py`):**
   - UV firewall heuristic ($\sim 7.49 \times 10^{80}\ \mathrm{J}$); Dirichlet gradient wall $\delta^2 \le \frac{1}{2\omega_{\min}+3}\frac{r_s}{R}$ ruling out canonical soft-shell metric reduction at $\ge 7.22 \times 10^{47}\ \mathrm{J}$;
   - Exact $8\pi$ Schwarzschild no-horizon ceilings (EW `8.32 cm`, QCD `39.59 km`, Planck `5.59×10⁻³⁶ m`) and realistic crustal weight bounds (`8.48 keV` air, `45.56 keV` seawater, **`0.27–0.30 MeV`** for 150–250 MPa granite, `0.431 MeV` at 1 GPa);
   - Palatini $\omega \to -3/2$ limit (`-2(2ω+3) ≡ 0`) plus **Flanagan (2004, *PRL* 92, 071101) tree-level contact operator** $\mathcal{L}_{\mathrm{eff}} = +(T_{\mathrm{SM}})^2/(2\Lambda_\delta^4)$ forcing **$\Lambda_\delta \gtrsim 1\ \mathrm{TeV}$** from unitary-gauge LHC physics (raising pinning energy density $u_{\mathrm{pin}}$ by $10^{12}\times$ to $\ge 1.04\times 10^{17}\ \mathrm{J/m^3}$ even at $\delta_*=10^{-16}$);
   - Transparent disclosure of the `A3` QFT renormalization trilemma (Months 1–2 1-loop $Z_\delta(\mu)$ EFT audit target) and exact $I_h$ dynamical $l=2$ quadrupole vanishing.

2. **Pillar II — Embodied Fault-Tolerant Quantum Computation Resource Bounds & Pure-Physics Solar-System Frontier (`verify_embodied_observer_bounds.py`, `verify_planetary_node_bounds.py`):** *(100% Zero New-Physics Dependence)*
   - Externally benchmarked to **Litinski (*Quantum* 3, 205, 2019, Table 1)** (`9.365×10⁶` vs. `9.37×10⁶` at $d=49$, `<0.05%`) and **Fellous-Asiani et al. (*PRX Quantum* 2, 040335, 2021)** Carnot–Landauer cooling;
   - Three-stage decomposition (`Stage 1 Landauer–Carnot → Stage 2 O(d³) MSD c_dec=0 → Stage 3 classical decoder sweep c_dec ∈ {0, 1, 10, 100, 1000}`) across 8 Solar-System thermal environments (`M=10³ kg`), landing **33.3–41.7 orders of magnitude below the abstract Lloyd bound** (`10^61.2`);
   - Symmetric decoding audit respecting **Bravyi–Suchara–Vargo (*PRA* 2014)** $O(n^2)$ 2D surface-code MLD vs. **Iyer–Poulin (2015)** `#P`-completeness for general non-planar/correlated codes (`6.07×` near-threshold uplift, still `8.42×10⁸×` below Landauer) + **Williams (STOC 2025)** workspace verification;
   - Pure-physics 3D Solar-System frontier (Figure 2, completely decoupled from Branch B′) and exact complex-permittivity 3.3 GHz seawater skin depth (**`7.30–11.98 mm`**, $\tan\delta=0.27<1$ invalidating earlier `4.38 mm`).

3. **Pillar III — Energy-Consistent Scalar-Noise Exclusion & 3-Round Red-Team Trail (`verify_nogo_bounds.py` §7, `plot_ligo_o3b_bounds.py`):**
   - **Formal Round-3 Retraction:** Retracts the Nov-26 $\sigma_\varepsilon=1.52\times 10^{-17}$ curve after independent cosmological energy-budget verification revealed `716.9–5.74×10⁷ ρ_c` and $g^2/R^2$ tidal calibration mismatch;
   - Surviving energy- and fifth-force-consistent envelopes: **ULDM+LAGEOS/LLR** ($\sigma_\varepsilon^{\max}=1.55\times 10^{-20}$; microscopic qubit `1.09×10⁻³¹` nil, macroscopic BMV Earth `0.109` → Moon `8.12×10⁻³` → Enceladus `1.71×10⁻⁴` → DRO `1.09×10⁻¹⁵`) and **Massless DR+Cassini** ($\sigma_\varepsilon^{\max}=5.98\times 10^{-23}$); LVK SGWB scalar-polarization cross-correlation targeted for Months 5–6.

---

## Repository Contents

| Path | Description |
| :--- | :--- |
| [`VMAD_Research_Statement_2026-12-01.pdf`](VMAD_Research_Statement_2026-12-01.pdf) | Exact 4-page English submission statement & 6-month Google `Stim` / EFT / SGWB plan |
| [`index.html`](index.html) / [`research-statement.html`](research-statement.html) | Bilingual (EN/ZH) overview portal & research statement |
| [`unified-synthesis.html`](unified-synthesis.html) | Single-background `W2` 3-tier architecture, Flanagan bound, embodied FTQC equations & `R1–R6` |
| [`evolution-and-audit.html`](evolution-and-audit.html) | Chronological evolution (`15 Oct – 1 Dec 2026`), 3-round red-team retraction ledger, honest `G01–G24` (`3 closed / 11 active / 10 open`) & dated GitHub snapshots |
| [`frontier-outlook.html`](frontier-outlook.html) | Isolated conditional speculative extrapolations (strictly decoupled from 4-page PDF) |
| [`bibliography.html`](bibliography.html) | Searchable working bibliography of 1,247 published foundational physics sources (collected sources, not authored publications) |
| [`verification/verify_nogo_bounds.py`](verification/verify_nogo_bounds.py) | Dirichlet wall, exact `8π` truncation, realistic granite, Flanagan $\Lambda_\delta\ge 1\ \mathrm{TeV}$, energy-consistent B′ & exact GW170817 |
| [`verification/verify_embodied_observer_bounds.py`](verification/verify_embodied_observer_bounds.py) | Litinski (2019) Table-1 check, 3-stage FTQC bounds across 8 sites, symmetric BSV vs. Iyer–Poulin audit, Williams (2025) & Figure 3 |
| [`verification/verify_planetary_node_bounds.py`](verification/verify_planetary_node_bounds.py) | Thermal/Diviner/ICESat-2 ceilings, exact complex-permittivity seawater skin depth (`7.30–11.98 mm`), macro-DM & decoupled 3D Figure 2 |
| [`verification/plot_ligo_o3b_bounds.py`](verification/plot_ligo_o3b_bounds.py) | Generates Figure 1 contrasting retracted Nov-26 curve vs. surviving ULDM+LAGEOS & DR+Cassini envelopes against LIGO O3b ASD |
| [`verification/verify_closure_theorems.py`](verification/verify_closure_theorems.py), [`check_Ih_Y6.py`](verification/check_Ih_Y6.py), [`checks_constants_rates.py`](verification/checks_constants_rates.py) | SymPy Jordan↔Einstein equivalence, ADM identity, exact `8π` truncation, Rayleigh $l=2$, $I_h$ vanishing & fundamental constants |
| [`verification/verification_output_2026-12-01.txt`](verification/verification_output_2026-12-01.txt) | Complete clean execution log (6+1 scripts + 3 figures, exit code 0, zero local paths) |

---

## Quick Reproduction

Requires Python 3.10+ with `numpy`, `scipy`, `sympy`, and `matplotlib`:

```bash
python3 verification/verify_nogo_bounds.py
python3 verification/verify_planetary_node_bounds.py
python3 verification/verify_embodied_observer_bounds.py
python3 verification/plot_ligo_o3b_bounds.py
python3 verification/verify_closure_theorems.py
python3 verification/check_Ih_Y6.py
python3 verification/checks_constants_rates.py
```

---

## Epistemic Status & Licensing

- **Epistemic Status:** Independent unpublished theoretical research and executable verification suites (`G01–G24`: **3 closed, 11 active, 10 open/conditional**). All retracted hypotheses across three red-team rounds are transparently logged on [`evolution-and-audit.html`](evolution-and-audit.html).
- **License:** All Python scripts in `verification/` are released under the **MIT License** ([`LICENSE`](LICENSE)). Original text, PDF dossier, and generated figures by Xiaoyi Li are released under **CC BY 4.0**. Benchmark sensitivity curves in `verification/data/` follow standard public LIGO/GWOSC attribution.
