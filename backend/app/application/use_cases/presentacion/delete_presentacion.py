class DeletePresentacionUseCase:
    def __init__(self, presentacion_repository):
        self.presentacion_repository = presentacion_repository

    def execute(self, presentacion_id: int):
        presentacion = self.presentacion_repository.get_by_id(presentacion_id)
        if not presentacion:
            raise ValueError("Presentación no encontrada.")

        self.presentacion_repository.delete(presentacion)
        return True
