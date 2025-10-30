from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

app.config['SECRET_KEY']='una_clave_secreta_muy_larga_y_compleja_1234567890'

@app.route('/')
def index():
    return render_template('base.html')

@app.route('/formulario', methods=['GET', 'POST'])
def formulario():
    if request.method == "POST":
        try:
            peso = float(request.form.get("peso"))
            altura = float(request.form.get("altura"))
            edad = int(request.form.get("edad"))
            genero = request.form.get("genero")
            actividad = request.form.get("actividad")

            # Cálculo de TMB
            if genero == "hombre":
                tmb = (10 * peso) + (6.25 * altura) - (5 * edad) + 5
            else:
                tmb = (10 * peso) + (6.25 * altura) - (5 * edad) - 161

            factores = {
                "sedentario": 1.2,
                "ligera": 1.375,
                "moderada": 1.55,
                "alta": 1.725
            }

            get = tmb * factores.get(actividad, 1.2)

            return render_template('resultado.html', tmb=tmb, get=get)
        except:
            return render_template('resultado.html', error="Error en los datos ingresados.")
        
    return render_template('formulario.html')

@app.route('/resultado')
def resultado():
    return render_template('resultado.html')

if __name__ == '__main__':
    app.run(debug=True)