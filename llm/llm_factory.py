import langchain_groq

from utils.config import Settings

class LLMFactory:

    @staticmethod
    def create_llm():

        return langchain_groq.ChatGroq(
            groq_api_key=Settings.GROQ_API_KEY,
            model_name=Settings.MODEL_NAME,
            streaming=True
        )