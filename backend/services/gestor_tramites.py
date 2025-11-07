from backend.database import SessionLocal, Tramite
from datetime import datetime

def crear_tramite(nombre: str, descripcion: str, tipo: str, prioridad: str):
    db = SessionLocal()
    try:
        nuevo_tramite = Tramite(
            nombre=nombre,
            descripcion=descripcion,
            tipo=tipo,
            prioridad=prioridad,
            fecha_registro=datetime.now()
        )
        db.add(nuevo_tramite)
        db.commit()
        db.refresh(nuevo_tramite)
        return {"mensaje": "Trámite creado correctamente", "id": nuevo_tramite.id}
    except Exception as e:
        db.rollback()
        return {"error": str(e)}
    finally:
        db.close()
