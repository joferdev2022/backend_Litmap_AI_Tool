from fastapi import APIRouter, Request
from pydantic import BaseModel

from app.db.mongo.db import configuser
from config import settings

OPENAI_API_KEY = settings.OPENAI_API_KEY



class ApiKeyRequest(BaseModel):
    apiKey: str

async def set_api_key(request: ApiKeyRequest):
    print(request.apiKey)
    doc = {"apikey": request.apiKey, "user": 1}
    configuser.update_one({"user": 1}, {"$set": doc}, upsert=True)
    print(OPENAI_API_KEY)
    return {"message": "API key guardada en MongoDB"}