from app.domain.entities.categoria import Categoria
from app.domain.repositories.categoria_repository import ICategoriaRepository

class CreateCategoriaUseCase:
    def __init__(self, repo: ICategoriaRepository):
        self.repo = repo

    def execute(self, nombre: str, descripcion: str = None) -> Categoria:
        # Reglas: no permitir duplicados
        existing = self.repo.get_by_name(nombre)
        if existing:
            raise ValueError("La categoría ya existe")

        categoria = Categoria(id=None, nombre=nombre, descripcion=descripcion)
        return self.repo.add(categoria)
