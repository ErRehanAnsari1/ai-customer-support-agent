from app.agents.llm import GeminiLLM

from app.rag.retriever import (
    Retriever
)


class SupportAgent:

    @staticmethod
    def generate_response(
        message: str,
        conversation_history: str
    ):

        context = (
            Retriever.search(
                message
            )
        )

        prompt = f"""
You are an AI customer support assistant.

Context:
{context}

Conversation History:
{conversation_history}

Latest User Message:
{message}

Answer professionally.

Use the context to answer.

If the context does not contain
the answer, provide a helpful
customer support response.
"""

        return (
            GeminiLLM.generate_response(
                prompt
            )
        )