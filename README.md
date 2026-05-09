# AI Reading Notes

我把近期公开可分享的论文阅读、技术拆解和学习笔记整理在这里。内容以中文为主，重点放在 Agent、RAG、世界模型、VLA 与模型工程化。

## 精选阅读

- [OpenViking 学习与上手指南](docs/OpenViking%20%E5%AD%A6%E4%B9%A0%E4%B8%8E%E4%B8%8A%E6%89%8B%E6%8C%87%E5%8D%97.md)
  把 OpenViking 拆成上下文数据库、长期记忆与 Agent 工程化三条主线。
- [DeepSeek-OCR 与 DeepSeek-OCR 2 报告](docs/DeepSeek-OCR%20%E4%B8%8E%20DeepSeek-OCR%202%20%E6%8A%A5%E5%91%8A.md)
  从上下文光学压缩到视觉因果流，梳理 DeepSeek-OCR 两代架构差异。
- [When to use Graphs in RAG](docs/When%20to%20use%20Graphs%20in%20RAG-%20A%20Comprehensive%20Evaluation.md)
  围绕 GraphRAG 适用边界做实证拆解，不把图检索神化。
- [VLA 与世界模型：具身智能两大路线的演进与融合](docs/VLA%20%E4%B8%8E%E4%B8%96%E7%95%8C%E6%A8%A1%E5%9E%8B%EF%BC%9A%E5%85%B7%E8%BA%AB%E6%99%BA%E8%83%BD%E4%B8%A4%E5%A4%A7%E8%B7%AF%E7%BA%BF%E7%9A%84%E6%BC%94%E8%BF%9B%E4%B8%8E%E8%9E%8D%E5%90%88.md)
  按时间线梳理 VLA 与世界模型两条路线的关键论文和分歧。

## 按主题浏览

### Agent / RAG

- [OpenViking 学习与上手指南](docs/OpenViking%20%E5%AD%A6%E4%B9%A0%E4%B8%8E%E4%B8%8A%E6%89%8B%E6%8C%87%E5%8D%97.md)：把 OpenViking 拆成上下文数据库、长期记忆与 Agent 工程化三条主线。
- [When to use Graphs in RAG](docs/When%20to%20use%20Graphs%20in%20RAG-%20A%20Comprehensive%20Evaluation.md)：围绕 GraphRAG 适用边界做实证拆解，不把图检索神化。

### World Model / VLA

- [VLA 与世界模型：具身智能两大路线的演进与融合](docs/VLA%20%E4%B8%8E%E4%B8%96%E7%95%8C%E6%A8%A1%E5%9E%8B%EF%BC%9A%E5%85%B7%E8%BA%AB%E6%99%BA%E8%83%BD%E4%B8%A4%E5%A4%A7%E8%B7%AF%E7%BA%BF%E7%9A%84%E6%BC%94%E8%BF%9B%E4%B8%8E%E8%9E%8D%E5%90%88.md)：按时间线梳理 VLA 与世界模型两条路线的关键论文和分歧。
- [Goal-VLA](docs/Goal-VLA-%20Image-Generative%20VLMs%20as%20Object-Centric%20World%20Models%20Empowering%20Zero-shot%20Robot%20Manipulation.md)：把 Goal-VLA 看成机器人世界模型，而不是另一篇普通 VLA 综述。
- [DreamerV1](docs/DreamerV1.md)：DreamerV1 精读，重点放在 latent imagination 和 model-based RL 的范式变化。

### LLM / Vision

- [DeepSeek-OCR 与 DeepSeek-OCR 2 报告](docs/DeepSeek-OCR%20%E4%B8%8E%20DeepSeek-OCR%202%20%E6%8A%A5%E5%91%8A.md)：从上下文光学压缩到视觉因果流，梳理 DeepSeek-OCR 两代架构差异。

## 最近更新

- 2026-05-08 · [OpenViking 学习与上手指南](docs/OpenViking%20%E5%AD%A6%E4%B9%A0%E4%B8%8E%E4%B8%8A%E6%89%8B%E6%8C%87%E5%8D%97.md)
- 2026-05-08 · [DeepSeek-OCR 与 DeepSeek-OCR 2 报告](docs/DeepSeek-OCR%20%E4%B8%8E%20DeepSeek-OCR%202%20%E6%8A%A5%E5%91%8A.md)
- 2026-05-08 · [When to use Graphs in RAG](docs/When%20to%20use%20Graphs%20in%20RAG-%20A%20Comprehensive%20Evaluation.md)
- 2026-05-08 · [VLA 与世界模型：具身智能两大路线的演进与融合](docs/VLA%20%E4%B8%8E%E4%B8%96%E7%95%8C%E6%A8%A1%E5%9E%8B%EF%BC%9A%E5%85%B7%E8%BA%AB%E6%99%BA%E8%83%BD%E4%B8%A4%E5%A4%A7%E8%B7%AF%E7%BA%BF%E7%9A%84%E6%BC%94%E8%BF%9B%E4%B8%8E%E8%9E%8D%E5%90%88.md)
- 2026-05-08 · [Goal-VLA](docs/Goal-VLA-%20Image-Generative%20VLMs%20as%20Object-Centric%20World%20Models%20Empowering%20Zero-shot%20Robot%20Manipulation.md)
- 2026-05-08 · [DreamerV1](docs/DreamerV1.md)

## 说明

- 这个仓库只放经过筛选的公开学习笔记，不同步本地全部原始记录。
- 笔记以“带读 / 拆解 / 时间线梳理”为主，保留个人理解，不追求论文逐段翻译。
- 图片资源只保留公开文章实际引用到的部分，避免无关素材进入仓库。
- 后续如果某篇内容扩写成系统文章，会继续在这个仓库迭代。
