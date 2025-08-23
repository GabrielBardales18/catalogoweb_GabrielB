from sqlalchemy.orm import Session
from app.domain.entities.user import User
from app.domain.repositories.user_repository import UserRepository   
from app.infrastructure.db.models.user_model import UserModel

class UserRepositoryImpl(UserRepository):
    def __init__(self, db: Session):
        self.db = db

    def get_by_username(self, username: str):
        u = self.db.query(UserModel).filter(UserModel.username == username).first()
        return User(id=u.id, username=u.username, password=u.password) if u else None

    def create(self, user: User):
        db_user = UserModel(username=user.username, password=user.password)
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return User(id=db_user.id, username=db_user.username, password=db_user.password)
