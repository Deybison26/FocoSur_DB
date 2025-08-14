# focosur_backend/create_db.py

from app import create_app
from database import db, Usuario, Convocatoria, Proyecto, Sala, CanalSala, CanalAudio, MensajeChat, InvitacionProyecto, ColumnaTablero, Tarea, PuntoUsuario # Importa todos tus modelos

app = create_app()

with app.app_context():
    # Esto creará todas las tablas definidas en tus modelos (en database.py)
    # según tu configuración de SQLALCHEMY_DATABASE_URI.
    db.create_all()
    print("¡Tablas de la base de datos creadas o actualizadas exitosamente!")