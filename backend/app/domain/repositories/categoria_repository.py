from abc import ABC, abstractmethod
from typing import List, Optional
from app.domain.entities.categoria import Categoria

class ICategoriaRepository(ABC):

    @abstractmethod
    def add(self, categoria: Categoria) -> Categoria:
        pass

    @abstractmethod
    def get_by_id(self, categoria_id: int) -> Optional[Categoria]:
        pass

    @abstractmethod
    def get_by_name(self, nombre: str) -> Optional[Categoria]:
        pass

    @abstractmethod
    def list(self, q: str = None, page: int = 1, size: int = 10) -> List[Categoria]:
        pass

    @abstractmethod
    def update(self, categoria: Categoria) -> Categoria:
        pass

    @abstractmethod
    def delete(self, categoria_id: int) -> None:
        pass
