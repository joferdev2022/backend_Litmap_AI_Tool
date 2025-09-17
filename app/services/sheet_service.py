from bson.json_util import dumps
import tempfile
from fastapi.responses import FileResponse
import requests
import pandas as pd
# from spire.pdf import *
# from spire.pdf.common import *
import os
# import fitz

from app.db.mongo.db import library
from config import settings





async def create_sheet(data):
    print(data)
    pdf_data   = []
    unique_pdfs = set()
   
    for item in data:
        pdf_name = item['pdf_name']
        paper_title = item.get('paper_title', 'Unknown Title')
        
        if pdf_name not in unique_pdfs:
            unique_pdfs.add(pdf_name)
            
            questions = item.get('questions', [])
            pdf_entry = {'PDF File': pdf_name,
                          'paper_title': paper_title
                          }
            
            for i, q in enumerate(questions, start=1):
                
                pdf_entry[f'Pregunta {i}'] = q['result']
            
            pdf_data.append(pdf_entry)
                
    df = pd.DataFrame(pdf_data) 
    # pdf_names = set(item['pdf_name'] for item in data)
    
    # df = pd.DataFrame(pdf_names, columns=["PDF Names"])
    # user_home = os.path.expanduser("~")  # Obtiene el directorio del usuario
    # preguntas_path = os.path.join(user_home, "Desktop", "litmap_docs", "estudios")
    # output_path = os.path.join(user_home, "Desktop", "litmap_docs", "output.xlsx")  # Ruta al archivo Excel
  # Crear un archivo temporal para el Excel
    with tempfile.NamedTemporaryFile(delete=False, suffix=".xlsx") as tmp_file:
        temp_path = tmp_file.name
        df.to_excel(temp_path, index=False, sheet_name='PDF Data')




    # output_path = 'output.xlsx'
    # df.to_excel(output_path, index=False, sheet_name='PDF Data')
   

    
    return FileResponse(temp_path, filename="output.xlsx", media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")