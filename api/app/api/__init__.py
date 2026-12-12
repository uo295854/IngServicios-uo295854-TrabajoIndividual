#api/app/api/__init__.py
#declarar el blueprint

from flask import Blueprint

api = Blueprint('api', __name__)

from . import views