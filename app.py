from flask import Flask
from routes.auth_routes import user_bp
from routes.convocatoria_routes import convocatoria_bd
#from routes.project_routes import project_bp

def create_app():
    app = Flask(__name__)

    # Endpoints
    app.register_blueprint(user_bp, url_prefix='/api/users')
    app.register_blueprint(convocatoria_bd,url_prefix='/api/convocatorias' )
    

    #app.register_blueprint(project_bp, url_prefix='/api/projects')

    @app.route('/')
    def home():
        return "¡Bienvenido al backend de FocoSur!"

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)