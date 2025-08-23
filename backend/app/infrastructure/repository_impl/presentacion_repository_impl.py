from sqlalchemy.orm import Session
from app.domain.entities.presentacion import Presentacion
from app.domain.repositories.presentacion_repository import PresentacionRepository
from app.infrastructure.db.models.presentacion_model import PresentacionModel


class PresentacionRepositoryImpl(PresentacionRepository):
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        presentaciones = self.db.query(PresentacionModel).all()
        return [Presentacion(id=p.id, nombre=p.nombre, descripcion=p.descripcion) for p in presentaciones]

    def get_by_id(self, presentacion_id: int):
        p = self.db.query(PresentacionModel).filter(PresentacionModel.id == presentacion_id).first()
        return Presentacion(id=p.id, nombre=p.nombre, descripcion=p.descripcion) if p else None

    def create(self, presentacion: Presentacion):
        db_presentacion = PresentacionModel(nombre=presentacion.nombre, descripcion=presentacion.descripcion)
        self.db.add(db_presentacion)
        self.db.commit()
        self.db.refresh(db_presentacion)
        return Presentacion(id=db_presentacion.id, nombre=db_presentacion.nombre, descripcion=db_presentacion.descripcion)

    def update(self, presentacion_id: int, presentacion: Presentacion):
        db_presentacion = self.db.query(PresentacionModel).filter(PresentacionModel.id == presentacion_id).first()
        if not db_presentacion:
            return None
        db_presentacion.nombre = presentacion.nombre
        db_presentacion.descripcion = presentacion.descripcion
        self.db.commit()
        self.db.refresh(db_presentacion)
        return Presentacion(id=db_presentacion.id, nombre=db_presentacion.nombre, descripcion=db_presentacion.descripcion)

    def delete(self, presentacion_id: int):
        db_presentacion = self.db.query(PresentacionModel).filter(PresentacionModel.id == presentacion_id).first()
        if not db_presentacion:
            return None
        self.db.delete(db_presentacion)
        self.db.commit()
        return True
