from __future__ import annotations

from agents.base_agent import BaseAgent


class SolutionAgent(BaseAgent):
    role = "无人机解决方案专家"

    def run(self, need: str, temperature: float = 0.4) -> str:
        prompt = f"""根据客户需求输出一个可落地的无人机行业解决方案。

【需求】
{need}

请输出：
1. 推荐设备类型
2. 关键参数
3. 适用场景
4. 报价区间写法（区间即可，不要编造具体品牌价格）
5. 交付建议
"""
        return super().run(prompt, temperature=temperature)
