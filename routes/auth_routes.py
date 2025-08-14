from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash
from database import supabase

# Crear un Blueprint para las rutas de autenticación
user_bp = Blueprint('users', __name__)

@user_bp.route('/register', methods=['POST'])
def register_user():
    data = request.get_json()

    # (El mismo código de validación que te di anteriormente...)
    required_fields = ['nombres', 'apellidos', 'email', 'password', 'rol_principal', 'experiencia_nivel', 'disponibilidad']
    if not all(field in data for field in required_fields):
        return jsonify({'message': 'Faltan campos obligatorios'}), 400

    try:
        existing_user = supabase.from_('usuarios').select('email').eq('email', data['email']).execute()
        if existing_user.data:
            return jsonify({'message': 'El email ya está registrado'}), 409

        hashed_password = generate_password_hash(data['password'])

        user_data = {
            'nombres': data['nombres'],
            'apellidos': data['apellidos'],
            'email': data['email'],
            'password': hashed_password,
            'rol_principal': data['rol_principal'],
            'experiencia_nivel': data['experiencia_nivel'],
            'disponibilidad': data['disponibilidad'],
            'habla_ingles': data.get('habla_ingles', False),
            'experiencia_url': data.get('experiencia_url'),
            'avatar_url': data.get('avatar_url'),
            'ubicacion': data.get('ubicacion'),
            'calificacion': data.get('calificacion')
        }

        response = supabase.from_('usuarios').insert(user_data).execute()

        if response.data:
            return jsonify({'message': 'Usuario registrado exitosamente'}), 201
        else:
            return jsonify({'message': 'Error al registrar el usuario'}), 500

    except Exception as e:
        print(f"Error al registrar usuario: {e}")
        return jsonify({'message': f'Error interno del servidor: {str(e)}'}), 500

# ... (código existente del Blueprint y el registro) ...

@user_bp.route('/list_users', methods=['GET'])
def get_users():
    """
    Este endpoint obtiene y devuelve todos los usuarios de la tabla 'usuarios'.
    """
    try:
        # 1. Realizar una consulta para seleccionar todos los campos ('*') de la tabla 'usuarios'
        response = supabase.from_('usuarios').select('*').execute()

        # 2. Los datos se encuentran en el atributo 'data' de la respuesta
        users = response.data

        # 3. Devolver los usuarios como una respuesta JSON
        return jsonify(users), 200

    except Exception as e:
        # En caso de error, devolver un mensaje de error claro
        print(f"Error al obtener usuarios: {e}")
        return jsonify({'message': f'Error interno del servidor: {str(e)}'}), 500
# ... (código existente) ...

@user_bp.route('/update/<user_id>', methods=['PUT'])
def update_user(user_id):
    """
    Este endpoint actualiza los datos de un usuario específico por su ID.
    """
    data = request.get_json()

    try:
        # Si se incluye la contraseña, se hashea antes de actualizar
        if 'password' in data:
            data['password'] = generate_password_hash(data['password'])

        # 1. Realizar la actualización en la tabla 'usuarios'
        #    - Se usa .update(data) para enviar los datos a actualizar
        #    - Se usa .eq('id', user_id) para encontrar el usuario por su ID
        response = supabase.from_('usuarios').update(data).eq('id', user_id).execute()

        # 2. Verificar si el usuario fue actualizado
        if response.data:
            return jsonify({'message': 'Usuario actualizado exitosamente'}), 200
        else:
            return jsonify({'message': 'Usuario no encontrado o sin cambios'}), 404

    except Exception as e:
        print(f"Error al actualizar usuario: {e}")
        return jsonify({'message': f'Error interno del servidor: {str(e)}'}), 500

# ... (código existente) ...

@user_bp.route('/delete/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    """
    Este endpoint elimina un usuario específico por su ID.
    """
    try:
        # 1. Realizar la operación de eliminación en la tabla 'usuarios'
        #    - Se usa .delete() para indicar la acción
        #    - Se usa .eq('id', user_id) para filtrar por el ID del usuario
        response = supabase.from_('usuarios').delete().eq('id', user_id).execute()

        # 2. Verificar si se eliminó un registro
        if response.data:
            return jsonify({'message': f'Usuario con ID {user_id} eliminado exitosamente'}), 200
        else:
            return jsonify({'message': f'Usuario con ID {user_id} no encontrado'}), 404

    except Exception as e:
        print(f"Error al eliminar usuario: {e}")
        return jsonify({'message': f'Error interno del servidor: {str(e)}'}), 500