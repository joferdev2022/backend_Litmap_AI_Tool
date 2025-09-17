# LitMap AI - Backend

Este repositorio contiene la parte **backend** de **LitMap AI**, una herramienta de inteligencia artificial para realizar **mapeos sistemáticos de literatura científica**.  
El backend está desarrollado en **Python 3.11.4** usando **FastAPI** y proporciona los servicios y endpoints necesarios para procesar y analizar documentos científicos.

---

## 🚀 Características

- Backend construido con **FastAPI**  
- Integración con el frontend en Angular  
- Procesamiento y análisis de documentos PDF  
- Arquitectura ligera y escalable  
- Entorno de pruebas desplegado en:  
  👉 [https://tesistoolfront.vercel.app/tesis/inicio](https://tesistoolfront.vercel.app/tesis/inicio)  

⚠️ **Limitación recomendada:** probar con un máximo de **15 PDFs**.  

---

## 📦 Requisitos previos

Asegúrate de tener instalado en tu máquina:

- [Python 3.11.4](https://www.python.org/downloads/release/python-3114/)  
- [Git](https://git-scm.com/)  

---

## ⚙️ Instalación y ejecución

1. Clona este repositorio:

```bash
git clone https://github.com/joferdev2022/backend_Litmap_AI_Tool.git
cd backend_Litmap_AI_Tool
```

2. Crea y activa un entorno virtual con Python 3.11.4:


```bash
python -m venv venv
```


* En Windows:
```bash
venv\Scripts\activate

```

En Linux/Mac:
```bash
source venv/bin/activate

```
3. Instala las dependencias:

```bash
pip install -r requirements.txt
```
4. Ejecuta el servidor:

```bash
py main.py --host 0.0.0.0 --p 8000
```


## 🔗 Repositorios relacionados

[LitMap AI - Frontend (Angular 16)](https://github.com/joferdev2022/frontend_Litmap_AI_Tool.git)   


## Nota

Es importante añadir las APIKEY propias en el archivo .env



# Techs

fastapi
Langchain
pymongo
openai
pinecone


