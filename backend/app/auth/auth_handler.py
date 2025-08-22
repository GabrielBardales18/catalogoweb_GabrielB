import jwt
from datetime import datetime, timedelta
from app.config import Config

class AuthHandler:
    @staticmethod
    def encode_token(user_id: int):
        """
        Genera un access token válido por 15 minutos
        """
        payload = {
            "exp": datetime.utcnow() + timedelta(minutes=15),
            "iat": datetime.utcnow(),
            "sub": user_id
        }
        return jwt.encode(payload, Config.SECRET_KEY, algorithm="HS256")

    @staticmethod
    def decode_token(token: str):
        """
        Decodifica el token y retorna el payload
        """
        try:
            payload = jwt.decode(token, Config.SECRET_KEY, algorithms=["HS256"])
            return payload
        except jwt.ExpiredSignatureError:
            raise Exception("Token expired")
        except jwt.InvalidTokenError:
            raise Exception("Invalid token")
