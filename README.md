# Xiaoyi Li · Quantum error correction and fault-tolerant quantum computing

[Research homepage](https://xyl369.github.io/vmad-research/) · [中文主页](https://xyl369.github.io/vmad-research/?lang=zh) · [ORCID](https://orcid.org/0009-0000-0482-2376)

## Surface-code burst decoding · v1.5.1

*When does averaging over possible burst locations help surface-code decoding?*

We applied ordinary matching to the same 12,000 phase-burst records at distance 9. With an accurate location estimate, averaging over possible centers gave 758 logical failures, compared with 699 for direct placement. Shifting the estimate two lattice pitches along +x gave 1,187 failures with direct placement and 1,102 with averaging. The corresponding counts for +y were 781 and 802. The +y difference was inconclusive.

A separate distance-9 simulation held the location estimate and elementary channel marginals fixed across two sampling models. When each channel drew its center independently, averaging increased the logical failure rate for phase bursts by 0.210 percentage points at a one-pitch offset and reduced it by 0.330 percentage points at two pitches. For a one-round disk at two pitches, direct placement gave fewer failures with a shared center and averaging gave fewer with independent draws.

[Preprint PDF](https://zenodo.org/records/25595026/files/Paper-A-v1.5.1.pdf) · [Reproducibility package](https://zenodo.org/records/25595026/files/Reproducibility.zip) · [LaTeX source](https://zenodo.org/records/25595026/files/Manuscript-Source.zip) · [Zenodo 10.5281/zenodo.25595026](https://doi.org/10.5281/zenodo.25595026)

Version 1.5.1 clarifies the offsets in Table II and distinguishes the number of nonzero contrasts in Table V from the total number of shots. The simulation data, numerical results and reproducibility package are unchanged from [v1.5.0](https://doi.org/10.5281/zenodo.25559772).

**表面码突发错误解码 · v1.5.1**　在码距 9 的相位突发模拟中，普通匹配使用同一批 12,000 条记录。定位准确时，空间平均比直接放置多出 59 次逻辑失败。估计位置沿 +x 偏移两个晶格间距时，空间平均减少了 85 次失败。沿 +y 同样偏移时，差异尚未排除零。

另一组码距 9 的模拟比较了两种中心抽样方式。两种方式下，估计位置和各基本通道的边缘概率保持相同。各通道独立抽取中心时，平均法相较直接放置使相位突发的逻辑失败率在偏移一格时增加 0.210 个百分点，在偏移两格时降低 0.330 个百分点。对于偏移两格的单轮圆盘噪声，共享中心时直接放置的失败次数较少，独立抽取中心时平均法的失败次数较少。

v1.5.1 明确了表 II 的偏移条件，并在表 V 中区分非零对比记录数与总样本量。模拟数据、数值结果和复算包均沿用 [v1.5.0](https://doi.org/10.5281/zenodo.25559772)。

**Author contribution and AI use.** Xiaoyi Li defined the research question and critically reviewed the arguments, results and limitations. At his request, the study compared decoding rules under uncertain localization and included further checks of the physical interpretation and numerical results. OpenAI Codex helped propose and run the simulations, derive the counterexample, analyze results, prepare figures and draft and revise the text. Google Antigravity assisted with physical interpretations, cross-checks and revision. Both tools assisted with literature searches and reference checks. Li takes responsibility for the manuscript. [Full disclosure, p. 8](https://zenodo.org/records/25595026/files/Paper-A-v1.5.1.pdf#page=8)

**作者贡献与 AI 使用**　李小毅确定研究问题，审阅了论证、结果和局限，并要求比较定位不确定时的解码规则，进一步核查物理解释和数值结果。OpenAI Codex 协助提出并实施模拟、推导反例、分析结果、制图、起草和修订正文。Google Antigravity 协助提出物理解释、交叉核验和修订。两种工具均参与文献检索及引文核对。作者对论文内容负责。[完整说明见第 8 页](https://zenodo.org/records/25595026/files/Paper-A-v1.5.1.pdf#page=8)。

### Earlier comparison · v1.4.0

*When Spatial Reweighting Helps or Hurts Surface-Code Decoding under Error Bursts*

How should a decoder use an uncertain burst location? In one distance-9 simulation, a padded disk displaced by one spacing gave 446 logical failures for a horizontal shift and 857 for a vertical shift under ordinary matching. Blind matching gave 582 failures on the same 60,000 records. With correlated matching, both counts exceeded the corresponding blind baseline. The revision adds matched controls and examines the effects of false alarms in quiet rounds.

[Preprint PDF](https://zenodo.org/records/25320725/files/Spatial_Reweighting_SurfaceCode_Bursts.pdf) · [Verification package](https://zenodo.org/records/25320725/files/Spatial_Reweighting_SurfaceCode_Bursts_verification.zip) · [Zenodo 10.5281/zenodo.25320725](https://doi.org/10.5281/zenodo.25320725)

**表面码突发错误解码 · v1.4.0**　修订版增加了定位偏差和空间重赋权的对照分析。主页保留了 v1.4.0 的方向对照和 v1.3.0 的对角偏移测试。

The [interactive chart](https://xyl369.github.io/vmad-research/#diagonal) shows a separate diagonal-offset test from [v1.3.0](https://doi.org/10.5281/zenodo.24884881). See the [earlier paper](https://zenodo.org/records/24884881/files/SurfaceCode_Burst_Decoding_v1.3.0.pdf), [simulation code](https://github.com/xyl369/surface-code-burst-decoding) and [archived counts](https://github.com/xyl369/surface-code-burst-decoding/blob/6a73b8b561585914bdf69df1df485f10a5cd39ff/data/paper_a_burst_results.json#L1373-L1462).

## Erasure statistics for layout and code selection · v1.0.0

*Which erasure statistics suffice for layout and code selection in modular quantum computing?*

For a fixed workload, deadline and risk budget, how much information about erasures does an engineer need to select the lowest-power feasible code family? On the study’s design grid, the reference model requires 16 prespecified linear means. One suffices if inner patches fail independently and any patch fault counts as a block failure.

The [seven-site example](https://xyl369.github.io/vmad-research/#code-selection) compares two Steane layouts under synthetic erasure models with identical one-site and pairwise probabilities. The preferred layout reverses. This preprint cites the earlier resource study below as a separate work.

[Preprint PDF](https://zenodo.org/records/25320659/files/Erasure_Statistics_for_Layout_and_Code_Selection.pdf) · [Reproduction package](https://zenodo.org/records/25320659/files/Erasure_Statistics_Reproducibility.zip) · [Zenodo 10.5281/zenodo.25320659](https://doi.org/10.5281/zenodo.25320659)

**Author contribution.** Xiaoyi Li defined the question of how the minimum number of linear means for code-family selection depends on the fault model. Li reviewed the manuscript and takes responsibility for the work. [Author contribution and AI assistance](https://xyl369.github.io/vmad-research/#contribution) · [Preprint disclosure, p. 25](https://zenodo.org/records/25320659/files/Erasure_Statistics_for_Layout_and_Code_Selection.pdf#page=25)

**模块布局与纠错码选择 · v1.0.0**　本文用合成输入研究擦除统计量对布局排序和码族选择的影响。它引用了下方独立归档的早期资源估算研究，二者各有自己的 DOI。 [作者贡献与 AI 使用说明](https://xyl369.github.io/vmad-research/?lang=zh#contribution)

## Earlier resource estimates for superconducting processors · v2.2.0

*Internal Background Limits, Modular Erasure Overhead, and Cryogenic Power Trade-offs in Superconducting Fault-Tolerant Quantum Computation*

This companion study estimates how radiation, mechanical stress, modular error recovery and cryogenic wiring affect reliable computation. The annual gate counts omit a separate budget for residual magic-state errors and lack a verified supply schedule. They cannot certify an end-to-end failure probability of 1%. The archived model records its surface-code calibration as v1.2.0 in the [dataset metadata](https://github.com/xyl369/embodied-ftqc-bounds/blob/main/data/coupled_ftqc_v2_results.json#L1-L47).

[Read the preprint](https://github.com/xyl369/embodied-ftqc-bounds/blob/main/manuscript/main.pdf) · [Code and reproduction instructions](https://github.com/xyl369/embodied-ftqc-bounds) · [Model results](https://github.com/xyl369/embodied-ftqc-bounds/blob/main/data/coupled_ftqc_v2_results.json) · [Zenodo 10.5281/zenodo.24885016](https://doi.org/10.5281/zenodo.24885016)

## VMAD research archive

This repository hosts the bilingual website and earlier **Vacuum Metastability and Anomalous Decoherence (VMAD)** material. Each quantum computing study has its own citation record and accompanying files on Zenodo. The computing studies do not assume the scalar-noise hypothesis.

**Corrections · 14 and 21 December 2026**

The [scope notes](https://xyl369.github.io/vmad-research/evolution-and-audit.html#scope-20261221) supersede claims on the original figures and in the historical programs. The [eight-row comparison](https://xyl369.github.io/vmad-research/unified-synthesis.html#budgets) reconciles two different energy and failure budgets. The 1 TeV example passes a model criterion. The echo ratios refer to decay exponents under an assumed noise process. None of these calculations reports a device measurement.

中文勘误见[证据范围](https://xyl369.github.io/vmad-research/evolution-and-audit.html?lang=zh#scope-20261221)与[八行预算对照](https://xyl369.github.io/vmad-research/unified-synthesis.html?lang=zh#budgets)。原图、原脚本与日志保留了历史措辞。

The earlier Earth estimate of 0.109 and related planetary extrapolations were withdrawn. They need a consistent derivation of field correlations and detector response. The 1.5 Hz cutoff was an input to a Gaussian example. The O3b sensitivity comparison alone cannot establish this limit. The [correction log](https://xyl369.github.io/vmad-research/evolution-and-audit.html#corrections) also explains the energy convention in the December calculation.

| Archive | Contents |
| --- | --- |
| [Research statement](https://xyl369.github.io/vmad-research/research-statement.html) · [Original PDF](VMAD_Research_Statement_2026-12-01.pdf) | The 1 December 2026 model, figures and proposed research programme |
| [Theoretical framework](https://xyl369.github.io/vmad-research/unified-synthesis.html) · [Exploratory notes](https://xyl369.github.io/vmad-research/frontier-outlook.html) | Assumptions, proposed observations and separate conjectures |
| [Revision history](https://xyl369.github.io/vmad-research/evolution-and-audit.html) · [Bibliography](https://xyl369.github.io/vmad-research/bibliography.html) | Earlier revisions, open questions and 1,247 collected references |
| [Working paper](https://doi.org/10.5281/zenodo.24553100) · [Software](https://doi.org/10.5281/zenodo.24553243) | Zenodo records for the VMAD baseline of 26 November 2026 |

## Reproducing the historical VMAD calculations

The [scripts](verification/) and [recorded output](verification/verification_output_2026-12-01.txt) preserve the 1 December assumptions, including examples later withdrawn. A successful run checks numerical consistency under those assumptions. The plotting scripts write figures into `assets/`, so use a working copy.

The December archive contains six numerical or symbolic programs and one plotting program. The [26 November baseline](https://github.com/xyl369/vmad-research/releases/tag/v2026.11.26) has five plus one. To reproduce the December figures, run the originals only in a disposable copy with CPython 3.12.12, NumPy 2.5.5, SciPy 1.16.3, SymPy 1.14.0 and Matplotlib 3.11.2.

**Recommended test with SciPy 1.18.1** · From this repository root, use a fresh Python 3.12 environment. The first install requires a package source. The two Python checks themselves run offline.

    python3.12 -m venv .env-replay
    .env-replay/bin/python -m pip install -r replay/requirements.txt
    .env-replay/bin/python -IB replay/run.py
    .env-replay/bin/python -B replay/budgets.py

The [runner](replay/run.py) copies the scripts and data into a temporary folder. It adapts only the obsolete import and wraps [sph_harm_y](https://docs.scipy.org/doc/scipy/reference/generated/scipy.special.sph_harm_y.html) with the old degree, order and angle convention. Two analytic checks use nonzero order and unequal angles. All seven stdout checksums matched the [SciPy 1.16.3 reference](replay/stdout.sha256) on macOS arm64. A formatting or platform difference can change a hash. Generated figures in the temporary directory are discarded, and their pixels are outside the comparison.

The standalone [budget check](replay/budgets.py) uses only the Python standard library. It prints the [eight cases](replay/budgets.csv) on stdout and [spectrum, echo and scale checks](replay/moments.txt) on stderr. The 1 December code remains unchanged. The 21 December compatibility runner and audit are supplementary tools. The CFF entry identifies the 1 December historical programs only.

**中文复算说明**　以上命令在独立环境运行七个程序，适配器仅在临时副本中交换球谐函数参数。旧脚本和图片保留原样。本次比较七个程序的标准输出，不比较图片像素。单独运行 replay/budgets.py 仅需 Python 标准库。它会输出两套口径、两个单项替换和八组结果，并核对历史日志的显示精度。

## Licensing

The VMAD Python scripts in `verification/` use the [MIT License](LICENSE). Xiaoyi Li’s original VMAD text, PDF and generated figures use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The benchmark sensitivity curves in `verification/data/` retain their LIGO/GWOSC attribution. Each preprint’s Zenodo record provides licensing and citation information.
