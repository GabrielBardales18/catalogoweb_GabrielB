class UpdatePresentacionUseCase:
    def __init__(self, presentacion_repository):
        self.presentacion_repository = presentacion_repository

    def execute(self, presentacion_id: int, nombre: str, descripcion: str = None):
        presentacion = self.presentacion_repository.get_by_id(presentacion_id)
        if not presentacion:
            raise ValueError("Presentación no encontrada.")

        # Validar nombre duplicado
        existente = self.presentacion_repository.get_by_nombre(nombre)
        if existente and existente.id != presentacion_id:
            raise ValueError("Ya existe otra presentación con ese nombre.")

        presentacion.nombre = nombre
        presentacion.descripcion = descripcion

        return self.presentacion_repository.update(presentacion)
