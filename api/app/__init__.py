#api/app/__init__.py
#create_app() y el objeto db
#copia pega de las PLs

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import app_config

# Inicializar db, que conecta con la base de datos
db = SQLAlchemy()


def create_app(config_name):
    # La app se crea y configura igual que en la práctica
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(app_config[config_name])
    app.config.from_pyfile('config.py')
    db.init_app(app)

    # Registramos el blueprint de la API bajo la ruta /api
    from .api import api as api_blueprint
    app.register_blueprint(api_blueprint, url_prefix='/api')

    # Registramos el blueprint de la interfaz web bajo la ruta /html
    from .html import html as html_blueprint
    app.register_blueprint(html_blueprint, url_prefix='/html')

    # Métricas (/metrics) y comprobación de estado (/health)
    from . import monitoring
    monitoring.registrar(app)

    return app
