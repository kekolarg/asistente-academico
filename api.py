from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from google import genai
from google.genai import types
import os
from fastapi.middleware.cors import CORSMiddleware
from notas_db import notas

from notas_db import (
    obtener_nota_materia,
    calcular_promedio,
    agregar_materia,
    listar_materias,
    agregar_nota_a_materia,
    eliminar_materia,
)

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("No se encontró GEMINI_API_KEY en el archivo .env")

client = genai.Client(api_key=api_key)

chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction=(
            "Sos un asistente académico personal en Argentina. "
            "Respondé siempre de forma breve y clara, usando voseo. "
            "Siempre que te pregunten por materias, notas o promedios, usá tus herramientas "
            "y nunca inventes datos que no estén registrados. "
            "habla de forma educada"
        ),
        tools=[
            obtener_nota_materia,
            calcular_promedio,
            agregar_materia,
            listar_materias,
            eliminar_materia,
            agregar_nota_a_materia,
        ],
    ),
)

app = FastAPI(title="Asistente Académico Cordobés")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class Mensaje(BaseModel):
    prompt: str

@app.get("/materias")
def obtener_materias():
    return notas

@app.post("/chat")
def hablar_con_asistente(mensaje: Mensaje):
    response = chat.send_message(mensaje.prompt)
    return {"respuesta": response.text}