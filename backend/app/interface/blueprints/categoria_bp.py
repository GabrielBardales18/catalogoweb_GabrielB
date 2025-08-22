from flask import Blueprint, request, jsonify
from infrastructure.repository_impl.categoria_repository_impl import CategoriaRepositoryImpl
from infrastructure.db.base import SessionLocal
from app.auth.auth_bearer import JWTBearer

categoria_bp = Blueprint("categorias", __name__, url_prefix="/api/categorias")

@categoria_bp.route("", methods=["GET"])
@JWTBearer()
def get_categorias():
    db = SessionLocal()
    repo = CategoriaRepositoryImpl(db)
    categorias = repo.get_all()
    db.close()
    return jsonify([c.__dict__ for c in categorias])

@categoria_bp.route("", methods=["POST"])
@JWTBearer()
def create_categoria():
    data = request.json
    db = SessionLocal()
    repo = CategoriaRepositoryImpl(db)
    from domain.entities.categoria import Categoria
    cat = Categoria(id=None, nombre=data["nombre"], descripcion=data.get("descripcion"))
    new_cat = repo.create(cat)
    db.close()
    return jsonify(new_cat.__dict__)
