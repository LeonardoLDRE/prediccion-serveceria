from fastapi import APIRouter
from backend.services import gestor_tramites

router = APIRouter()

@router.post("/tramites/")
def crear_tramite(tramite: dict):
    return gestor_tramites.crear_tramite(
        nombre=tramite["nombre"],
        descripcion=tramite["descripcion"],
        tipo=tramite["tipo"],
        prioridad=tramite["prioridad"]
    )
