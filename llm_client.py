"""
PromptForge LLM 客户端
支持 DeepSeek API，无 API Key 时使用预置模板生成
"""
import os
import requests


class LLMClient:
    """LLM 客户端 - 支持 DeepSeek API + 演示模式"""

    def __init__(self):
        self.api_key = None
        self.api_url = "https://api.deepseek.com/v1/chat/completions"

    def set_api_key(self, key):
        self.api_key = key

    def _call_api(self, prompt, model="deepseek-chat", temperature=0.3, max_tokens=2000):
        """调用 DeepSeek API"""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": "你是一位资深产品经理，擅长撰写PRD、竞品分析、用户研究等PM工作文档。输出条理清晰、专业规范。"},
                {"role": "user", "content": prompt}
            ],
            "temperature": temperature,
            "max_tokens": max_tokens
        }
        try:
            resp = requests.post(self.api_url, headers=headers, json=payload, timeout=60)
            resp.raise_for_status()
            return resp.json()["choices"][0]["message"]["content"]
        except Exception as e:
            return f"⚠️ API 调用失败：{str(e)}"

    def generate_prd(self, name, desc, modules, style):
        """生成 PRD"""
        module_str = "\n".join([f"- {m}" for m in modules])
        prompt = f"""请为以下产品生成PRD文档：

产品名称：{name}
需求描述：{desc}

需要包含以下模块：
{module_str}

详细程度：{style}

请按Markdown格式输出，条理清晰。"""

        if self.api_key:
            return self._call_api(prompt, max_tokens=3000)
        else:
            return self._demo_prd(name, desc, modules, style)

    def _demo_prd(self, name, desc, modules, style):
        """演示模式 PRD"""
        prd = f"# {name or '产品'} - PRD 文档\n\n"
        prd += f"> 详细程度：{style} | 生成时间：演示模式\n\n---\n\n"

        if "产品背景与目标" in modules:
            prd += "## 1. 产品背景与目标\n\n"
            prd += f"### 背景\n{desc}\n\n"
            prd += "### 目标\n- 解决目标用户在上述场景中的核心痛点\n- 提供智能化、自动化的解决方案\n- 降低用户使用门槛，提升效率\n\n"

        if "用户画像与场景" in modules:
            prd += "## 2. 用户画像与使用场景\n\n"
            prd += "### 核心用户画像\n- **角色**：企业知识管理员\n- **特征**：非技术背景，需要管理大量文档\n- **痛点**：传统检索方式效率低，无法快速找到信息\n\n"
            prd += "### 使用场景\n1. 新员工入职培训问答\n2. 内部制度文档查询\n3. 产品技术文档检索\n\n"

        if "功能需求清单" in modules:
            prd += "## 3. 功能需求清单\n\n"
            prd += "| 优先级 | 功能模块 | 功能描述 | 验收标准 |\n|---|---|---|---|\n"
            prd += "| P0 | 文档上传与管理 | 支持 txt/md/pdf 上传，自动切片 | 上传成功后30s内完成索引 |\n"
            prd += "| P0 | 智能问答 | 基于知识库的语义检索问答 | 准确率 ≥ 80% |\n"
            prd += "| P0 | 引用溯源 | 回答标注来源文档 | 100% 回答有引用 |\n"
            prd += "| P1 | 多轮对话 | 支持上下文追问 | 3轮内指代消解准确率 ≥ 70% |\n"
            prd += "| P1 | 知识库管理 | 文档列表/删除/更新 | 操作响应 < 1s |\n"
            prd += "| P2 | 数据统计 | 问答量/准确率/热门问题 | 每日自动统计 |\n\n"

        if "交互流程" in modules:
            prd += "## 4. 核心交互流程\n\n"
            prd += "```\n用户输入问题 → 意图识别 → 知识库检索 → 上下文组装 → LLM生成 → 引用标注 → 返回用户\n```\n\n"

        if "数据埋点" in modules:
            prd += "## 5. 数据埋点方案\n\n"
            prd += "| 事件名 | 触发时机 | 核心参数 |\n|---|---|---|\n"
            prd += "| question_submit | 用户提交问题 | question_text, timestamp |\n"
            prd += "| answer_display | 回答展示完成 | answer_text, response_time, has_reference |\n"
            prd += "| reference_click | 用户点击引用 | reference_id, source_doc |\n"
            prd += "| feedback_submit | 用户提交反馈 | feedback_type(thumbs_up/down) |\n\n"

        if "上线标准" in modules:
            prd += "## 6. 上线标准与验收条件\n\n"
            prd += "- [ ] 核心功能（文档上传/智能问答/引用溯源）全部通过测试\n"
            prd += "- [ ] 问答准确率 ≥ 80%（基于100条测试集）\n"
            prd += "- [ ] 平均响应时间 < 5s\n"
            prd += "- [ ] 并发支持 ≥ 50 用户\n"
            prd += "- [ ] 完成3轮Badcase迭代优化\n\n"

        prd += "---\n💡 设置 DeepSeek API Key 可获得 AI 智能生成的 PRD。"
        return prd

    def generate_competitor_analysis(self, competitors, dims):
        """生成竞品分析"""
        comp_str = "、".join(competitors)
        dim_str = "、".join(dims)
        prompt = f"请对以下竞品进行对比分析：{comp_str}\n分析维度：{dim_str}\n输出竞品对比矩阵和差异化机会点。"

        if self.api_key:
            return self._call_api(prompt, max_tokens=2000)
        else:
            return self._demo_competitor_analysis(competitors, dims)

    def _demo_competitor_analysis(self, competitors, dims):
        """演示模式竞品分析"""
        result = f"## 竞品分析报告\n\n### 分析对象：{' vs '.join(competitors)}\n\n"

        result += "### 对比矩阵\n\n| 维度 |"
        for c in competitors:
            result += f" {c} |"
        result += "\n|---|"
        for _ in competitors:
            result += "---|"
        result += "\n"

        dim_data = {
            "核心功能": "智能问答/知识库/Agent编排",
            "用户体验": "界面友好/上手难度/响应速度",
            "定价策略": "开源免费/企业版/按量付费",
            "目标用户": "企业/开发者/个人用户",
            "技术架构": "RAG/向量检索/LLM集成",
            "优劣势": "优势:xxx / 劣势:xxx"
        }

        for dim in dims:
            result += f"| {dim} |"
            for c in competitors:
                result += f" {dim_data.get(dim, '-')} |"
            result += "\n"

        result += "\n### 差异化机会点\n\n"
        result += "1. 市场空白：当前竞品均未覆盖xxx场景\n"
        result += "2. 体验差异化：可从xxx切入，提供差异化体验\n"
        result += "3. 定价机会：可采用xxx定价策略吸引用户\n\n"
        result += "💡 设置 DeepSeek API Key 可获得 AI 智能生成的竞品分析。"
        return result

    def generate_interview_outline(self, topic, target, depth):
        """生成访谈提纲"""
        num = 10 if "标准" in depth else (5 if "轻量" in depth else 15)
        prompt = f"研究主题：{topic}\n目标用户：{target}\n请生成{num}个深度访谈问题，包含开场/核心/追问/收尾环节。"

        if self.api_key:
            return self._call_api(prompt)
        else:
            result = f"## 深度访谈提纲\n\n**研究主题**：{topic}\n**目标用户**：{target}\n**访谈深度**：{depth}\n\n---\n\n"
            result += "### 一、破冰与背景（2问）\n\n"
            result += "1. 请简单介绍一下您的工作角色和日常职责？\n"
            result += "2. 您在日常工作中遇到过哪些与" + topic + "相关的挑战？\n\n"
            result += "### 二、核心问题深挖\n\n"
            for i in range(3, num - 2):
                result += f"{i}. 在您使用相关产品时，最困扰的问题是什么？为什么？\n\n"
            result += f"### 三、追问与场景还原\n\n{num-2}. 能否描述一个最近发生的具体场景？当时您是怎么处理的？\n"
            result += f"{num-1}. 如果有一个理想的产品，您希望它能帮您解决什么？\n\n"
            result += "### 四、收尾\n\n"
            result += f"{num}. 除了我们讨论的内容，您还有什么想补充的吗？\n\n"
            result += "💡 设置 API Key 可获得 AI 智能生成的访谈提纲。"
            return result

    def generate_survey(self, topic, goal, num):
        """生成问卷"""
        prompt = f"调研主题：{topic}\n调研目标：{goal}\n请生成{num}道问卷题目，包含单选/多选/量表/开放题。"

        if self.api_key:
            return self._call_api(prompt)
        else:
            result = f"## 调研问卷\n\n**主题**：{topic}\n**目标**：{goal}\n**题数**：{num}\n\n---\n\n"
            result += "### 第一部分：基本信息\n\n"
            result += "1. 您的年龄段是？\n   ○ 18-25  ○ 26-30  ○ 31-35  ○ 35+\n\n"
            result += "2. 您的职业是？\n   ○ 学生  ○ 产品经理  ○ 开发者  ○ 其他\n\n"
            result += "### 第二部分：核心调研\n\n"
            result += f"3. 您对「{topic}」的了解程度？\n   1(完全不了解) — 5(非常了解)\n\n"
            for i in range(4, num + 1):
                result += f"{i}. [调研问题{i-3}] 您在{topic}方面遇到过哪些问题？\n   ○ 选项A  ○ 选项B  ○ 选项C  ○ 其他___\n\n"
            result += "### 第三部分：开放反馈\n\n"
            result += f"{num}. 您对{topic}有什么其他建议或想法？\n   [开放填空]\n\n"
            result += "💡 设置 API Key 可获得 AI 智能生成的问卷。"
            return result

    def generate_personas(self, field, count):
        """生成用户画像"""
        prompt = f"产品领域：{field}\n请生成{count}个典型用户画像，包含基本信息/行为特征/痛点/需求/场景。"

        if self.api_key:
            return self._call_api(prompt)
        else:
            result = f"## 用户画像\n\n**产品领域**：{field}\n**画像数量**：{count}\n\n---\n\n"
            for i in range(1, count + 1):
                result += f"### 画像 {i}：用户类型{i}\n\n"
                result += f"- **姓名**：典型用户{i}\n"
                result += f"- **角色**：{field}相关角色\n"
                result += f"- **年龄**：25-35\n"
                result += f"- **行为特征**：每天使用相关工具2-3小时\n"
                result += f"- **核心痛点**：效率低、操作复杂、缺乏智能化\n"
                result += f"- **核心需求**：希望有工具能自动化处理重复工作\n"
                result += f"- **典型场景**：日常工作中的{field}相关任务\n\n"
            result += "💡 设置 API Key 可获得 AI 智能生成的用户画像。"
            return result

    def test_prompt(self, prompt, model, temperature):
        """多模型对比测试"""
        model_map = {
            "DeepSeek-Chat": "deepseek-chat",
            "DeepSeek-Coder": "deepseek-coder",
            "GPT-4o": "gpt-4o",
            "Claude-3.5": "claude-3-5-sonnet",
            "Qwen-Max": "qwen-max"
        }
        actual_model = model_map.get(model, "deepseek-chat")
        result = self._call_api(prompt, model=actual_model, temperature=temperature)
        return result
