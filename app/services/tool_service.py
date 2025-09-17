from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_openai import ChatOpenAI
from pinecone import Pinecone, ServerlessSpec, PodSpec
from langchain_pinecone import PineconeVectorStore
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.llms import OpenAI
from langchain.chains import RetrievalQA
import pandas as pd
import os
from PyPDF2 import PdfReader, PdfWriter

from app.db.mongo.db import library, configuser
from config import settings
import asyncio


# OPENAI_API_KEY = settings.OPENAI_API_KEY

OPENAI_API_KEY = settings.OPENAI_API_KEY
# llm=ChatOpenAI(temperature=0.6, model_name='gpt-4-turbo-preview')
# llm=ChatOpenAI(temperature=0.6, model_name='gpt-3.5-turbo-0125')
llm=ChatOpenAI(openai_api_key=OPENAI_API_KEY,temperature=0.8, model_name='gpt-4o-mini')
pc = Pinecone(api_key='set your apikey pinecone here')






async def get_answers():
    
    # causeError = True
    # if causeError:
    #     print(library.find_one())
    #     raise Exception("This is an error message")
    
    try:
    
        template = """You are a software engineer, answer the question based only on the following context, the answer should be short and clear, as if you were trying to fill in a form field:
        {context}
        Question: {question}
        """
        prompt = ChatPromptTemplate.from_template(template)
        
        # library.update_many({}, {"$unset": {"questions": ""}})
        # print("Se han eliminado los campos 'questions' de todos los documentos en la colección.")
        # library.update_many({}, {"$unset": {"pdf_name": ""}})
        # print("Se han eliminado los campos 'nombre' de todos los documentos en la colección.")
        # library.update_many({}, {"$unset": {"pdf_url": ""}})
        # print("Se han eliminado los campos 'url' de todos los documentos en la colección.")

        library.delete_many({})
        print("Se han eliminado todos los documentos de la colección.")
        
        user_home = os.path.expanduser("~")  # Obtiene el directorio del usuario
        assets_path = os.path.join(user_home, "Desktop", "litmap_docs", "uploaded_pdfs")  # Ruta a la carpeta
        if not os.path.exists(assets_path):
            raise FileNotFoundError(f"La carpeta no existe: {assets_path}")

        
        # assets_path = "./assets/estudios"
        # assets_path = "C:/Users/FERNANDO/Desktop\pdftesis"
        pdf_files = [f for f in os.listdir(assets_path) if f.endswith('.pdf')]
        for pdf_file in pdf_files:
            pdf_path = os.path.join(assets_path, pdf_file)
            print(f"Procesando {pdf_file}")
                
            loader = PyPDFLoader(pdf_path)
            
            doc = loader.load_and_split()
            
            reader = PdfReader(pdf_path)
            metadata = reader.metadata
            print("metadatos")
            paper_title = metadata.title if metadata and metadata.title else "Unknown Title"
            print(f"Paper Title: {paper_title}")
            # print(metadata.title)
            # if metadata:
            #     print("PDF Metadata:")
            #     for key, value in metadata.items():
            #         print(f"{key}: {value}")
            # print(doc[0].metadata)
            
            # return {"status": "test complete"}
            # print(len(doc))
            
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=4000,
                chunk_overlap=400,
                # chunk_size=2000,
                # chunk_overlap=200,
                length_function=len,
                is_separator_regex=False,
            )
            documents = text_splitter.split_documents(doc)
            print(len(documents))
            
            
            embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)
            # embeddings = embeddings.embed_documents(docs)
            
            pc.create_index(
                name="tesis",
                dimension=1536,
                metric="cosine",
                # spec=PodSpec(
                #     environment="gcp-starter"
                # )
                spec=ServerlessSpec(
                    cloud="aws",
                    region="us-east-1"
                )
            )
            
            print(pc.describe_index("tesis"))
            
            # await asyncio.sleep(15)
            
            index_description = pc.describe_index("tesis")
            # if index_description['status']['ready']:
            while not index_description['status']['ready']:
                print("Esperando a que el índice 'tesis' sea creado...")
                await asyncio.sleep(5)
            if index_description['status']['ready']:
                print("El índice 'tesis' ha sido creado correctamente.")
                index_name = "tesis"
                docsearch = PineconeVectorStore.from_documents(documents, embeddings, index_name=index_name)
                
                query = "que es marketing buzzword ?"
                docs = docsearch.similarity_search(query)
                print("retrieval query pinecone")
                # print(docs[0].page_content)
                while not docs:
                    print("Esperando a que se realice la búsqueda...")
                    await asyncio.sleep(5)
                    docs = docsearch.similarity_search(query)
                    
                # print(docs[0])
                
                user_home = os.path.expanduser("~")  # Obtiene el directorio del usuario
                # preguntas_path = os.path.join(user_home, "Desktop", "litmap_docs", "estudios")
                preguntas_path = os.path.join(user_home, "Desktop", "litmap_docs", "uploaded_excel", "preguntas.xlsx")  # Ruta al archivo Excel

                # preguntas_path = "./assets/preguntas.xlsx"
                if not os.path.exists(preguntas_path):
                    raise FileNotFoundError(f"El archivo Excel no existe: {preguntas_path}")

            
                df = pd.read_excel(preguntas_path, usecols=[0], header=None)  
                column_values = df[0].tolist()
                
                
                preguntascsv = {}
                for index, value in enumerate(column_values, start=1):
                    preguntascsv[f"csv{index}"] = value
                
                
                retrievalQA = RetrievalQA.from_llm( llm=llm, retriever=docsearch.as_retriever(search_kwargs={"k": 4 }), prompt= prompt, return_source_documents=True)    
                preguntas_respuestas = []
                for key, question in preguntascsv.items():
                    result_total = retrievalQA.invoke({"query": question})
                    print("despues de esto viene el result_total")
                    # print(result_total)
                    result = result_total["result"]
                    print(question)
                    print(result)
                    preguntas_respuestas.append({"question": question, "result": result})
                    
                library.update_one(
                    {"pdf_name": pdf_file}, 
                    {"$set": {
                        "questions": preguntas_respuestas,
                        "paper_title": paper_title
                        }
                     }, 
                    upsert=True
                    )

            
                pc.delete_index("tesis")
                # index_description = pc.describe_index("tesis")
                
                await asyncio.sleep(15)
                
                # while index_description:
                #     print("Esperando a que el índice 'tesis' sea eliminado...")
                #     await asyncio.sleep(5)
                    
                
            
            else:
                print("El índice 'tesis' no se ha creado correctamente.")
            # print("durmiendo 15 segundos")
            # await asyncio.sleep(15)
            
  
        return {"status": "success"}
    
    except Exception as e:
        print(f"Error: {e}")
        return {"status": "error", "message": str(e)}


