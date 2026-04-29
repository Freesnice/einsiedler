from __future__ import annotations

import json
from pathlib import Path
from typing import List, Dict

from config import MEMORY_FILE


def _ensure_file() -> None:
    MEMORY_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not MEMORY_FILE.exists():
        MEMORY_FILE.write_text("", encoding="utf-8")


def save_message(user_id: str, role: str, content: str) -> None:
    _ensure_file()
    record = {"user_id": user_id, "role": role, "content": content}
    with MEMORY_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def get_history(user_id: str, limit: int = 6) -> List[Dict[str, str]]:
    _ensure_file()
    messages: List[Dict[str, str]] = []
    with MEMORY_FILE.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                item = json.loads(line)
            except json.JSONDecodeError:
                continue
            if item.get("user_id") == user_id:
                messages.append({"role": item.get("role", "user"), "content": item.get("content", "")})
    return messages[-limit:]
