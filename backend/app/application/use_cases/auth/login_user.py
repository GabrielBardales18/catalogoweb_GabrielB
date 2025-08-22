from passlib.hash import bcrypt
import jwt
import datetime


class LoginUserUseCase:
    def __init__(self, user_repository, secret_key: str):
        self.user_repository = user_repository
        self.secret_key = secret_key

    def execute(self, username: str, password: str):
        user = self.user_repository.get_by_username(username)
        if not user:
            raise ValueError("Usuario no encontrado.")

        if not bcrypt.verify(password, user.password):
            raise ValueError("Contraseña incorrecta.")

        # Generar token de acceso
        payload = {
            "sub": user.id,
            "username": user.username,
            "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=30)
        }
        token = jwt.encode(payload, self.secret_key, algorithm="HS256")

        # Token de refresh
        refresh_payload = {
            "sub": user.id,
            "exp": datetime.datetime.utcnow() + datetime.timedelta(days=7)
        }
        refresh_token = jwt.encode(refresh_payload, self.secret_key, algorithm="HS256")

        return {"access_token": token, "refresh_token": refresh_token}
