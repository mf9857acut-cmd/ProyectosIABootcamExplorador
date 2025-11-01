from flask import Blueprint
#crear el mosulo como una instancia de blueprint para despues registrarla en app.py
nutricion_bp = Blueprint('nutricion', __name__, template_folder='templates', static_folder='static')
#importar rutas
from . import routes