from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash
from database import supabase

# Crear un Blueprint para las rutas de autenticación
convocatoria_bp = Blueprint('convocatoria', __name__)


@convocatoria_bp.route('/conv_register', methods=['POST'])
def create_convocatoria():
    data = request.get_json()

    # 1. Validar que los campos requeridos estén presentes
    # Basado en la estructura de tu tabla, estos campos son obligatorios
    required_fields = ['titulo', 'descripcion', 'detalles', 'usuario_id']
    if not all(field in data for field in required_fields):
        return jsonify({'message': 'Faltan campos obligatorios'}), 400

    try:
        # 2. Preparar los datos para la inserción
        convocatoria_data = {
            'titulo': data['titulo'],
            'descripcion': data['descripcion'],
            'detalles': data['detalles'],
            'enlace_original': data.get('enlace_original'), 
            'usuario_id': data['usuario_id']
            
        }

        # 3. Insertar la nueva convocatoria en la base de datos de Supabase
        response = supabase.from_('convocatorias').insert(convocatoria_data).execute()

        # 4. Manejar la respuesta de la base de datos
        if response.data:
            return jsonify({'message': 'Convocatoria creada exitosamente'}), 201
        else:
            return jsonify({'message': 'Error al crear la convocatoria'}), 500

    except Exception as e:
        # En caso de cualquier error (ej. problema de conexión a la BD)
        print(f"Error al crear convocatoria: {e}")
        return jsonify({'message': f'Error interno del servidor: {str(e)}'}), 500