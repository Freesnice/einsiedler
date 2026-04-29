from __future__ import annotations

from agents.content_agent import ContentAgent
from agents.feedback_agent import FeedbackAgent
from agents.knowledge_agent import KnowledgeAgent
from agents.sales_agent import SalesAgent
from agents.solution_agent import SolutionAgent


class Orchestrator:
    def __init__(self) -> None:
        self.knowledge_agent = KnowledgeAgent()
        self.content_agent = ContentAgent()
        self.sales_agent = SalesAgent()
        self.solution_agent = SolutionAgent()
        self.feedback_agent = FeedbackAgent()

    def run_pipeline(self, user_id: str, query: str) -> dict:
        scene = self.knowledge_agent.run(query)
        content = self.content_agent.run(scene)
        reply = self.sales_agent.run(user_id=user_id, customer_msg=query)
        solution = self.solution_agent.run(query)

        return {
            "scene": scene,
            "content": content,
            "reply": reply,
            "solution": solution,
        }

    def feedback(self, data_text: str) -> str:
        return self.feedback_agent.run(data_text)
