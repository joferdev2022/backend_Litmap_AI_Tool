from bson.json_util import dumps


from app.db.mongo.db import library
from config import settings





async def get_result():
    
    library_data = library.find({}, {"_id": 0})
    return library_data