from fastapi import APIRouter, HTTPException

from app.services.tool_service import get_answers

router = APIRouter()

@router.post("/tool", tags=["tool"])
async def init_tool():
    return "tool start"

@router.get("/tool", tags=["tool"])
async def init_tool():
    try:
        response = await get_answers()
        if response.get("status") == "error":
            raise HTTPException(status_code=500, detail=response.get("message"))
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
