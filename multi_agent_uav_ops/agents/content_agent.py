from __future__ import annotations

from agents.base_agent import BaseAgent


class ContentAgent(BaseAgent):
    role = "无人机运营内容策划师"

    def run(self, scene_text: str, temperature: float = 0.7) -> str:
        prompt = f"""根据以下场景分析，生成适合业务使用的内容资产。

【场景分析】
{scene_text}

请输出：
1. 短视频脚本（3-5镜头）
2. 朋友圈文案（2版）
3. 社群话术（1版）
4. 标题建议（5个）
"""
        return super().run(prompt, temperature=temperature)
