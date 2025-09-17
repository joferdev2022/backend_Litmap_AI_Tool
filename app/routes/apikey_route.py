from fastapi import APIRouter
import requests




from app.services.apikey_service import set_api_key, ApiKeyRequest
router = APIRouter()


@router.post("/apikey", tags=["API Key"])
async def api_key_route(request: ApiKeyRequest):
    apikeyresponse = await set_api_key(request)
    return apikeyresponse
    
