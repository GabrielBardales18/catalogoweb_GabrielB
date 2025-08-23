from flask import Blueprint, request, jsonify
from app.auth.auth_handler import AuthHandler
from app.infrastructure.repository_impl.user_repository_impl import UserRepositoryImpl
from app.infrastructure.db.base import SessionLocal

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")

# ----------------- REGISTER -----------------
@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    db = SessionLocal()
    repo = UserRepositoryImpl(db)
    existing_user = repo.get_by_username(username)
    if existing_user:
        db.close()
        return jsonify({"error": "Usuario ya existe"}), 400

    user = repo.create({"username": username, "password": password})
    db.close()

    access_token = AuthHandler.encode_token(user.id)
    refresh_token = AuthHandler.encode_token(user.id)  # Puedes usar un tiempo mayor
    return jsonify({
        "access_token": access_token,
        "refresh_token": refresh_token
    })

# ----------------- LOGIN -----------------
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

    access_token = AuthHandler.encode_token(user.id)
    refresh_token = AuthHandler.encode_token(user.id)  # Opcional: tiempo más largo
    return jsonify({
        "access_token": access_token,
        "refresh_token": refresh_token
    })

# ----------------- REFRESH TOKEN -----------------
@auth_bp.route("/refresh", methods=["POST"])
def refresh():
    data = request.json
    token = data.get("refresh_token")
    if not token:
        return jsonify({"error": "Refresh token requerido"}), 400

    try:
        payload = AuthHandler.decode_token(token)
        user_id = payload.get("sub")
        # Generamos un nuevo access token
        new_access_token = AuthHandler.encode_token(user_id)
        return jsonify({"access_token": new_access_token})
    except Exception as e:
        return jsonify({"error": str(e)}), 401
