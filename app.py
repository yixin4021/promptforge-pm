"""
PromptForge AI PM 工作台
产品经理专属 AI 工具台：PRD生成 / 竞品分析 / 用户研究 / 多模型对比 / Prompt库
"""
import streamlit as st
import json
import time
from llm_client import LLMClient

# 页面配置
st.set_page_config(
    page_title="PromptForge AI PM 工作台",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 初始化
@st.cache_resource
def get_llm():
    return LLMClient()

llm = get_llm()

# 侧边栏
with st.sidebar:
    st.markdown("## ⚡ PromptForge")
    st.markdown("### AI PM 工作台")
    st.markdown("---")
    st.markdown("### 🔑 API 配置")
    api_key = st.text_input("DeepSeek API Key", type="password", placeholder="sk-... (留空则使用演示模式)")
    if api_key:
        llm.set_api_key(api_key)
        st.success("✅ API Key 已设置")
    else:
        st.info("💡 演示模式：使用预置模板生成")

    st.markdown("---")
    st.markdown("### 📊 工作台统计")
    st.metric("PM 模板", "6 类")
    st.metric("支持模型", "5 个")
    st.metric("Prompt 库", "20+ 条")

    st.markdown("---")
    st.markdown("### 📝 关于")
    st.caption("PromptForge - 产品经理的认知外骨骼\n\n"
               "将重复性 PM 工作交给 AI，聚焦创造性决策")

# 主区域
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📄 PRD 生成",
    "🔍 竞品分析",
    "👥 用户研究",
    "⚖️ 多模型对比",
    "📚 Prompt 库"
])

# ===== Tab 1: PRD 生成 =====
with tab1:
    st.markdown("### 📄 PRD 智能生成")
    st.caption("输入产品需求描述，AI 自动生成结构化 PRD 文档")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("#### 输入需求")
        product_name = st.text_input("产品名称", placeholder="例如：企业智能问答Agent")
        product_desc = st.text_area(
            "需求描述",
            placeholder="描述产品要解决什么问题、目标用户是谁、核心功能有哪些...",
            height=150
        )

        st.markdown("**PRD 模块选择：**")
        modules = st.multiselect(
            "选择要生成的 PRD 模块",
            ["产品背景与目标", "用户画像与场景", "功能需求清单", "交互流程", "数据埋点", "上线标准"],
            default=["产品背景与目标", "用户画像与场景", "功能需求清单"]
        )

        prd_style = st.select_slider(
            "PRD 详细程度",
            options=["精简版", "标准版", "详细版"],
            value="标准版"
        )

        if st.button("🚀 生成 PRD", type="primary"):
            if not product_desc:
                st.warning("请输入需求描述")
            else:
                with st.spinner("正在生成 PRD..."):
                    prd = llm.generate_prd(product_name, product_desc, modules, prd_style)
                st.success("✅ PRD 生成完成！")

    with col2:
        st.markdown("#### PRD 预览")
        if "prd" in dir() and prd:
            st.markdown(prd)
            st.download_button(
                "📥 下载 PRD",
                data=prd,
                file_name=f"{product_name or 'product'}_PRD.md",
                mime="text/markdown"
            )
        else:
            st.info("👈 在左侧输入需求后点击「生成 PRD」")

# ===== Tab 2: 竞品分析 =====
with tab2:
    st.markdown("### 🔍 竞品分析")
    st.caption("结构化竞品对比分析，从功能/体验/商业模式三维度评估")

    col1, col2 = st.columns([1, 2])

    with col1:
        st.markdown("#### 竞品信息")
        num_competitors = st.number_input("竞品数量", 1, 5, 3)
        competitors = []
        for i in range(num_competitors):
            name = st.text_input(f"竞品 {i+1} 名称", key=f"comp_{i}", placeholder=f"竞品{i+1}")
            if name:
                competitors.append(name)

        analysis_dims = st.multiselect(
            "分析维度",
            ["核心功能", "用户体验", "定价策略", "目标用户", "技术架构", "优劣势"],
            default=["核心功能", "用户体验", "优劣势"]
        )

        if st.button("📊 生成分析矩阵", type="primary"):
            if len(competitors) < 2:
                st.warning("请至少输入 2 个竞品")
            else:
                with st.spinner("正在生成竞品分析..."):
                    analysis = llm.generate_competitor_analysis(competitors, analysis_dims)
                st.success("✅ 分析完成！")

    with col2:
        st.markdown("#### 分析结果")
        if "analysis" in dir() and analysis:
            st.markdown(analysis)
        else:
            st.info("👈 在左侧输入竞品信息后点击「生成分析矩阵」")

    # 竞品对比模板展示
    st.divider()
    st.markdown("#### 📋 竞品分析模板参考")
    template_data = {
        "维度": ["核心功能", "用户体验", "定价策略", "目标用户", "技术亮点"],
        "FastGPT": ["可视化工作流/知识库/Agent", "零代码编排，上手快", "开源免费/企业版收费", "企业IT/开发者", "混合检索/RBAC"],
        "Dify": ["应用编排/模型管理", "拖拽式，界面美观", "开源免费/云端付费", "开发者/企业", "多模型支持/API优先"],
        "Coze": ["Bot搭建/插件市场", "对话式，门槛低", "免费", "个人用户/轻量场景", "插件生态/飞书集成"]
    }
    st.dataframe(template_data, use_container_width=True)

# ===== Tab 3: 用户研究 =====
with tab3:
    st.markdown("### 👥 用户研究")
    st.caption("AI 辅助用户研究：访谈提纲生成 / 问卷设计 / 用户画像构建")

    research_type = st.radio("研究类型", ["深度访谈提纲", "问卷设计", "用户画像构建"], horizontal=True)

    if research_type == "深度访谈提纲":
        st.markdown("#### 深度访谈提纲生成")
        col1, col2 = st.columns([1, 2])

        with col1:
            research_topic = st.text_input("研究主题", placeholder="例如：用户对AI客服的接受度")
            target_user = st.text_input("目标用户", placeholder="例如：企业客服负责人")
            interview_depth = st.select_slider("访谈深度", options=["轻量(5问)", "标准(10问)", "深度(15问)"], value="标准(10问)")

            if st.button("📋 生成访谈提纲", type="primary"):
                if research_topic:
                    with st.spinner("正在生成..."):
                        outline = llm.generate_interview_outline(research_topic, target_user, interview_depth)
                    st.success("✅ 生成完成！")

        with col2:
            if "outline" in dir() and outline:
                st.markdown(outline)
            else:
                st.info("👈 填写左侧信息后生成")

    elif research_type == "问卷设计":
        st.markdown("#### 问卷设计")
        col1, col2 = st.columns([1, 2])

        with col1:
            survey_topic = st.text_input("调研主题", placeholder="例如：早睡习惯调研")
            survey_goal = st.text_area("调研目标", placeholder="想通过问卷了解什么？", height=80)
            num_questions = st.slider("问题数量", 5, 20, 10)

            if st.button("📝 生成问卷", type="primary"):
                if survey_topic:
                    with st.spinner("正在生成..."):
                        survey = llm.generate_survey(survey_topic, survey_goal, num_questions)
                    st.success("✅ 生成完成！")

        with col2:
            if "survey" in dir() and survey:
                st.markdown(survey)
            else:
                st.info("👈 填写左侧信息后生成")

    else:  # 用户画像构建
        st.markdown("#### 用户画像构建")
        col1, col2 = st.columns([1, 2])

        with col1:
            product_field = st.text_input("产品领域", placeholder="例如：企业AI问答系统")
            persona_count = st.slider("画像数量", 1, 5, 3)

            if st.button("👤 生成用户画像", type="primary"):
                if product_field:
                    with st.spinner("正在生成..."):
                        personas = llm.generate_personas(product_field, persona_count)
                    st.success("✅ 生成完成！")

        with col2:
            if "personas" in dir() and personas:
                st.markdown(personas)
            else:
                st.info("👈 填写左侧信息后生成")

# ===== Tab 4: 多模型对比 =====
with tab4:
    st.markdown("### ⚖️ 多模型对比测试")
    st.caption("同一 Prompt 输入不同模型，对比输出质量")

    col1, col2 = st.columns([1, 2])

    with col1:
        st.markdown("#### 测试配置")
        test_prompt = st.text_area(
            "测试 Prompt",
            value="你是一个产品经理，请用3句话描述RAG系统的核心价值。",
            height=100
        )

        models = st.multiselect(
            "选择对比模型",
            ["DeepSeek-Chat", "DeepSeek-Coder", "GPT-4o", "Claude-3.5", "Qwen-Max"],
            default=["DeepSeek-Chat"]
        )

        temperature = st.slider("Temperature", 0.0, 1.0, 0.3, 0.1)

        if st.button("🔄 运行对比", type="primary"):
            if not api_key:
                st.warning("请在侧边栏设置 API Key 后使用多模型对比功能")
            elif not models:
                st.warning("请选择至少一个模型")
            else:
                results = {}
                progress = st.progress(0)
                for i, model in enumerate(models):
                    with st.spinner(f"正在调用 {model}..."):
                        results[model] = llm.test_prompt(test_prompt, model, temperature)
                    progress.progress((i + 1) / len(models))
                progress.empty()
                st.success("✅ 对比完成！")

    with col2:
        st.markdown("#### 对比结果")
        if "results" in dir() and results:
            for model, output in results.items():
                with st.expander(f"🤖 {model}", expanded=True):
                    st.markdown(output)
                    st.caption(f"模型: {model} | Temperature: {temperature}")
        else:
            st.info("👈 配置测试后点击「运行对比」")

# ===== Tab 5: Prompt 库 =====
with tab5:
    st.markdown("### 📚 Prompt 模板库")
    st.caption("按 PM 工作场景分类的 Prompt 模板，可复制使用")

    prompt_library = {
        "🎯 Planner 规划类": [
            {
                "name": "需求拆解 Prompt",
                "desc": "将用户需求拆解为功能模块",
                "prompt": """你是一位资深产品经理。请将以下需求拆解为具体的功能模块：

需求：{需求描述}

输出格式：
1. 功能模块名称
   - 子功能1
   - 子功能2
   - 验收标准

2. ...
"""
            },
            {
                "name": "迭代规划 Prompt",
                "desc": "规划产品迭代节奏和优先级",
                "prompt": """作为产品经理，请基于以下需求清单制定迭代计划：

需求清单：{需求列表}

要求：
1. 按 MoSCoW 法则分类（Must/Should/Could/Won't）
2. 规划3个迭代周期
3. 每个迭代标注核心目标
"""
            }
        ],
        "🌊 Storm 发散类": [
            {
                "name": "头脑风暴 Prompt",
                "desc": "针对主题生成多个创意方案",
                "prompt": """请围绕以下主题进行头脑风暴，生成5个创新方案：

主题：{主题}

要求：
- 每个方案包含：核心创意、实现路径、预期效果
- 鼓励跨界思维
- 标注可行性评分（1-5分）
"""
            },
            {
                "name": "场景挖掘 Prompt",
                "desc": "挖掘产品的使用场景",
                "prompt": """请为以下产品挖掘10个用户使用场景：

产品：{产品描述}

要求：
- 覆盖主流场景和边缘场景
- 每个场景包含：用户角色、触发条件、核心动作、预期结果
- 标注场景频率（高频/中频/低频）
"""
            }
        ],
        "🔍 Clear 严谨类": [
            {
                "name": "PRD 生成 Prompt",
                "desc": "生成结构化 PRD 文档",
                "prompt": """你是一位资深产品经理。请基于以下信息生成PRD文档：

产品名称：{产品名称}
需求描述：{需求描述}

PRD结构：
1. 产品背景与目标
2. 用户画像与使用场景
3. 功能需求清单（含优先级P0/P1/P2）
4. 核心交互流程
5. 数据埋点方案
6. 上线标准与验收条件

要求：条理清晰，每条需求可执行、可验证。
"""
            },
            {
                "name": "竞品分析 Prompt",
                "desc": "结构化竞品对比分析",
                "prompt": """请对以下竞品进行对比分析：

竞品列表：{竞品列表}

分析维度：核心功能 / 用户体验 / 定价策略 / 目标用户 / 优劣势

输出格式：
1. 竞品对比矩阵（表格）
2. 差异化机会点分析
3. 对本产品的启示
"""
            }
        ],
        "✅ Checker 验证类": [
            {
                "name": "需求验证 Prompt",
                "desc": "验证需求合理性和优先级",
                "prompt": """请验证以下需求的合理性和优先级：

需求：{需求描述}

验证维度：
1. 用户价值：解决的是真痛点还是伪需求？
2. 商业价值：对核心指标的预期影响？
3. 实现成本：开发难度和资源消耗？
4. 优先级建议：P0/P1/P2？

请给出判断依据和建议。
"""
            },
            {
                "name": "Badcase 分析 Prompt",
                "desc": "分析失败案例并输出改进建议",
                "prompt": """请分析以下AI输出的Badcase：

输入：{用户输入}
输出：{AI输出}
期望：{期望输出}

分析：
1. 问题类型分类（格式错误/内容缺失/幻觉/逻辑错误）
2. 根因分析
3. Prompt 改进建议
4. 预期改进效果
"""
            }
        ]
    }

    for category, prompts in prompt_library.items():
        st.markdown(f"#### {category}")
        for p in prompts:
            with st.expander(f"**{p['name']}** - {p['desc']}"):
                st.code(p["prompt"], language="markdown")
                if st.button(f"📋 复制", key=f"copy_{p['name']}"):
                    st.info("已复制到剪贴板（演示模式）")
        st.divider()
