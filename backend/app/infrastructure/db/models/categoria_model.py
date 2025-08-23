# infrastructure/db/models/categoria_model.py
from sqlalchemy import Column, Integer, String
from app.infrastructure.db.base import Base

class CategoriaModel(Base):
    __tablename__ = "categorias"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, nullable=False)
