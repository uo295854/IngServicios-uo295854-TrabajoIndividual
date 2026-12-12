#api/config.py
#configuraciones de development / producción
#copiapega de las PLs

# Configuraciones para distintas formas de lanzar la aplicación
class Config:
    "Clase base de la que derivan las demás"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class DevelopmentConfig(Config):
    "Configuración de desarrollo"
    DEBUG = True
    SQLALCHEMY_ECHO = True   # muestra en consola el SQL generado

class ProductionConfig(Config):
    "Configuración de producción"
    DEBUG = False

# Diccionario que asocia un nombre con una configuración
app_config = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
}
