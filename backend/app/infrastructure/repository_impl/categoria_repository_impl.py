from sqlalchemy.orm import Session
from app.domain.entities.categoria import Categoria
from app.domain.repositories.categoria_repository import CategoriaRepository
from app.infrastructure.db.models.categoria_model import CategoriaModel


class CategoriaRepositoryImpl(CategoriaRepository):
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        categorias = self.db.query(CategoriaModel).all()
        return [Categoria(id=c.id, nombre=c.nombre, descripcion=c.descripcion) for c in categorias]

    def get_by_id(self, categoria_id: int):
        c = self.db.query(CategoriaModel).filter(CategoriaModel.id == categoria_id).first()
        return Categoria(id=c.id, nombre=c.nombre, descripcion=c.descripcion) if c else None

    def create(self, categoria: Categoria):
        db_categoria = CategoriaModel(nombre=categoria.nombre, descripcion=categoria.descripcion)
        self.db.add(db_categoria)
        self.db.commit()
        self.db.refresh(db_categoria)
        return Categoria(id=db_categoria.id, nombre=db_categoria.nombre, descripcion=db_categoria.descripcion)

    def update(self, categoria_id: int, categoria: Categoria):
        db_categoria = self.db.query(CategoriaModel).filter(CategoriaModel.id == categoria_id).first()
        if not db_categoria:
            return None
        db_categoria.nombre = categoria.nombre
        db_categoria.descripcion = categoria.descripcion
        self.db.commit()
        self.db.refresh(db_categoria)
        return Categoria(id=db_categoria.id, nombre=db_categoria.nombre, descripcion=db_categoria.descripcion)

    def delete(self, categoria_id: int):
        db_categoria = self.db.query(CategoriaModel).filter(CategoriaModel.id == categoria_id).first()
        if not db_categoria:
            return None
        self.db.delete(db_categoria)
        self.db.commit()
        return True
