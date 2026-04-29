from __future__ import annotations

from agents.base_agent import BaseAgent
from core.rag import retrieve


class KnowledgeAgent(BaseAgent):
    role = "无人机行业知识分析师"

    def run(self, query: str, temperature: float = 0.2) -> str:
        context = retrieve(query, top_k=4)
        context_text = "\n".join(f"- {item}" for item in context) if context else "- 无匹配知识"
        prompt = f"""请根据知识库和用户需求进行场景分析，并提取关键参数。

【知识库】
{context_text}

【用户需求】
{query}

请输出：
1. 场景判断
2. 关键参数
3. 风险点
4. 建议的下一步沟通问题
"""
        return super().run(prompt, temperature=temperature)
