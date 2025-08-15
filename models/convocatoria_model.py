from database import supabase
from datetime import datetime
import dateutil.parser

class Convocatoria:
    def __init__(self, id, titulo, descripcion, detalles, usuario_id, enlace_original=None, fecha_publicacion=None, estado='Activa'):
        self.id = id
        self.titulo = titulo
        self.descripcion = descripcion
        self.detalles = detalles
        self.usuario_id = usuario_id
        self.enlace_original = enlace_original
        self.estado = estado

        # Convertir la fecha a objeto datetime si es una cadena
        if isinstance(fecha_publicacion, str):
            self.fecha_publicacion = dateutil.parser.isoparse(fecha_publicacion)
        else:
            self.fecha_publicacion = fecha_publicacion if fecha_publicacion else datetime.now()

    def to_dict(self):
        """Convierte la instancia del modelo en un diccionario para la inserción en la base de datos."""
        return {
            'titulo': self.titulo,
            'descripcion': self.descripcion,
            'detalles': self.detalles,
            'enlace_original': self.enlace_original,
            'usuario_id': self.usuario_id,
            'fecha_publicacion': self.fecha_publicacion.isoformat() if self.fecha_publicacion else None,
            'estado': self.estado
        }

    @classmethod
    def from_dict(cls, data):
        """Crea una instancia del modelo a partir de un diccionario (por ejemplo, de una respuesta de la BD)."""
        return cls(
            id=data.get('id'),
            titulo=data.get('titulo'),
            descripcion=data.get('descripcion'),
            detalles=data.get('detalles'),
            usuario_id=data.get('usuario_id'),
            enlace_original=data.get('enlace_original'),
            fecha_publicacion=data.get('fecha_publicacion'),
            estado=data.get('estado')
        )

    @staticmethod
    def crear_convocatoria(data):
        """
        Método estático para insertar una nueva convocatoria en la base de datos de Supabase.
        Retorna la respuesta de la base de datos.
        """
        try:
            response = supabase.from_('convocatorias').insert(data).execute()
            if response.data:
                return Convocatoria.from_dict(response.data[0])
            return None
        except Exception as e:
            print(f"Error al crear convocatoria en la BD: {e}")
            return None