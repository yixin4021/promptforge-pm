# PromptForge AI PM 工作台

> 产品经理专属 AI 工具台 —— PRD生成 / 竞品分析 / 用户研究 / 多模型对比 / Prompt库

## 核心功能

| 模块 | 功能 | 说明 |
|---|---|---|
| 📄 PRD 生成 | 智能生成结构化 PRD | 输入需求描述，选择模块，一键生成 |
| 🔍 竞品分析 | 竞品对比矩阵 | 多维度对比，输出差异化机会点 |
| 👥 用户研究 | 访谈提纲/问卷/画像 | AI 辅助用户研究全流程 |
| ⚖️ 多模型对比 | 同 Prompt 跨模型测试 | 对比不同 LLM 的输出质量 |
| 📚 Prompt 库 | 分类 Prompt 模板 | Planner/Storm/Clear/Checker 四类 |

## 快速开始

```bash
pip install -r requirements.txt
streamlit run app.py
```

打开浏览器访问 `http://localhost:8501`

## 使用说明

1. （可选）在侧边栏填入 DeepSeek API Key 获取 AI 智能生成
2. 不填 API Key 也可使用 —— 演示模式会使用预置模板生成结构化内容
3. 各模块独立使用，互不依赖

## 技术架构

```
用户输入 → Prompt 模板组装 → DeepSeek API (可选) → 结构化输出 → 用户下载
```

| 模块 | 技术方案 |
|---|---|
| 前端 | Streamlit |
| LLM | DeepSeek API（兼容演示模式）|
| Prompt 管理 | 按场景分类的模板库 |

## 项目结构

```
promptforge-pm/
├── app.py              # 主应用（5个Tab模块）
├── llm_client.py       # LLM 客户端（API + 演示模式）
├── requirements.txt    # Python 依赖
└── README.md
```
