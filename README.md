# Xiaoyi Li · Quantum error correction and fault-tolerant quantum computing

[Research homepage](https://xyl369.github.io/vmad-research/) · [中文主页](https://xyl369.github.io/vmad-research/?lang=zh) · [ORCID](https://orcid.org/0009-0000-0482-2376)

## Surface-code burst decoding · v1.3.0

*Soft-Halo and Bayesian-Marginalized Decoding of Spatiotemporally Correlated Error Bursts under Imperfect Localization in Rotated Surface Codes*

How should a decoder use a burst location when that location is uncertain? The study compares decoders on paired simulated error records. In one distance-9 example with a burst radius of 2.5 lattice spacings and a one-spacing diagonal location error, hard erasure produced 2,037 logical failures in 60,000 trials. Blind decoding produced 578, soft weighting 438 and Bayesian marginalization 401. The study also examines the cost of false alarms in quiet rounds.

[Read the preprint](https://github.com/xyl369/surface-code-burst-decoding/blob/main/manuscript/main.pdf) · [Code and reproduction instructions](https://github.com/xyl369/surface-code-burst-decoding) · [Simulation results](https://github.com/xyl369/surface-code-burst-decoding/blob/main/data/paper_a_burst_results.json#L1374-L1460) · [Zenodo 10.5281/zenodo.24884881](https://doi.org/10.5281/zenodo.24884881)

## Erasure statistics for layout and code selection · Work in progress

Which erasure statistics suffice to rank layouts of a quantum code? How does the answer change when the decision is which code family can meet a fixed workload and deadline at the lowest installed power within a risk budget?

The [seven-site example](https://xyl369.github.io/vmad-research/#code-selection) compares two Steane layouts under synthetic erasure models with identical one-site and pairwise probabilities. The preferred layout reverses. The manuscript is in preparation.

## Earlier resource estimates for superconducting processors · v2.2.0

*Internal Background Limits, Modular Erasure Overhead, and Cryogenic Power Trade-offs in Superconducting Fault-Tolerant Quantum Computation*

This companion study estimates how radiation, mechanical stress, modular error recovery and cryogenic wiring affect reliable computation. The annual gate counts omit a separate budget for residual magic-state errors and lack a verified supply schedule. They cannot certify an end-to-end failure probability of 1%. The archived model records its surface-code calibration as v1.2.0 in the [dataset metadata](https://github.com/xyl369/embodied-ftqc-bounds/blob/main/data/coupled_ftqc_v2_results.json#L1-L47).

[Read the preprint](https://github.com/xyl369/embodied-ftqc-bounds/blob/main/manuscript/main.pdf) · [Code and reproduction instructions](https://github.com/xyl369/embodied-ftqc-bounds) · [Model results](https://github.com/xyl369/embodied-ftqc-bounds/blob/main/data/coupled_ftqc_v2_results.json) · [Zenodo 10.5281/zenodo.24885016](https://doi.org/10.5281/zenodo.24885016)

## VMAD research archive

This repository hosts the bilingual website and earlier **Vacuum Metastability and Anomalous Decoherence (VMAD)** material. The two archived quantum computing preprints have separate repositories and citation records. The computing studies do not assume the scalar-noise hypothesis.

**Correction · 14 December 2026**

The earlier Earth estimate of 0.109 and related planetary comparisons need a consistent derivation of field correlations and detector response. The 1.5 Hz cutoff was an input to a Gaussian example. The O3b sensitivity comparison alone cannot establish this limit. The [correction log](https://xyl369.github.io/vmad-research/evolution-and-audit.html#corrections) also explains the energy convention in the December calculation.

| Archive | Contents |
| --- | --- |
| [Research statement](https://xyl369.github.io/vmad-research/research-statement.html) · [Original PDF](VMAD_Research_Statement_2026-12-01.pdf) | The 1 December 2026 model, figures and proposed research programme |
| [Theoretical framework](https://xyl369.github.io/vmad-research/unified-synthesis.html) · [Exploratory notes](https://xyl369.github.io/vmad-research/frontier-outlook.html) | Assumptions, proposed observations and separate conjectures |
| [Revision history](https://xyl369.github.io/vmad-research/evolution-and-audit.html) · [Bibliography](https://xyl369.github.io/vmad-research/bibliography.html) | Earlier revisions, open questions and 1,247 collected references |
| [Working paper](https://doi.org/10.5281/zenodo.24553100) · [Software](https://doi.org/10.5281/zenodo.24553243) | Zenodo records for the VMAD baseline of 26 November 2026 |

## Reproducing the historical VMAD calculations

The [scripts](verification/) and [recorded output](verification/verification_output_2026-12-01.txt) preserve the 1 December assumptions, including examples later withdrawn. A successful run checks numerical consistency under those assumptions. The plotting scripts write figures into `assets/`, so use a working copy.

Use Python 3.10 or later with NumPy, SciPy, SymPy and Matplotlib. From the repository root run

```bash
python3 verification/verify_nogo_bounds.py
python3 verification/verify_planetary_node_bounds.py
python3 verification/verify_embodied_observer_bounds.py
python3 verification/plot_ligo_o3b_bounds.py
python3 verification/verify_closure_theorems.py
python3 verification/check_Ih_Y6.py
python3 verification/checks_constants_rates.py
```

## Licensing

The VMAD Python scripts in `verification/` use the [MIT License](LICENSE). Xiaoyi Li’s original VMAD text, PDF and generated figures use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The benchmark sensitivity curves in `verification/data/` retain their LIGO/GWOSC attribution. The two preprint repositories provide their own licensing and citation information.
