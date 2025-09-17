from fastapi import APIRouter
import requests

from app.services.sheet_service import create_sheet
from app.services.result_service import get_result
router = APIRouter()



@router.get("/sheet", tags=["create sheet"])
async def view_sheet():
    print("ingreso al sheet")
    cursorresponse = await get_result()
    # print(cursorresponse)
    response=[item for item in cursorresponse]
    # print(response)
    # data = response.json()
    # print(data)
    message = await create_sheet(response)
    
    return message