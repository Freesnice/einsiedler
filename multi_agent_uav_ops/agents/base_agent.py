from __future__ import annotations

from typing import List, Dict

from core.llm import call_llm


class BaseAgent:
    role: str = "通用Agent"

    def system_prompt(self) -> str:
        return f"你是{self.role}，输出要专业、清晰、可执行。"

    def run(self, user_prompt: str, temperature: float = 0.7) -> str:
        messages: List[Dict[str, str]] = [
            {"role": "system", "content": self.system_prompt()},
            {"role": "user", "content": user_prompt},
        ]
        return call_llm(messages, temperature=temperature)
