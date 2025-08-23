from flask import Blueprint, request, jsonify
from app.infrastructure.db.base import SessionLocal
from app.infrastructure.repository_impl.categoria_repository_impl import CategoriaRepositoryImpl
from app.auth.auth_bearer import token_required

categoria_bp = Blueprint("categoria", __name__, url_prefix="/api/categorias")

# Listar categorías con paginación y búsqueda
@categoria_bp.route("", methods=["GET"])
@token_required
def list_categorias():
    q = request.args.get("q", None)
    page = int(request.args.get("page", 1))
    size = int(request.args.get("size", 10))

    db = SessionLocal()
    repo = CategoriaRepositoryImpl(db)
    categorias = repo.list(q=q, page=page, size=size)
    db.close()

    categorias_dict = [c.__dict__ for c in categorias]
    return jsonify(categorias_dict)

# Crear nueva categoría
@categoria_bp.route("", methods=["POST"])
@token_required
def create_categoria():
    data = request.json
    nombre = data.get("nombre")
    descripcion = data.get("descripcion", "")

    db = SessionLocal()
    repo = CategoriaRepositoryImpl(db)
    if repo.get_by_name(nombre):
        db.close()
        return jsonify({"error": "La categoría ya existe"}), 400

    categoria = repo.add({"nombre": nombre, "descripcion": descripcion})
    db.close()
    return jsonify(categoria.__dict__), 201

# Actualizar categoría existente
@categoria_bp.route("/<int:id>", methods=["PUT"])
@token_required
def update_categoria(id):
    data = request.json
    db = SessionLocal()
    repo = CategoriaRepositoryImpl(db)
    categoria = repo.get_by_id(id)
    if not categoria:
        db.close()
        return jsonify({"error": "Categoría no encontrada"}), 404

    categoria.nombre = data.get("nombre", categoria.nombre)
    categoria.descripcion = data.get("descripcion", categoria.descripcion)
    categoria = repo.update(categoria)
    db.close()
    return jsonify(categoria.__dict__)

# Eliminar categoría
@categoria_bp.route("/<int:id>", methods=["DELETE"])
@token_required
def delete_categoria(id):
    db = SessionLocal()
    repo = CategoriaRepositoryImpl(db)
    categoria = repo.get_by_id(id)
    if not categoria:
        db.close()
        return jsonify({"error": "Categoría no encontrada"}), 404

    repo.delete(id)
    db.close()
    return jsonify({"message": "Categoría eliminada"})
