class Convocatoria:
    def __init__(self, id, titulo, descripcion, detalles, usuario_id, enlace_original=None, fecha_publicacion=None, estado='Activa'):
        self.id = id
        self.titulo = titulo
        self.descripcion = descripcion
        self.detalles = detalles
        self.usuario_id = usuario_id
        self.enlace_original = enlace_original
        self.fecha_publicacion = fecha_publicacion
        self.estado = estado
    
    @staticmethod
    def to_dict(data):
        # Un método para convertir los datos de Supabase a un objeto
        return Convocatoria(**data)