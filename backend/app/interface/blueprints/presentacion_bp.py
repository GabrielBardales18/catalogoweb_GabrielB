from flask import Blueprint, request, jsonify
from infrastructure.repository_impl.presentacion_repository_impl import PresentacionRepositoryImpl
from infrastructure.db.base import SessionLocal
from app.auth.auth_bearer import JWTBearer
from domain.entities.presentacion import Presentacion

presentacion_bp = Blueprint("presentaciones", __name__, url_prefix="/api/presentaciones")

@presentacion_bp.route("", methods=["GET"])
@JWTBearer()
def get_presentaciones():
    db = SessionLocal()
    repo = PresentacionRepositoryImpl(db)
    presentaciones = repo.get_all()
    db.close()
    return jsonify([p.__dict__ for p in presentaciones])

@presentacion_bp.route("", methods=["POST"])
@JWTBearer()
def create_presentacion():
    data = request.json
    db = SessionLocal()
    repo = PresentacionRepositoryImpl(db)
    pres = Presentacion(id=None, nombre=data["nombre"], descripcion=data.get("descripcion"))
    new_pres = repo.create(pres)
    db.close()
    return jsonify(new_pres.__dict__)
