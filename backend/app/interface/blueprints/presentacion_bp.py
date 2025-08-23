from flask import Blueprint, request, jsonify
from app.infrastructure.db.base import SessionLocal
from app.infrastructure.repository_impl.presentacion_repository_impl import PresentacionRepositoryImpl
from app.auth.auth_bearer import token_required

presentacion_bp = Blueprint("presentacion", __name__, url_prefix="/api/presentaciones")

# Listar presentaciones
@presentacion_bp.route("", methods=["GET"])
@token_required
def list_presentaciones():
    q = request.args.get("q", None)
    page = int(request.args.get("page", 1))
    size = int(request.args.get("size", 10))

    db = SessionLocal()
    repo = PresentacionRepositoryImpl(db)
    presentaciones = repo.list(q=q, page=page, size=size)
    db.close()

    presentaciones_dict = [p.__dict__ for p in presentaciones]
    return jsonify(presentaciones_dict)

# Crear presentación
@presentacion_bp.route("", methods=["POST"])
@token_required
def create_presentacion():
    data = request.json
    nombre = data.get("nombre")
    descripcion = data.get("descripcion", "")

    db = SessionLocal()
    repo = PresentacionRepositoryImpl(db)
    if repo.get_by_name(nombre):
        db.close()
        return jsonify({"error": "La presentación ya existe"}), 400

    presentacion = repo.add({"nombre": nombre, "descripcion": descripcion})
    db.close()
    return jsonify(presentacion.__dict__), 201

# Actualizar presentación
@presentacion_bp.route("/<int:id>", methods=["PUT"])
@token_required
def update_presentacion(id):
    data = request.json
    db = SessionLocal()
    repo = PresentacionRepositoryImpl(db)
    presentacion = repo.get_by_id(id)
    if not presentacion:
        db.close()
        return jsonify({"error": "Presentación no encontrada"}), 404

    presentacion.nombre = data.get("nombre", presentacion.nombre)
    presentacion.descripcion = data.get("descripcion", presentacion.descripcion)
    presentacion = repo.update(presentacion)
    db.close()
    return jsonify(presentacion.__dict__)

# Eliminar presentación
@presentacion_bp.route("/<int:id>", methods=["DELETE"])
@token_required
def delete_presentacion(id):
    db = SessionLocal()
    repo = PresentacionRepositoryImpl(db)
    presentacion = repo.get_by_id(id)
    if not presentacion:
        db.close()
        return jsonify({"error": "Presentación no encontrada"}), 404

    repo.delete(id)
    db.close()
    return jsonify({"message": "Presentación eliminada"})
