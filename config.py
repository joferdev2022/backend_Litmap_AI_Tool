import os
from dotenv import load_dotenv
from pathlib import Path

env_path = Path('.') / '.env'
load_dotenv(dotenv_path=env_path)

class Settings:
    PROJECT_NAME: str = "IA TESIS TOOL"
    PROJECT_VERSION:str = "1.0"
    
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
    MODEL_NAME:str = os.getenv('MODEL_NAME') or ""
  
    PINECONE_API_KEY = os.getenv('PINECONE_API_KEY')
    PINECONE_ENVIRONMENT = os.getenv('PINECONE_ENVIRONMENT')
    PINECONE_INDEX_NAME = os.getenv('PINECONE_INDEX_NAME') or ""
    
    MONGO_INITDB_ROOT_USERNAME = os.getenv('MONGO_INITDB_ROOT_USERNAME')
    MONGO_INITDB_ROOT_PASSWORD = os.getenv('MONGO_INITDB_ROOT_PASSWORD')
    MONGO_INITDB_DATABASE = os.getenv('MONGO_INITDB_DATABASE')
    MONGO_CLUSTER_NAME=os.getenv('MONGO_CLUSTER_NAME')
    DATABASE_URL = os.getenv('DATABASE_URL')

settings = Settings()