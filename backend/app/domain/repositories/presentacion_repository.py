from abc import ABC, abstractmethod
from app.domain.entities.presentacion import Presentacion

class PresentacionRepository(ABC):
    @abstractmethod
    def get_all(self) -> list[Presentacion]:
        pass

    @abstractmethod
    def get_by_id(self, presentacion_id: int) -> Presentacion | None:
        pass

    @abstractmethod
    def create(self, presentacion: Presentacion) -> Presentacion:
        pass

    @abstractmethod
    def update(self, presentacion: Presentacion) -> Presentacion | None:
        pass

    @abstractmethod
    def delete(self, presentacion_id: int) -> None:
        pass
