from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    DATABASE_URL:str
    SECRET_KEY:str
    ALGORITHM:str
    GROQ_API_KEY:str
    REGION:str
    ERGO_MODEL:str
    AWS_BEARER_TOKEN_BEDROCK:str

    class config:
        env_file=".env"

settings=Settings()
