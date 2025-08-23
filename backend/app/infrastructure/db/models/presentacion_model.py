# infrastructure/db/models/presentacion_model.py
from sqlalchemy import Column, Integer, String
from app.infrastructure.db.base import Base

class PresentacionModel(Base):
    __tablename__ = "presentaciones"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, nullable=False)
