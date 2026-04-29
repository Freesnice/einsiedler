from __future__ import annotations

from typing import List, Dict, Any

from openai import OpenAI

from config import settings


def _client() -> OpenAI | None:
    if not settings.openai_api_key:
        return None
    return OpenAI(api_key=settings.openai_api_key)


def call_llm(messages: List[Dict[str, str]], temperature: float = 0.7) -> str:
    """Call OpenAI if configured; otherwise use a deterministic fallback."""
    client = _client()
    if client is None:
        # Local fallback to keep the project runnable without API access.
        user_text = "\n".join(m["content"] for m in messages if m["role"] == "user")
        return (
            "【本地降级模式】\n"
            "已收到需求："
            + user_text[:800]
            + "\n\n"
            "建议：补充客户行业、作业场景、载重、续航、预算和交付周期，"
            "然后再输出更精准的内容、销售话术和方案。"
        )

    resp = client.chat.completions.create(
        model=settings.openai_model,
        messages=messages,
        temperature=temperature,
    )
    return resp.choices[0].message.content or ""
