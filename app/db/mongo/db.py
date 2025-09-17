from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi

from config import settings

MONGO_INITDB_ROOT_USERNAME = settings.MONGO_INITDB_ROOT_USERNAME
MONGO_INITDB_ROOT_PASSWORD = settings.MONGO_INITDB_ROOT_PASSWORD
MONGO_CLUSTER_NAME = settings.MONGO_CLUSTER_NAME 

uri = f"mongodb+srv://{MONGO_INITDB_ROOT_USERNAME}:{MONGO_INITDB_ROOT_PASSWORD}@{MONGO_CLUSTER_NAME}.mongodb.net/?retryWrites=true&w=majority"

client = MongoClient(uri, server_api=ServerApi('1'))

try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
    db = client.tesistool

    # Items = db["usuarios"]
    # library = db["ibarra25"]
    # library = db["silva25"]
    # library = db["castillo26"]
    library = db["newlibrary"]
    configuser = db["configuser"]
    # library = db["villegamifi"]
    # library = db["villedeep"]
    
    # library = db["pando15titulos"]
    
    
    # library = db["library"]
    # categories = db["categories"]
    
except Exception as e:
    print(e)