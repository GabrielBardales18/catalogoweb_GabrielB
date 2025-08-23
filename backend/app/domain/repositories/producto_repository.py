from abc import ABC, abstractmethod
from app.domain.entities.producto import Producto

class ProductoRepository(ABC):
    @abstractmethod
    def get_all(self) -> list[Producto]:
        pass

    @abstractmethod
    def get_by_id(self, producto_id: int) -> Producto | None:
        pass

    @abstractmethod
    def create(self, producto: Producto) -> Producto:
        pass

    @abstractmethod
    def update(self, producto: Producto) -> Producto | None:
        pass

    @abstractmethod
    def delete(self, producto_id: int) -> None:
        pass
