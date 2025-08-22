from app.domain.entities.user import User
from passlib.hash import bcrypt


class RegisterUserUseCase:
    def __init__(self, user_repository):
        self.user_repository = user_repository

    def execute(self, username: str, email: str, password: str):
        # Verificar usuario o email duplicado
        if self.user_repository.get_by_username(username):
            raise ValueError("El nombre de usuario ya existe.")
        if self.user_repository.get_by_email(email):
            raise ValueError("El email ya está registrado.")

        hashed_password = bcrypt.hash(password)

        user = User(username=username, email=email, password=hashed_password)

        return self.user_repository.add(user)
