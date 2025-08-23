from sqlalchemy.orm import Session
from app.domain.entities.producto import Producto
from app.domain.repositories.producto_repository import ProductoRepository
from app.infrastructure.db.models.producto_model import ProductoModel


class ProductoRepositoryImpl(ProductoRepository):
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        productos = self.db.query(ProductoModel).all()
        return [
            Producto(
                id=p.id,
                nombre=p.nombre,
                precio=p.precio,
                stock=p.stock,
                categoria_id=p.categoria_id,
                presentacion_id=p.presentacion_id
            ) for p in productos
        ]

    def get_by_id(self, producto_id: int):
        p = self.db.query(ProductoModel).filter(ProductoModel.id == producto_id).first()
        return Producto(
            id=p.id,
            nombre=p.nombre,
            precio=p.precio,
            stock=p.stock,
            categoria_id=p.categoria_id,
            presentacion_id=p.presentacion_id
        ) if p else None

    def create(self, producto: Producto):
        db_producto = ProductoModel(
            nombre=producto.nombre,
            precio=producto.precio,
            stock=producto.stock,
            categoria_id=producto.categoria_id,
            presentacion_id=producto.presentacion_id
        )
        self.db.add(db_producto)
        self.db.commit()
        self.db.refresh(db_producto)
        return Producto(
            id=db_producto.id,
            nombre=db_producto.nombre,
            precio=db_producto.precio,
            stock=db_producto.stock,
            categoria_id=db_producto.categoria_id,
            presentacion_id=db_producto.presentacion_id
        )

    def update(self, producto_id: int, producto: Producto):
        db_producto = self.db.query(ProductoModel).filter(ProductoModel.id == producto_id).first()
        if not db_producto:
            return None
        db_producto.nombre = producto.nombre
        db_producto.precio = producto.precio
        db_producto.stock = producto.stock
        db_producto.categoria_id = producto.categoria_id
        db_producto.presentacion_id = producto.presentacion_id
        self.db.commit()
        self.db.refresh(db_producto)
        return Producto(
            id=db_producto.id,
            nombre=db_producto.nombre,
            precio=db_producto.precio,
            stock=db_producto.stock,
            categoria_id=db_producto.categoria_id,
            presentacion_id=db_producto.presentacion_id
        )

    def delete(self, producto_id: int):
        db_producto = self.db.query(ProductoModel).filter(ProductoModel.id == producto_id).first()
        if not db_producto:
            return None
        self.db.delete(db_producto)
        self.db.commit()
        return True
