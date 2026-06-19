from google import genai

from app.config import settings


class GeminiLLM:

    @staticmethod
    def generate_response(
        prompt: str
    ):

        client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

        response = client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=prompt
        )

        return response.text