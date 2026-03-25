import os
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


class PromptToAnswerService:
    @staticmethod
    def _build_chain():
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise RuntimeError("GOOGLE_API_KEY is not set. Add it to your .env file.")

        model_name = os.getenv("GOOGLE_MODEL", "gemini-2.5-flash")
        prompt_template = PromptTemplate(
            input_variables=["topic"],
            template="Explain {topic} in simple terms.",
        )
        llm = ChatGoogleGenerativeAI(
            model=model_name,
            temperature=0.7,
            google_api_key=api_key,
        )
        return prompt_template | llm

    @staticmethod
    def prompt_to_answer_gpt(prompt: str) -> str:
        topic = (prompt or "").strip()
        if not topic:
            return "Please enter a prompt."

        try:
            chain = PromptToAnswerService._build_chain()
            response = chain.invoke({"topic": topic})
            if hasattr(response, "content"):
                return response.content
            return str(response)
        except Exception as exc:
            return f"Error generating answer: {exc}"


def prompt_to_answer_gpt(prompt: str) -> str:
    return PromptToAnswerService.prompt_to_answer_gpt(prompt)
