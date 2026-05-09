from pathlib import Path
from urllib.parse import quote


NOTES = [
    {
        "title": "OpenViking 学习与上手指南",
        "file": "OpenViking 学习与上手指南.md",
        "blurb": "把 OpenViking 拆成上下文数据库、长期记忆与 Agent 工程化三条主线。",
        "topic": "Agent / RAG",
        "updated": "2026-05-08",
    },
    {
        "title": "DeepSeek-OCR 与 DeepSeek-OCR 2 报告",
        "file": "DeepSeek-OCR 与 DeepSeek-OCR 2 报告.md",
        "blurb": "从上下文光学压缩到视觉因果流，梳理 DeepSeek-OCR 两代架构差异。",
        "topic": "LLM / Vision",
        "updated": "2026-05-08",
    },
    {
        "title": "When to use Graphs in RAG",
        "file": "When to use Graphs in RAG- A Comprehensive Evaluation.md",
        "blurb": "围绕 GraphRAG 适用边界做实证拆解，不把图检索神化。",
        "topic": "Agent / RAG",
        "updated": "2026-05-08",
    },
    {
        "title": "VLA 与世界模型：具身智能两大路线的演进与融合",
        "file": "VLA 与世界模型：具身智能两大路线的演进与融合.md",
        "blurb": "按时间线梳理 VLA 与世界模型两条路线的关键论文和分歧。",
        "topic": "World Model / VLA",
        "updated": "2026-05-08",
    },
    {
        "title": "Goal-VLA",
        "file": "Goal-VLA- Image-Generative VLMs as Object-Centric World Models Empowering Zero-shot Robot Manipulation.md",
        "blurb": "把 Goal-VLA 看成机器人世界模型，而不是另一篇普通 VLA 综述。",
        "topic": "World Model / VLA",
        "updated": "2026-05-08",
    },
    {
        "title": "DreamerV1",
        "file": "DreamerV1.md",
        "blurb": "DreamerV1 精读，重点放在 latent imagination 和 model-based RL 的范式变化。",
        "topic": "World Model / VLA",
        "updated": "2026-05-08",
    },
]

TOPICS = [
    "Agent / RAG",
    "World Model / VLA",
    "LLM / Vision",
    "LLM / Ontology",
]


def doc_link(file_name: str) -> str:
    return f"docs/{quote(file_name)}"


def main():
    featured_lines = []
    for note in NOTES[:4]:
        featured_lines.append(f"- [{note['title']}]({doc_link(note['file'])})")
        featured_lines.append(f"  {note['blurb']}")

    topic_lines = []
    for topic in TOPICS:
        matches = [note for note in NOTES if note["topic"] == topic]
        if not matches:
            continue
        topic_lines.append(f"### {topic}")
        topic_lines.append("")
        for note in matches:
            topic_lines.append(f"- [{note['title']}]({doc_link(note['file'])})：{note['blurb']}")
        topic_lines.append("")

    recent_lines = [
        f"- {note['updated']} · [{note['title']}]({doc_link(note['file'])})"
        for note in NOTES
    ]

    content = "\n".join(
        [
            "# AI Reading Notes",
            "",
            "我把近期公开可分享的论文阅读、技术拆解和学习笔记整理在这里。内容以中文为主，重点放在 Agent、RAG、世界模型、VLA 与模型工程化。",
            "",
            "## 精选阅读",
            "",
            *featured_lines,
            "",
            "## 按主题浏览",
            "",
            *topic_lines,
            "## 最近更新",
            "",
            *recent_lines,
            "",
            "## 说明",
            "",
            "- 这个仓库只放经过筛选的公开学习笔记，不同步本地全部原始记录。",
            "- 笔记以“带读 / 拆解 / 时间线梳理”为主，保留个人理解，不追求论文逐段翻译。",
            "- 图片资源只保留公开文章实际引用到的部分，避免无关素材进入仓库。",
            "- 后续如果某篇内容扩写成系统文章，会继续在这个仓库迭代。",
            "",
        ]
    )

    Path("README.md").write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
