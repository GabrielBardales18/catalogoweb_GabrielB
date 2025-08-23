# infrastructure/db/models/producto_model.py
from sqlalchemy import Column, Integer, String, ForeignKey, Float
from sqlalchemy.orm import relationship
from app.infrastructure.db.base import Base

class ProductoModel(Base):
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    precio = Column(Float, nullable=False)

    categoria_id = Column(Integer, ForeignKey("categorias.id"))
    presentacion_id = Column(Integer, ForeignKey("presentaciones.id"))

    categoria = relationship("CategoriaModel")
    presentacion = relationship("PresentacionModel")
