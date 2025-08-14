class Usuario:
    def __init__(self, **kwargs):
        self.id = kwargs.get('id')
        self.nombres = kwargs.get('nombres')
        self.apellidos = kwargs.get('apellidos')
        self.email = kwargs.get('email')
        self.rol_principal = kwargs.get('rol_principal')
        self.experiencia_nivel = kwargs.get('experiencia_nivel')
    
    @staticmethod
    def to_dict(data):
        # Un método para convertir los datos de Supabase a un objeto
        return Usuario(**data)