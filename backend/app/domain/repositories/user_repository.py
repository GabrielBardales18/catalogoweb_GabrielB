from abc import ABC, abstractmethod
from app.domain.entities.user import User

class UserRepository(ABC):
    @abstractmethod
    def get_by_username(self, username: str) -> User:
        pass

    @abstractmethod
    def create(self, user: User) -> User:
        pass
