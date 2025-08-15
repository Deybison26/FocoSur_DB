from models.convocatoria_model import Convocatoria
from flask import Blueprint, request, jsonify
from database import supabase

convocatoria_bd = Blueprint('convocatoria', __name__)

@convocatoria_bd.route('/conv_register', methods=['POST'])
def create_convocatoria():
    data = request.get_json()

    # (Validación de campos, igual que antes...)
    required_fields = ['titulo', 'descripcion', 'detalles', 'usuario_id']
    if not all(field in data for field in required_fields):
        return jsonify({'message': 'Faltan campos obligatorios'}), 400

    nueva_convocatoria = Convocatoria.crear_convocatoria(data)
    
    if nueva_convocatoria:
        return jsonify({'message': 'Convocatoria creada exitosamente', 'convocatoria': nueva_convocatoria.to_dict()}), 201
    else:
        return jsonify({'message': 'Error al crear la convocatoria'}), 500

@convocatoria_bd.route('/list_convocatorias', methods=['GET'])
def get_convocatorias():
    """
    Este endpoint obtiene y devuelve todas las convocatorias de la tabla 'convocatorias'.
    """
    try:
        # 1. Realizar una consulta para seleccionar todos los campos de la tabla 'convocatorias'
        response = supabase.from_('convocatorias').select('*').execute()

        # 2. Los datos se encuentran en el atributo 'data' de la respuesta
        #    La respuesta es una lista de diccionarios
        convocatorias_data = response.data
        
        # Opcional: Convertir los datos a objetos del modelo si lo necesitas
        # convocatorias_lista = [Convocatoria.from_dict(c) for c in convocatorias_data]

        # 3. Devolver las convocatorias como una respuesta JSON
        return jsonify(convocatorias_data), 200

    except Exception as e:
        # En caso de error, devolver un mensaje de error claro
        print(f"Error al obtener convocatorias: {e}")
        return jsonify({'message': f'Error interno del servidor: {str(e)}'}), 500

@convocatoria_bd.route('/update_convocatoria/<int:convocatoria_id>', methods=['PUT'])
def update_convocatoria(convocatoria_id):
    """
    Este endpoint actualiza los datos de una convocatoria específica por su ID.
    """
    data = request.get_json()

    # Validar que al menos un campo a actualizar esté presente
    if not data:
        return jsonify({'message': 'No se proporcionaron datos para actualizar'}), 400

    try:
        # 1. Realizar la actualización en la tabla 'convocatorias'
        #    - Se usa .update(data) para enviar los datos a actualizar
        #    - Se usa .eq('id', convocatoria_id) para encontrar la convocatoria por su ID
        response = supabase.from_('convocatorias').update(data).eq('id', convocatoria_id).execute()

        # 2. Verificar si la convocatoria fue actualizada
        if response.data:
            return jsonify({'message': 'Convocatoria actualizada exitosamente', 'convocatoria_id': convocatoria_id}), 200
        else:
            return jsonify({'message': 'Convocatoria no encontrada o sin cambios'}), 404

    except Exception as e:
        print(f"Error al actualizar convocatoria: {e}")
        return jsonify({'message': f'Error interno del servidor: {str(e)}'}), 500
    
@convocatoria_bd.route('/delete_convocatoria/<int:convocatoria_id>', methods=['DELETE'])
def delete_user(convocatoria_id):
    """
    Este endpoint elimina la convocatoria específico por su ID.
    """
    try:
        # 1. Realizar la operación de eliminación en la tabla 'Convocatoria'
        #    - Se usa .delete() para indicar la acción
        #    - Se usa .eq('id', convocatoria_id) para filtrar por el ID del Convocatoria
        response = supabase.from_('convocatorias').delete().eq('id', convocatoria_id).execute()

        # 2. Verificar si se eliminó un registro
        if response.data:
            return jsonify({'message': f'Convocatoria con ID {convocatoria_id} eliminado exitosamente'}), 200
        else:
            return jsonify({'message': f'Convocatoria con ID {convocatoria_id} no encontrado'}), 404

    except Exception as e:
        print(f"Error al eliminar Convocatoria: {e}")
        return jsonify({'message': f'Error interno del servidor: {str(e)}'}), 500