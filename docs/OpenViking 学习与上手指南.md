## 一、OpenViking 是什么

OpenViking 是字节跳动 / 火山引擎开源的一套 **面向 AI Agent 的上下文数据库（Context Database）**。

它关注的不是传统数据库问题，也不只是普通 RAG 检索，而是：

**当一个 AI Agent 长期运行时，如何系统化管理它的记忆、资源、技能和上下文。**

可以把它理解成：
> OpenViking 不是“再来一个向量库”，而是“给 Agent 建一个长期可演化的上下文系统”。

---

## 二、它解决什么问题

在传统 Agent / RAG 架构里，经常会遇到下面这些问题：

### 1. 记忆散

- 用户偏好散落在聊天记录里
- 项目事实散落在文档里
- 经验沉淀散落在 prompt 或临时笔记里

### 2. 检索黑盒

- 为什么召回了这几段内容？
- 为什么没召回真正关键的信息？
- 出问题时很难判断是 embedding、chunk 还是检索策略的问题

### 3. 长上下文成本高

- 对话越长，token 越多
- 每轮都重复带上下文，成本和延迟都在上升

### 4. Agent 难以长期成长

- 只能“记住一时”
- 很难真正积累长期经验
- 也很难按用户 / 项目 / 资源进行组织

OpenViking 的目标，就是把这些问题统一解决。

---

## 三、为什么它不是普通向量库

### 传统向量库 / RAG 的典型流程

通常是：

1. 文本切 chunk
1. 生成 embedding
1. 存入向量库
1. 检索 top-k
1. 把结果拼到 prompt 里

这种方式能工作，但存在明显限制：

- 数据组织结构偏“平”
- 缺少目录层级
- 缺少上下文归属关系
- 长期演进后容易越来越乱

### OpenViking 的不同点

OpenViking 的核心思想是：
> **用类似文件系统的方式管理 Agent 上下文。**

也就是说，它不是简单存一堆向量，而是把记忆、资源、技能组织成一棵可浏览、可检索、可治理的上下文树。

这也是它被称为 **Context Database** 的原因。

---

## 四、OpenViking 的核心理念

### 1. Context Filesystem

OpenViking 用 URI 来组织内容，例如：

- `viking://resources/...`
- `viking://user/...`
- `viking://memory/...`
- `viking://projects/...`
- `viking://skills/...`

你可以把它看成一棵目录树：
```plaintext
viking://
├── user/
│   └── memories/
├── resources/
│   ├── docs/
│   └── repos/
├── projects/
│   └── openclaw/
└── skills/
    └── workflows/
```

这样的好处是：

- 知识有归属
- 检索有范围
- 数据结构清楚
- 更适合长期积累

---

### 2. 统一管理 Memory / Resource / Skill

OpenViking 不只处理“记忆”，而是同时管理三类核心上下文：

### Memory

长期记忆，比如：

- 用户偏好
- 历史决策
- 项目事实
- 任务经验

### Resource

外部资源，比如：

- 本地目录
- 文档站
- GitHub 仓库
- 网页
- PDF / Office 文件

### Skill / Pattern

可复用能力，比如：

- 技能说明
- 工作流模板
- 任务处理模式
- 常用解决方案

这意味着 Agent 的长期能力沉淀，不再只依赖 prompt 和记忆文本，而是可以成为统一上下文系统的一部分。

---

### 3. 分层加载，而不是一次塞满

OpenViking 很强调 **按需加载上下文**。

不是把所有历史内容全部硬塞给模型，而是根据相关性和层级加载：

- **L0**：当前最核心上下文
- **L1**：相关摘要、目录、抽象信息
- **L2**：更详细的原文、扩展上下文

这样做的价值很直接：

- 减少 token 浪费
- 降低回答延迟
- 提高上下文质量
- 更适合长期运行的 Agent

---

## 五、OpenViking 的典型能力

在使用层面，OpenViking 主要有几类典型能力：

### 1. 资源导入

把文档、网页、代码仓库、本地目录等导入上下文系统。

### 2. 语义查找

根据当前问题，在指定 URI 范围内做语义检索。

### 3. 目录浏览

像浏览文件树一样查看上下文结构。

### 4. 会话沉淀

从会话中自动抽取长期有价值的信息，写入长期记忆。

### 5. 摘要与压缩

对检索结果和历史上下文进行抽象，减少上下文冗余。

---

## 六、OpenViking 对 AI Agent 的意义

如果把 Agent 比作一个长期工作的“数字员工”，那么：

- LLM 决定它是否聪明
- Tool 决定它能不能动手
- Prompt 决定它当前在想什么
- **OpenViking 决定它能不能长期积累经验、持续理解你、持续理解项目**

这是它真正有价值的地方。

### 它能让 Agent 具备三种能力

### 1. 长期记忆能力

记住用户偏好、项目背景、历史决策。

### 2. 长期知识组织能力

让文档、资源、仓库、流程说明有统一的组织方式。

### 3. 长期成长能力

任务做多了以后，不只是重复干活，而是能沉淀经验。

---

## 七、它和传统 Memory / RAG 的差别

### 传统 Memory

常见方式是：

- `MEMORY.md`
- 对话摘要
- embedding 检索
- 手工分类

这种方式的优点是简单，但问题也明显：

- 容易乱
- 可扩展性弱
- 难以统一资源与记忆
- 调试和治理成本高

### OpenViking

OpenViking 更像是一层正式的 Context Infrastructure：

- 记忆结构更清晰
- 资源与记忆统一管理
- 更适合项目型 Agent
- 更适合多轮长期协作
- 更容易做日志、监控和调优

所以它不是“增强版记事本”，而更像“Agent 的上下文操作系统”。

---

## 八、OpenViking 需要哪些模型能力

OpenViking 不是纯规则系统，它通常需要两类模型：

### 1. Embedding 模型

主要用于：

- 文本向量化
- 相似度检索
- 语义召回

要求通常包括：

- 中文效果好
- 向量维度明确
- 稳定
- 成本可接受

### 2. LLM / VLM 模型

主要用于：

- 理解会话内容
- 提炼长期记忆
- 压缩上下文
- 生成摘要和抽象层

要求通常包括：

- 指令跟随稳定
- 中文理解能力强
- 长文本处理好
- 输出风格稳定
> 在纯文本场景中，很多时候并不一定真的需要图像能力 VLM，强 LLM 就足够了。

---

## 九、OpenViking 和 OpenClaw 的关系

这部分最值得重点理解。

### 在 OpenClaw 里，OpenViking 扮演什么角色？

在 OpenClaw 官方集成里，OpenViking 不是普通工具，而是：
> **Context Engine（上下文引擎）**

也就是说，它参与的是 Agent 回答前后的上下文流程，而不是只在某个工具调用时才存在。

---

### OpenClaw 中的两个核心动作

### 1. Auto Recall

在模型回答之前：

- 根据当前消息自动检索相关上下文
- 将 relevant memory / resource 注入 prompt

### 2. Auto Capture

在回合结束之后：

- 从本轮对话里提取值得长期保留的信息
- 写回 OpenViking

这两个动作组成了一个闭环：

**检索 → 回答 → 沉淀 → 下次再检索**

这也是 OpenViking 真正产生价值的地方。

---

## 十、OpenClaw 官方接入方式

OpenViking 仓库已经提供了官方 OpenClaw 插件：

- `examples/openclaw-plugin/README.md`

目前推荐的是：
> **Plugin 2.0 / Context-Engine 架构**

这意味着它不是旧式 memory plugin，而是直接挂到 OpenClaw 的 context-engine 槽位上。

优点：

- 结构更清晰
- 和新版本 OpenClaw 更兼容
- 更符合长期上下文管理定位

---

## 十一、Local Mode 和 Remote Mode

### 1. Local Mode

特点：

- OpenClaw 本地自动拉起 OpenViking 服务
- 配置简单
- 适合个人开发和单机实验

适用场景：

- 自己的 Agent
- 本机测试
- 单人长期助手

### 2. Remote Mode

特点：

- OpenViking 独立部署成 HTTP 服务
- 多个 Agent 或多台机器共享
- 适合团队协作

适用场景：

- 多 Agent 协同
- 团队知识共享
- 统一上下文服务

---

## 十二、OpenViking 的典型使用场景

### 场景 1：用户偏好记忆

例如：

- 喜欢简洁回复
- 不喜欢显示 token 消耗
- 喜欢直接执行而不是解释太多

这类偏好非常适合做长期记忆。

### 场景 2：项目知识管理

例如：

- OpenClaw 文档
- 项目仓库
- 内部 SOP
- 部署手册
- 常见问题排障记录

这类信息非常适合作为 resources 导入。

### 场景 3：任务经验沉淀

例如：

- 某个集成怎么接最稳
- 哪类错误曾经踩过坑
- 哪种工作流更适合某类任务

这些内容积累久了，就会形成真正的 Agent 经验层。

### 场景 4：长对话上下文管理

当会话很长时，不需要每轮都把完整聊天记录塞给模型，而是只拉取与当前问题最相关的上下文。

---

## 十三、OpenViking 的价值总结

OpenViking 的价值不只是“检索更强”，更重要的是它把 Agent 的上下文管理从“临时技巧”提升成了“正式基础设施”。

它的核心价值可以总结为五点：

### 1. 结构化

上下文不再是散的，而是按目录和 URI 组织。

### 2. 统一化

Memory、Resource、Skill 可以进入同一个系统。

### 3. 长期化

适合长期运行的 Agent，而不是一次性问答。

### 4. 可观测

更容易看到 Agent 实际加载了什么、为什么这么加载。

### 5. 可调优

可以围绕 recall、capture、token budget、score threshold 做持续优化。

---

## 十四、它的落地难点

虽然思路很强，但实践时通常会遇到几个难点：

### 1. 模型接入

需要 embedding + LLM 两套模型能力。

### 2. 企业网关兼容

企业内部接口往往不是标准 OpenAI 形式，可能涉及：

- 自定义 header
- 私有网关鉴权
- 特殊 URL 结构
- 内网访问限制

### 3. 召回策略调优

需要平衡：

- recall 数量
- 阈值
- token 预算
- 抽象摘要和正文的比例

### 4. 记忆质量控制

不是所有对话都值得记，必须控制噪声，避免记忆库被污染。

---

## 十五、学习 OpenViking 的推荐路径

### 第一阶段：先理解思想

建议先理解三个关键词：

- Context Filesystem
- Long-term Memory
- Resource / Skill Unified Management

### 第二阶段：跑通基础安装

至少做一遍：

- 安装 OpenViking
- 启动服务
- 查看 CLI / 基本命令
- 读一遍官方 OpenClaw plugin 文档

### 第三阶段：接一个真实 Agent

例如接到 OpenClaw 上，观察：

- recall 是怎么发生的
- capture 是怎么工作的
- 回答质量有没有改善

### 第四阶段：做策略调优

重点看：

- recallLimit
- recallScoreThreshold
- targetUri
- autoCapture 开关
- recallTokenBudget

这样学习效率最高。

---

## 十六、一个最实用的类比

如果把 AI Agent 看成一个长期工作的数字员工，那么：

- LLM 是它的大脑
- Tools 是它的手脚
- Prompt 是它当前的注意力
- **OpenViking 是它的长期记忆系统、资料库和工作经验档案系统**

它不负责替代推理，但负责让推理不再每次从零开始。

---

## 十七、什么时候适合引入 OpenViking

特别适合以下场景：

- 长期运行的 AI Agent
- 项目型助手
- 需要长期记住用户偏好的系统
- 需要组织大量文档和资源的场景
- 需要可观测、可优化的上下文层

不那么适合的场景：

- 一次性问答机器人
- 极轻量、完全无长期记忆需求的工具
- 对系统复杂度极度敏感的小工具

---

## 十八、一句话总结
> **OpenViking 的本质，不是给 Agent 再加一个向量库，而是给 Agent 建立一套长期可演化、可检索、可治理的上下文系统。**

如果 LLM 决定 Agent 的“聪明程度”，

那么 OpenViking 决定 Agent 的“长期记忆能力”和“持续成长能力”。

---

## 十九、给落地实践者的建议

如果准备真正上手，建议遵循下面的顺序：

1. 按官方教程先安装起来
1. 用最稳的 embedding + LLM 先跑通
1. 先小范围启用 auto-recall / auto-capture
1. 观察日志、召回结果和回答质量
1. 再逐步扩大到项目知识、用户偏好和长期任务经验

不要一开始就试图让它接管一切。

**先跑通最值钱的部分，再逐步扩展。**

---

## 二十、后续可继续深入的两个方向

如果后续要继续深入，建议重点研究：

### 方向 1：OpenViking × OpenClaw 接入原理

重点理解：

- Context Engine 是怎么工作的
- recall / capture 的执行时机
- prompt 注入链路
- 本地模式与远程模式的差异

### 方向 2：OpenViking 配置与调优

重点理解：

- embedding / llm 配置项
- recallLimit / threshold / tokenBudget
- targetUri 设计
- 项目、用户、资源的 URI 规划

---

## 附：建议作为团队分享时的开场白

如果要对团队介绍 OpenViking，可以用一句话开场：
> 过去我们是在给 Agent 拼 prompt、补记忆、塞向量库；OpenViking 想做的是，把这些零散动作升级成一套正式的上下文基础设施。
