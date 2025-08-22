from app.domain.repositories.categoria_repository import ICategoriaRepository

class DeleteCategoriaUseCase:
    def __init__(self, repo: ICategoriaRepository):
        self.repo = repo

    def execute(self, categoria_id: int):
        categoria = self.repo.get_by_id(categoria_id)
        if not categoria:
            raise ValueError("Categoría no encontrada")
        self.repo.delete(categoria_id)
