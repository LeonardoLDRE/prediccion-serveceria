from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

# Configuración de conexión MySQL
DATABASE_URL = "mysql+pymysql://leonardo:76811927@localhost/tramites_ia"

# Crear engine y sesión
engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(bind=engine)

# Base declarativa
Base = declarative_base()

# Modelo de la tabla 'tramites'
class Tramite(Base):
    __tablename__ = "tramites"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    descripcion = Column(Text)
    tipo = Column(String(50))
    prioridad = Column(String(20))
    fecha_registro = Column(DateTime, default=datetime.now)

# Crear tablas
Base.metadata.create_all(bind=engine)
