#api/instance/config.py
#lee la URI de la BBDD de variables de entorno
import os

SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URI")

API_URL = os.getenv("API_URL", "http://127.0.0.1:5000/api")