from app.domain.entities.categoria import Categoria
from app.domain.repositories.categoria_repository import ICategoriaRepository

class UpdateCategoriaUseCase:
    def __init__(self, repo: ICategoriaRepository):
        self.repo = repo

    def execute(self, categoria_id: int, nombre: str, descripcion: str = None) -> Categoria:
        categoria = self.repo.get_by_id(categoria_id)
        if not categoria:
            raise ValueError("Categoría no encontrada")

        # Validar duplicado en nombre
        existing = self.repo.get_by_name(nombre)
        if existing and existing.id != categoria_id:
            raise ValueError("Ya existe otra categoría con ese nombre")

        categoria.nombre = nombre
        categoria.descripcion = descripcion
        return self.repo.update(categoria)
