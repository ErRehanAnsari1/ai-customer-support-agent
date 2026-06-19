import os
from dotenv import load_dotenv

load_dotenv()


class Settings:

    # Database

    DB_USER = os.getenv("DB_USER")
    DB_PASSWORD = os.getenv("DB_PASSWORD")
    DB_HOST = os.getenv("DB_HOST")
    DB_PORT = os.getenv("DB_PORT")
    DB_NAME = os.getenv("DB_NAME")

    # Gemini

    API_KEY = os.getenv("your generated key ")
    GEMINI_MODEL = os.getenv(
        your gemini model 
    )


settings = Settings()