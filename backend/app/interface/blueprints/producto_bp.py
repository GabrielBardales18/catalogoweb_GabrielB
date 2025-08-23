from flask import Blueprint, request, jsonify
from app.infrastructure.db.base import SessionLocal
from app.infrastructure.repository_impl.producto_repository_impl import ProductoRepositoryImpl
from app.auth.auth_bearer import token_required

producto_bp = Blueprint("producto", __name__, url_prefix="/api/productos")

# Listar productos con filtros opcionales
@producto_bp.route("", methods=["GET"])
@token_required
def list_productos():
    q = request.args.get("q", None)
    categoria_id = request.args.get("categoria_id", None)
    presentacion_id = request.args.get("presentacion_id", None)
    page = int(request.args.get("page", 1))
    size = int(request.args.get("size", 10))

    db = SessionLocal()
    repo = ProductoRepositoryImpl(db)
    productos = repo.list(q=q, categoria_id=categoria_id, presentacion_id=presentacion_id, page=page, size=size)
    db.close()

    productos_dict = [p.__dict__ for p in productos]
    return jsonify(productos_dict)

# Crear producto
@producto_bp.route("", methods=["POST"])
@token_required
def create_producto():
    data = request.json
    nombre = data.get("nombre")
    precio = data.get("precio")
    categoria_id = data.get("categoria_id")
    presentacion_id = data.get("presentacion_id")
    activo = data.get("activo", True)

    db = SessionLocal()
    repo = ProductoRepositoryImpl(db)
    if repo.get_by_name(nombre):
        db.close()
        return jsonify({"error": "El producto ya existe"}), 400

    producto = repo.add({
        "nombre": nombre,
        "precio": precio,
        "categoria_id": categoria_id,
        "presentacion_id": presentacion_id,
        "activo": activo
    })
    db.close()
    return jsonify(producto.__dict__), 201

# Actualizar producto
@producto_bp.route("/<int:id>", methods=["PUT"])
@token_required
def update_producto(id):
    data = request.json
    db = SessionLocal()
    repo = ProductoRepositoryImpl(db)
    producto = repo.get_by_id(id)
    if not producto:
        db.close()
        return jsonify({"error": "Producto no encontrado"}), 404

    producto.nombre = data.get("nombre", producto.nombre)
    producto.precio = data.get("precio", producto.precio)
    producto.categoria_id = data.get("categoria_id", producto.categoria_id)
    producto.presentacion_id = data.get("presentacion_id", producto.presentacion_id)
    producto.activo = data.get("activo", producto.activo)

    producto = repo.update(producto)
    db.close()
    return jsonify(producto.__dict__)

# Eliminar producto
@producto_bp.route("/<int:id>", methods=["DELETE"])
@token_required
def delete_producto(id):
    db = SessionLocal()
    repo = ProductoRepositoryImpl(db)
    producto = repo.get_by_id(id)
    if not producto:
        db.close()
        return jsonify({"error": "Producto no encontrado"}), 404

    repo.delete(id)
    db.close()
    return jsonify({"message": "Producto eliminado"})
