from fastapi import APIRouter,  UploadFile, File
import os
import shutil
import requests

from app.services.sheet_service import create_sheet
from app.services.result_service import get_result
router = APIRouter()



@router.post("/upload-pdfs", tags=["upload pdfs"])
async def upload_pdfs(files: list[UploadFile] = File(...)):
    print("ingreso al upload")
    user_home = os.path.expanduser("~")
    upload_folder = os.path.join(user_home, "Desktop", "litmap_docs", "uploaded_pdfs")

    os.makedirs(upload_folder, exist_ok=True)
    
    # Eliminar todos los archivos existentes en la carpeta
    for existing_file in os.listdir(upload_folder):
        file_path = os.path.join(upload_folder, existing_file)
        if os.path.isfile(file_path):
            os.remove(file_path)
    
    
    for file in files:
        file_path = os.path.join(upload_folder, file.filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    
    return {"status": "success", "message": f"Se han subido {len(files)} archivos correctamente."}



@router.post("/upload-xlsx", tags=["upload excel"])
async def upload_excel(file: UploadFile = File(...)):
    print("ingreso al upload de excel")
    user_home = os.path.expanduser("~")
    upload_folder = os.path.join(user_home, "Desktop", "litmap_docs", "uploaded_excel")

    os.makedirs(upload_folder, exist_ok=True)
    
    # Eliminar todos los archivos existentes en la carpeta
    for existing_file in os.listdir(upload_folder):
        file_path = os.path.join(upload_folder, existing_file)
        if os.path.isfile(file_path):
            os.remove(file_path)
    
    
    file_path = os.path.join(upload_folder, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    print(f"Archivo Excel guardado en: {file_path}")
    return {"status": "success", "file_path": file_path}