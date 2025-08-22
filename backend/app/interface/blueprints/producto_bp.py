from flask import Blueprint, request, jsonify
from infrastructure.repository_impl.producto_repository_impl import ProductoRepositoryImpl
from infrastructure.db.base import SessionLocal
from app.auth.auth_bearer import JWTBearer
from domain.entities.producto import Producto

producto_bp = Blueprint("productos", __name__, url_prefix="/api/productos")

@producto_bp.route("", methods=["GET"])
@JWTBearer()
def get_productos():
    db = SessionLocal()
    repo = ProductoRepositoryImpl(db)
    productos = repo.get_all()
    db.close()
    return jsonify([p.__dict__ for p in productos])

@producto_bp.route("", methods=["POST"])
@JWTBearer()
def create_producto():
    data = request.json
    db = SessionLocal()
    repo = ProductoRepositoryImpl(db)
    prod = Producto(
        id=None,
        nombre=data["nombre"],
        precio=data["precio"],
        categoria_id=data["categoria_id"],
        presentacion_id=data["presentacion_id"],
        activo=data.get("activo", True)
    )
    new_prod = repo.create(prod)
    db.close()
    return jsonify(new_prod.__dict__)
