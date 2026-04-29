from __future__ import annotations

from pathlib import Path
from typing import List

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from config import KNOWLEDGE_FILE

_docs: List[str] = []
_vectorizer: TfidfVectorizer | None = None
_matrix = None


def load_knowledge() -> None:
    global _docs, _vectorizer, _matrix

    if not KNOWLEDGE_FILE.exists():
        KNOWLEDGE_FILE.parent.mkdir(parents=True, exist_ok=True)
        KNOWLEDGE_FILE.write_text(
            "无人机吊运适用于山区运输。\n"
            "农业无人机用于喷洒农药和播撒肥料。\n"
            "载重、续航、作业半径、地形和风速是关键参数。\n"
            "企业微信可以作为售前咨询和跟进的消息入口。\n",
            encoding="utf-8",
        )

    raw = KNOWLEDGE_FILE.read_text(encoding="utf-8").splitlines()
    _docs = [line.strip() for line in raw if line.strip()]
    if not _docs:
        _docs = ["暂无知识库内容，请补充 data/knowledge.txt"]

    _vectorizer = TfidfVectorizer()
    _matrix = _vectorizer.fit_transform(_docs)


def retrieve(query: str, top_k: int = 3) -> List[str]:
    if _vectorizer is None or _matrix is None or not _docs:
        load_knowledge()

    query_vec = _vectorizer.transform([query])
    scores = cosine_similarity(query_vec, _matrix).flatten()
    best_idx = scores.argsort()[::-1][:top_k]
    return [_docs[i] for i in best_idx if scores[i] > 0][:top_k]
