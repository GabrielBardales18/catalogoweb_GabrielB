import jwt
from datetime import datetime, timedelta
from app.config import Config

class RefreshTokenHandler:
    @staticmethod
    def encode_refresh_token(user_id: int):
        """
        Genera un refresh token válido por 7 días
        """
        payload = {
            "exp": datetime.utcnow() + timedelta(days=7),
            "iat": datetime.utcnow(),
            "sub": user_id
        }
        return jwt.encode(payload, Config.SECRET_KEY, algorithm="HS256")

    @staticmethod
    def decode_refresh_token(token: str):
        """
        Decodifica el refresh token
        """
        try:
            payload = jwt.decode(token, Config.SECRET_KEY, algorithms=["HS256"])
            return payload
        except jwt.ExpiredSignatureError:
            raise Exception("Refresh token expired")
        except jwt.InvalidTokenError:
            raise Exception("Invalid refresh token")
