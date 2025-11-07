from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# 🔓 Permitir peticiones desde React (localhost:3000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 📦 Modelo de datos que llega desde React
class Tramite(BaseModel):
    nombre: str
    descripcion: str
    tipo: str
    duracion_dias: int
    complejidad: int

# 🚀 Ruta principal de predicción
@app.post("/prediccion/")
def predecir_prioridad(tramite: Tramite):
    """
    Simula la predicción de prioridad según duración y complejidad.
    Puedes luego reemplazarlo con tu modelo entrenado.
    """
    # Lógica simulada (reemplaza con tu modelo real)
    if tramite.complejidad > 7 or tramite.duracion_dias > 15:
        prioridad = "Alta"
    elif tramite.complejidad > 4:
        prioridad = "Media"
    else:
        prioridad = "Baja"

    return {"prioridad": prioridad}

# 🧩 Ruta simple para probar que el backend funciona
@app.get("/")
def read_root():
    return {"mensaje": "API de Predicción de Trámites lista 🚀"}
