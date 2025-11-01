from flask import Flask, render_template
from modules.nutricion import nutricion_bp

app = Flask(__name__)

# Ruta principal
@app.route('/')
def index():
    return render_template('index.html')

# Registrar el blueprint del módulo de nutricion.
app.register_blueprint(nutricion_bp,url_prefix='/nutricion')

#ejecutar el servidor
if __name__ == '__main__':
    app.run(debug=True, port=7000)