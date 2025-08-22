from flask import Blueprint, request, jsonify
from app.auth.auth_handler import sign_jwt, decode_jwt
from app.infraestructure.repository_impl.user_repository_impl import UserRepositoryImpl
from app.infraestructure.db.base import SessionLocal

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    db = SessionLocal()
    repo = UserRepositoryImpl(db)
    existing_user = repo.get_by_username(username)
    if existing_user:
        return jsonify({"error": "Usuario ya existe"}), 400

    user = repo.create({"username": username, "password": password})
    db.close()
    token = sign_jwt(user_id=str(user.id))
    return jsonify(token)

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    db = SessionLocal()
    repo = UserRepositoryImpl(db)
    user = repo.get_by_username(username)
    db.close()
    if not user or user.password != password:
        return jsonify({"error": "Credenciales incorrectas"}), 401

    token = sign_jwt(user_id=str(user.id))
    return jsonify(token)
