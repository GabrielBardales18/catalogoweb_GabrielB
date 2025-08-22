from typing import List
from app.domain.entities.categoria import Categoria
from app.domain.repositories.categoria_repository import ICategoriaRepository

class ListCategoriasUseCase:
    def __init__(self, repo: ICategoriaRepository):
        self.repo = repo

    def execute(self, q: str = None, page: int = 1, size: int = 10) -> List[Categoria]:
        return self.repo.list(q=q, page=page, size=size)
