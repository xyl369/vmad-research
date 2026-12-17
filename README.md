# Xiaoyi Li · Quantum error correction and fault-tolerant quantum computing

[Research homepage](https://xyl369.github.io/vmad-research/) · [中文主页](https://xyl369.github.io/vmad-research/?lang=zh) · [ORCID](https://orcid.org/0009-0000-0482-2376)

## Surface-code burst decoding · v1.4.0

*When Spatial Reweighting Helps or Hurts Surface-Code Decoding under Error Bursts*

How should a decoder use an uncertain burst location? In one distance-9 simulation, a padded disk displaced by one spacing gave 446 logical failures for a horizontal shift and 857 for a vertical shift under ordinary matching. Blind matching gave 582 failures on the same 60,000 records. With correlated matching, both counts exceeded the corresponding blind baseline. The revision adds matched controls and examines the effects of false alarms in quiet rounds.

[Preprint PDF](https://zenodo.org/records/25320725/files/Spatial_Reweighting_SurfaceCode_Bursts.pdf) · [Verification package](https://zenodo.org/records/25320725/files/Spatial_Reweighting_SurfaceCode_Bursts_verification.zip) · [Zenodo 10.5281/zenodo.25320725](https://doi.org/10.5281/zenodo.25320725)

**表面码突发错误解码 · v1.4.0**　修订版增加了定位偏差和空间重赋权的对照分析。主页交互图沿用 v1.3.0 的仿真数据。

The [interactive chart](https://xyl369.github.io/vmad-research/#decoding) shows a separate diagonal-offset test from [v1.3.0](https://doi.org/10.5281/zenodo.24884881). See the [earlier paper](https://zenodo.org/records/24884881/files/SurfaceCode_Burst_Decoding_v1.3.0.pdf), [simulation code](https://github.com/xyl369/surface-code-burst-decoding) and [archived counts](https://github.com/xyl369/surface-code-burst-decoding/blob/6a73b8b561585914bdf69df1df485f10a5cd39ff/data/paper_a_burst_results.json#L1373-L1462).

## Erasure statistics for layout and code selection · v1.0.0

*Which erasure statistics suffice for layout and code selection in modular quantum computing?*

For a fixed workload, deadline and risk budget, how much information about erasures does an engineer need to select the lowest-power feasible code family? On the study’s design grid, the reference model requires 16 prespecified linear means. One suffices if inner patches fail independently and any patch fault counts as a block failure.

The [seven-site example](https://xyl369.github.io/vmad-research/#code-selection) compares two Steane layouts under synthetic erasure models with identical one-site and pairwise probabilities. The preferred layout reverses. This preprint cites the earlier resource study below as a separate work.

[Preprint PDF](https://zenodo.org/records/25320659/files/Erasure_Statistics_for_Layout_and_Code_Selection.pdf) · [Reproduction package](https://zenodo.org/records/25320659/files/Erasure_Statistics_Reproducibility.zip) · [Zenodo 10.5281/zenodo.25320659](https://doi.org/10.5281/zenodo.25320659)

**模块布局与纠错码选择 · v1.0.0**　本文用合成输入研究擦除统计量对布局排序和码族选择的影响。它引用了下方独立归档的早期资源估算研究，二者各有自己的 DOI。

## Earlier resource estimates for superconducting processors · v2.2.0

*Internal Background Limits, Modular Erasure Overhead, and Cryogenic Power Trade-offs in Superconducting Fault-Tolerant Quantum Computation*

This companion study estimates how radiation, mechanical stress, modular error recovery and cryogenic wiring affect reliable computation. The annual gate counts omit a separate budget for residual magic-state errors and lack a verified supply schedule. They cannot certify an end-to-end failure probability of 1%. The archived model records its surface-code calibration as v1.2.0 in the [dataset metadata](https://github.com/xyl369/embodied-ftqc-bounds/blob/main/data/coupled_ftqc_v2_results.json#L1-L47).

[Read the preprint](https://github.com/xyl369/embodied-ftqc-bounds/blob/main/manuscript/main.pdf) · [Code and reproduction instructions](https://github.com/xyl369/embodied-ftqc-bounds) · [Model results](https://github.com/xyl369/embodied-ftqc-bounds/blob/main/data/coupled_ftqc_v2_results.json) · [Zenodo 10.5281/zenodo.24885016](https://doi.org/10.5281/zenodo.24885016)

## VMAD research archive

This repository hosts the bilingual website and earlier **Vacuum Metastability and Anomalous Decoherence (VMAD)** material. Each quantum computing study has its own citation record and accompanying files on Zenodo. The computing studies do not assume the scalar-noise hypothesis.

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

The VMAD Python scripts in `verification/` use the [MIT License](LICENSE). Xiaoyi Li’s original VMAD text, PDF and generated figures use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The benchmark sensitivity curves in `verification/data/` retain their LIGO/GWOSC attribution. Each preprint’s Zenodo record provides licensing and citation information.
