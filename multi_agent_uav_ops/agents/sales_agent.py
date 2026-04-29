from __future__ import annotations

from agents.base_agent import BaseAgent
from core.memory import get_history, save_message


class SalesAgent(BaseAgent):
    role = "无人机销售顾问"

    def run(self, user_id: str, customer_msg: str, temperature: float = 0.5) -> str:
        history = get_history(user_id, limit=6)
        history_text = "\n".join(f"{m['role']}: {m['content']}" for m in history) if history else "无历史对话"
        prompt = f"""你正在与客户进行专业咨询，请保持简洁、可信、可成交。

【历史对话】
{history_text}

【客户消息】
{customer_msg}

请输出：
1. 专业回复
2. 进一步确认的问题
3. 成交引导话术
"""
        reply = super().run(prompt, temperature=temperature)
        save_message(user_id, "user", customer_msg)
        save_message(user_id, "assistant", reply)
        return reply
