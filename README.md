# Xiaoyi Li · Quantum memory, error correction and fault-tolerant quantum computing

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

## EORAE-I · Qubit memory and delayed information · v1.0.0

*Optimal storage and readout of a dephasing qubit with delayed classical information*

A receiver must record a path estimate before learning which phase quadrature to measure. With only one qubit of memory, how much does the order of disclosure matter? For two equally likely orthogonal axes, Table I gives the following theoretical optima at a common deadline. With a path accuracy target of 80%, contrast 0.9 and cumulative retention factors 0.9 and 0.35, the receiver succeeds with probability 67.1237% if the axis arrives first and 63.4850% if the sign arrives first. Learning the axis first lets the receiver measure the qubit immediately and save the result in a classical record. The sign can arrive later. At the deadline, disclosing the axis first raises the success probability by 3.639 percentage points compared with disclosing the sign first.

In Table II the entire label arrives at one of two possible times. In the second example, with a path accuracy target of 80%, a timing cue during storage raises the success probability by 0.040658 percentage points over the optimum without advance notice.

For the general timing problem, an independent clock releases the entire label at one of N possible times. For a single qubit undergoing independent dephasing, with fixed retention per interval and a path accuracy target below unity, at most N − 1 scheduled logical rotations after the initial alignment attain the optimum over finite adaptive strategies with any finite classical record. This holds for finite planar signal sets that fit within a closed 90° sector after sign choices.

[Preprint PDF](https://zenodo.org/records/25596851/files/EORAE-I-v1.0.0.pdf) · [LaTeX source](https://zenodo.org/records/25596851/files/Manuscript-Source.zip) · [Preprint DOI 10.5281/zenodo.25596851](https://doi.org/10.5281/zenodo.25596851)

[Reproducibility package](https://zenodo.org/records/25596775/files/Reproducibility.zip) · [Software DOI 10.5281/zenodo.25596775](https://doi.org/10.5281/zenodo.25596775) · [GitHub](https://github.com/xyl369/eorae-i)

**经典信息延迟到达时单量子位的最优存储与读出 · v1.0.0**　接收者必须先记录路径估计，随后才得知应该测量哪个相位分量。只能存储一枚量子位时，先得到哪条信息会影响最终判断吗？在表 I 的理论算例中，两个测量轴正交且等可能。路径正确率目标为 80%，对比度为 0.9，两个时刻的累计保留率为 0.9 和 0.35。先给测量轴时，最终判别正确率为 67.1237%，先给符号时为 63.4850%。先知道测量轴，接收者就能立即测量量子位，把结果存入经典记录，等符号送达后再判断。在这个算例中，先给测量轴比先给符号的最终正确率高 3.639 个百分点。

表 II 考察完整标签在两个候选时刻之一送达的情形。第二个算例中，路径正确率目标为 80%。中途告知标签何时送达，能使判别正确率比无预告时的最优值高 0.040658 个百分点。

一般情形下，独立时钟在 N 个候选时刻之一送达完整标签。接收者可保留任意有限的经典记录和一枚量子位。各段独立退相位，每段保留率固定。若路径正确率目标低于 1，且有限个平面信号向量经符号选择后落在同一闭直角扇区内，初始对齐后至多 N − 1 次预排逻辑旋转就能达到所有允许的有限自适应策略中的最优值。

**EORAE-I licenses** · The article, figures, documentation and numerical results are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The Python code is available under the [MIT License](https://opensource.org/license/mit). 论文、图件、文档及数值结果采用 CC BY 4.0，Python 代码采用 MIT 许可。

**Author contribution and AI use.** Xiaoyi Li set the research direction, directed the comparison of alternative arguments and reviewed the revised manuscript. OpenAI Codex assisted with the model, proofs, counterexamples, literature search, code, calculations, figures, writing and Chinese translation. Google Antigravity assisted with critical review of the mathematics, prior work and experimental interpretation. Anthropic Claude, accessed through Antigravity, reviewed terminology and consistency between the two languages. Li takes responsibility for the scientific claims and the use of these tools. [Full disclosure, pp. 22–23](https://zenodo.org/records/25596851/files/EORAE-I-v1.0.0.pdf#page=22)

**作者贡献与 AI 使用**　李小毅确定研究方向，指导不同论证的比较并审阅了修订稿。OpenAI Codex 协助建模、论证、构造反例、检索文献、编程、计算、制图、写作及中文翻译。Google Antigravity 协助审查数学论证、既有研究和实验解释。通过 Antigravity 使用的 Anthropic Claude 协助审校术语和中英文表述的一致性。作者对科学主张和工具使用负责。[完整说明见英文稿第 22–23 页](https://zenodo.org/records/25596851/files/EORAE-I-v1.0.0.pdf#page=22)。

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

**25 December 2026 · Scope of the historical results**

The [correction log](https://xyl369.github.io/vmad-research/evolution-and-audit.html#scope-20261225) gives the numbering used in the original table. G12 covers heat rejection and G15 covers causality. The 1 December PDF interchanges these labels on page 4. G20 gives a static compactness test. Dynamical collapse remains open. See the [assumptions for the energy and symmetry estimates](https://xyl369.github.io/vmad-research/research-statement.html#local-limits), the [proposed clock and acceleration test](https://xyl369.github.io/vmad-research/frontier-outlook.html#common-potential) and the [comparison of two quantum record tasks](https://xyl369.github.io/vmad-research/bibliography.html#bennett-eorae).

**2026 年 12 月 25 日 · 历史结论的适用范围**　[编号勘误](https://xyl369.github.io/vmad-research/evolution-and-audit.html?lang=zh#scope-20261225)按原表明确 G12 为散热、G15 为因果性。12 月 1 日 PDF 第 4 页将两者写反。G20 给出静态紧致度条件，动态坍缩仍待研究。另见[能量与对称性假设](https://xyl369.github.io/vmad-research/research-statement.html?lang=zh#local-limits)、[钟差与加速度检验方案](https://xyl369.github.io/vmad-research/frontier-outlook.html?lang=zh#common-potential)及[两种量子记录任务对照](https://xyl369.github.io/vmad-research/bibliography.html?lang=zh#bennett-eorae)。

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
