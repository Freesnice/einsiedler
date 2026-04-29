from __future__ import annotations

from agents.base_agent import BaseAgent


class FeedbackAgent(BaseAgent):
    role = "数据复盘分析师"

    def run(self, data_text: str, temperature: float = 0.3) -> str:
        prompt = f"""请对以下运营数据做复盘，并给出优化建议。

【数据】
{data_text}

请输出：
1. 问题诊断
2. 优化建议
3. 下周行动清单
"""
        return super().run(prompt, temperature=temperature)
