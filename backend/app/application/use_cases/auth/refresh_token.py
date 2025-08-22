import jwt
import datetime


class RefreshTokenUseCase:
    def __init__(self, user_repository, secret_key: str):
        self.user_repository = user_repository
        self.secret_key = secret_key

    def execute(self, refresh_token: str):
        try:
            decoded = jwt.decode(refresh_token, self.secret_key, algorithms=["HS256"])
            user_id = decoded["sub"]
        except jwt.ExpiredSignatureError:
            raise ValueError("El refresh token ha expirado.")
        except jwt.InvalidTokenError:
            raise ValueError("Token inválido.")

        # Verificar usuario
        user = self.user_repository.get_by_id(user_id)
        if not user:
            raise ValueError("Usuario no encontrado.")

        # Generar nuevo access token
        payload = {
            "sub": user.id,
            "username": user.username,
            "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=30)
        }
        new_token = jwt.encode(payload, self.secret_key, algorithm="HS256")

        return {"access_token": new_token}
