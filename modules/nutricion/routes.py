from flask import render_template, request
from .services import calcular_IMC
from . import nutricion_bp

@nutricion_bp.route('/', methods=['GET'])
def index():
    return render_template('nutricion.html')
@nutricion_bp.route('/calcular', methods=['POST'])
def calcular():
    peso     = float(request.form['peso'])
    edad     = int(request.form['edad'])
    estatura = float(request.form['estatura'])
    sexo     = request.form['sexo']
    imc      = calcular_IMC(estatura, peso)
    print(f'Datos ingresados; peso: {peso} kg, edad: {edad}, estatura:{estatura}, sexo: {sexo}, Indice de Masa Corporal: {imc}')
    return render_template('nutricion.html', titulo="Resultado", recomendacion='por implementar')


