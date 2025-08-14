import os
from supabase import create_client, Client
from dotenv import load_dotenv

# Cargar las variables de entorno desde .env
load_dotenv()

# Obtener URL y clave de Supabase
SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY")

# Crear el cliente de Supabase una vez y exportarlo
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)