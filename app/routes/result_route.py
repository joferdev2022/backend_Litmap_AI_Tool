from fastapi import APIRouter

from app.services.result_service import get_result

router = APIRouter()



@router.get("/result", tags=["result"])
async def view_results():
    data = await get_result()
    
    return [item for item in data]