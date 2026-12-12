#api/instance/config.py
#lee la URI de la BBDD de variables de entorno
import os

SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URI")
