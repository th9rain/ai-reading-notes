## 引言：两条路线之争

具身智能领域正在经历一场根本性的路线之争：**VLA（Vision-Language-Action）端到端模型** vs **世界模型（World Model）驱动的决策系统**。

- **VLA 路线**：一个模型从感知直接到动作，简单粗暴，数据驱动
- **世界模型路线**：先在"脑内模拟器"里预测未来，再据此决策

本文按时间线梳理两条路线的关键论文与技术演进，帮助理解当前技术格局与未来走向。

---

## 第一阶段：前 VLA 时代（2018-2022）——各自萌芽

### 世界模型的理论奠基
> **World Models** — Ha & Schmidhuber, 2018
>
> [arXiv:1803.10122](https://arxiv.org/abs/1803.10122)

首次系统性地将"世界模型"概念引入 AI 社区。核心思想：智能体通过 VAE 编码环境状态，用 RNN 预测未来，在"梦境"中训练策略网络。虽然只在简单游戏环境验证，但奠定了整个领域的理论范式。
> **DreamerV1/V2** — Hafner et al., 2020/2021
>
> [arXiv:1912.01603](https://arxiv.org/abs/1912.01603) / [arXiv:2010.02193](https://arxiv.org/abs/2010.02193)

Dreamer 系列证明了"在世界模型里做 RL"的可行性。在 Atari 和连续控制任务上，用想象的轨迹训练策略，样本效率远超 model-free 方法。

### 机器人操控的语言接入
> **SayCan** — Google, 2022
>
> [arXiv:2204.01691](https://arxiv.org/abs/2204.01691)

**里程碑意义**：首次让 LLM 参与机器人决策。SayCan 用 LLM 做高层规划（"要完成这个任务，步骤是什么"），用机器人自身的价值函数评估每个步骤是否可执行。开创了"大脑（LLM）+ 小脑（低层策略）"的分层范式。
> **RT-1** — Google, 2022
>
> [arXiv:2212.06817](https://arxiv.org/abs/2212.06817)

第一个将 Transformer 应用于真实机器人控制的大规模工作。在 13 台机器人、13 万+真实演示上训练，能执行 700+ 任务。证明了 Transformer 架构在机器人领域的可行性，但还没有引入语言模型。

---

## 第二阶段：VLA 概念确立（2023）——大模型接入机器人

### VLA 正式诞生
> **RT-2: Vision-Language-Action Models** — Google DeepMind, 2023.07
>
> [arXiv:2307.15818](https://arxiv.org/abs/2307.15818)

**划时代论文**。RT-2 正式提出 VLA 概念，将机器人动作编码为 token，与视觉和语言 token 统一处理。基于 PaLI-X（55B）和 PaLM-E 联合训练，机器人首次具备了语义推理能力——能理解"把苹果放在 3 上面"这种组合指令。在陌生场景成功率从 32%（RT-1）提升到 62%。
> **PaLM-E** — Google, 2023.03
>
> [arXiv:2303.03378](https://arxiv.org/abs/2303.03378)

将视觉和状态表示直接嵌入预训练 LLM，首次实现统一的多模态输入空间。562B 参数的"大力出奇迹"，为后续 VLA 模型提供了架构参考。

### 关键技术突破
> **Diffusion Policy** — Chi et al. (Columbia), 2023
>
> [arXiv:2303.04137](https://arxiv.org/abs/2303.04137)

用扩散模型生成机器人动作序列，而非直接回归。15 个任务平均提升 46%。核心洞察：动作空间是多模态的（同一个目标可以有多种达成路径），扩散模型天然适合建模这种多模态分布。后来成为 π₀ 的核心技术之一。
> **ACT / ALOHA** — Zhao et al. (Stanford), 2023
>
> [arXiv:2304.13705](https://arxiv.org/abs/2304.13705)

Action Chunking with Transformers：用 CVAE + Transformer 一次预测一段动作序列（chunk），解决单步预测的累积误差问题。ALOHA 双臂低成本遥操作平台让数据采集成本大幅降低。

### 世界模型的视频化转向
> **DreamerV3** — Hafner et al., 2023
>
> [arXiv:2301.04104](https://arxiv.org/abs/2301.04104)

跨 150+ 任务的通用世界模型 agent，首次在如此广泛的任务集上统一验证。后续发表在 Nature 2025，标志世界模型从"实验室玩具"走向"严肃科学"。
> **UniSim** — Yang et al. (Google), 2023
>
> [arXiv:2310.06680](https://arxiv.org/abs/2310.06680)

用视频生成模型作为"通用模拟器"，给定当前画面和动作指令，生成未来的视觉观测。预示了"视频世界模型"这条技术路线。

---

## 第三阶段：开源化与多路线并行（2024）——百花齐放

### VLA 开源元年
> **OpenVLA** — Kim et al. (Stanford), 2024.06
>
> [arXiv:2406.09246](https://arxiv.org/abs/2406.09246)

**第一个完全开源的 VLA 模型**。基于 Llama 2 + DINOv2 + SigLIP，7B 参数却超越了闭源的 RT-2-X（55B）。在 97 万真实机器人演示上训练。降低了 VLA 研究的门槛，成为学术界的标准 baseline。
> **Octo** — Team et al. (Stanford/Berkeley), 2024.05
>
> [arXiv:2405.12213](https://arxiv.org/abs/2405.12213)

跨平台、多任务的通用机器人策略。93M 参数的轻量方案，强调"一个策略控制多种机器人"的泛化能力。

### π₀ 系列登场
> **π₀: A Vision-Language-Action Flow Model** — Physical Intelligence, 2024.10
>
> [arXiv:2410.24164](https://arxiv.org/abs/2410.24164)

**VLA 工程化的里程碑**。3.3B 参数，核心创新：VLM backbone + Flow Matching 动作专家网络。不用自回归生成离散 token，而是用流匹配生成连续动作。一套框架控制 7 种不同机械臂。开源版本 openpi 于 2025.02 发布。
> **FAST 动作分词器** — Pertsch et al. (Stanford/PI), 2025.01
>
> [arXiv:2501.09747](https://arxiv.org/abs/2501.09747)

为 π₀ 设计的动作 tokenizer，将连续动作编码为离散 token 序列，兼容自回归生成。解决了"连续动作 vs 离散 token"的架构选择难题。

### 世界模型的大模型化
> **Genie** — Bruce et al. (Google DeepMind), 2024.02
>
> [arXiv:2402.15391](https://arxiv.org/abs/2402.15391)

11B 参数的交互式世界模型，从互联网视频中学习，可以根据动作输入生成新的环境帧。证明了世界模型可以 scale up。
> **3D-VLA** — Zhen et al. (UMass), 2024.03
>
> ICML 2024 | [arXiv:2403.09631](https://arxiv.org/abs/2403.09631)

首次将 3D 视觉表示引入 VLA + 世界模型框架。用 3D 感知增强空间推理，在需要精确空间理解的操作任务上大幅领先 2D 方案。
> **DayDreamer** — Wu et al., 2024
>
> [arXiv:2206.01221](https://arxiv.org/abs/2206.01221)

从离线数据训练世界模型，让真实机器人在数小时内学会行走。证明了世界模型在真实机器人部署上的可行性——不只是在游戏里玩。

### 其他重要工作
> **RDT-1B** — 清华, 2024
>
> 扩散式动作头 + 双臂操作，1B 参数。
>
> **GR-2** — ByteDance, 2024
>
> 基于网络规模的生成性视频预训练，使 VLA 在没有机器人标签的情况下也能泛化。

---

## 第四阶段：融合与收敛（2025-2026）——从对立到统一

### VLA 的进化
> **π₀.5** — Physical Intelligence, 2025
>
> 在 π₀ 基础上引入预训练，动作受指令和预测子任务指令双重控制。
>
> **π₀.6 + RECAP** — Physical Intelligence, 2025
>
> [physicalintelligence.company/blog/getting-better-with-experience](https://physicalintelligence.company/blog/getting-better-with-experience)

**2025 年最重要的进展之一**。引入 RECAP 机制进行离线/在线强化学习，用价值函数（Value Function）评估动作好坏。本质上给 VLA 加了"预测未来好坏"的能力——这就是世界模型的核心思想在 VLA 框架内的体现。
> **ReconVLA** — AAAI 2026 杰出论文（最佳论文）
>
> [zionchow.github.io/ReconVLA](https://zionchow.github.io/ReconVLA/)

通过重建式学习隐式对齐视觉感知与动作执行。解决了 VLA 注意力分散问题，精细操作显著提升。
> **VLANeXt: Recipes for Building Strong VLA Models** — 2025
>
> [arXiv:2602.18532](https://arxiv.org/abs/2602.18532)

VLA 领域的"best practices"指南。统一框架解析 VLA 设计空间，从基础组件、感知核心、动作建模三个维度提炼 12 项关键发现。

### 世界模型的成熟
> **DreamerV4** — Hafner et al., Nature 2025

Dreamer 系列的巅峰，跨 150+ 复杂任务超过大量专门算法。发表在 Nature，标志世界模型获得学术界最高认可。
> **NVIDIA Cosmos** — NVIDIA, 2025
>
> 大规模物理世界模型，为机器人和自动驾驶提供"物理引擎级"的世界预测。
>
> **GR00T N1 / N1.6** — NVIDIA, 2025
>
> 首个为人形机器人设计的双系统 VLA：系统 1 用扩散模型做 10ms 低延迟动作控制，系统 2 用 VLM 做高层规划。配合 COMPASS 导航 + SLAM 形成 sim-to-real 闭环。

### 融合路线的代表作
> **Goal-VLA** — NUS 邵林团队, ICRA 2026
>
> [arXiv:2506.23919](https://arxiv.org/abs/2506.23919)

用生成式 VLM 作为以物体为中心的世界模型，通过"合成-反思"机制生成目标图像并转换为 3D 位姿。VLA 框架 + 世界模型推理的典型融合。
> **UniVLA** — 2025-2026
>
> 统一理解、生成和动作。在后训练阶段整合世界模型范式，从视频中捕捉因果动态，显著增强长期任务和 OOD 任务性能。
>
> **InternVLA-A1** — 上海 AI 实验室, 2026.01
>
> 统一理解、生成和动作，弥补 VLA 缺乏物理世界动态推断能力的短板。
>
> **VLAW** — 2025-2026
>
> VLA 策略与动作条件世界模型的协同迭代优化框架。
>
> **CaP-X (Code-as-Policy X)** — NVIDIA, 2026.04
>
> 让 LLM 生成 Python 代码控制机器人，代码本身就是可解释的"世界理解"。跨机械臂、人形、四足三种形态验证。
>
> **World Action Models Are Zero-shot Policies** — Jim Fan (NVIDIA), 2026
>
> 世界模型直接作为零样本策略，不需要额外的策略网络。

---

## 技术路线对比总览

- **维度**: 代表作 | **VLA 端到端**: RT-2, OpenVLA, pi0 | **世界模型**: Dreamer, UniSim, Cosmos | **融合架构**: Goal-VLA, UniVLA, VLAW
- **维度**: 核心思路 | **VLA 端到端**: 感知到动作直出 | **世界模型**: 先预测后决策 | **融合架构**: 世界模型规划 + VLA 执行
- **维度**: 优势 | **VLA 端到端**: 简单、快速、数据驱动 | **世界模型**: 可解释、零样本、安全 | **融合架构**: 兼顾速度与推理
- **维度**: 劣势 | **VLA 端到端**: 黑盒、泛化靠背、数据饥渴 | **世界模型**: 慢、模型难训准、工程复杂 | **融合架构**: 架构复杂、调参难
- **维度**: 推理延迟 | **VLA 端到端**: 低（直接输出） | **世界模型**: 高（需要模拟） | **融合架构**: 中（分层处理）
- **维度**: 数据需求 | **VLA 端到端**: 大量机器人演示 | **世界模型**: 可用视频/仿真数据 | **融合架构**: 混合数据

---

## 趋势判断：2026 年的共识

1. **纯端到端 VLA 的天花板已现**：泛化差、不可解释、数据需求大
1. **纯世界模型太重太慢**：推理延迟高、真实世界建模精度不够
1. **混合架构是大概率赢家**：世界模型做高层规划 + VLA 做低层快速执行
1. **代码生成路线异军突起**：CaP-X 证明了"生成代码而非动作 token"的可行性
1. **数据闭环是核心壁垒**：pi0.6 的 RECAP 证明了在线学习的价值

正如 Jim Fan 所说："2026 年将是大型世界模型为机器人技术奠定真正基础的元年。"

---

## 必读论文清单（按时间排序）

| 时间 | 论文 | 路线 | 重要性 |
|---|---|---|---|
| 2018 | World Models (Ha) | 世界模型 | 理论奠基 |
| 2020-21 | DreamerV1/V2 | 世界模型 | 方法验证 |
| 2022 | SayCan | LLM+机器人 | 范式开创 |
| 2022 | RT-1 | VLA 前身 | 数据工程 |
| 2023.03 | PaLM-E | VLA | 架构探索 |
| 2023.03 | Diffusion Policy | 动作生成 | 技术突破 |
| 2023.07 | RT-2 | VLA | VLA 诞生 |
| 2023 | DreamerV3 | 世界模型 | 通用验证 |
| 2023 | UniSim | 视频世界模型 | 路线开辟 |
| 2024.02 | Genie | 世界模型 | 规模化 |
| 2024.06 | OpenVLA | VLA | 开源标杆 |
| 2024.10 | pi0 | VLA | 工程化 |
| 2025 | pi0.6 + RECAP | VLA+RL | 在线学习 |
| 2025 | DreamerV4 | 世界模型 | Nature 认可 |
| 2025 | GR00T N1 | 融合 | 人形机器人 |
| 2026.01 | ReconVLA | VLA | AAAI 最佳 |
| 2026 | Goal-VLA | 融合 | ICRA 2026 |
| 2026.04 | CaP-X | 代码生成 | 新范式 |
