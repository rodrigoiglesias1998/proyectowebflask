from flask import Flask, render_template, request

app = Flask(__name__)
#Pagina principal
@app.route('/')
def index():
    return render_template('index.html')
#Pagina del ejercicio 1
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    resultado = None
    promedio = None
    asistencia = None

    if request.method == 'POST':
        try:
            nota1 = float(request.form.get('nota1', 0))
            nota2 = float(request.form.get('nota2', 0))
            nota3 = float(request.form.get('nota3', 0))
            asistencia = float(request.form.get('asistencia', 0))

            promedio = round((nota1 + nota2 + nota3) / 3, 2)

            # Determinar estado de aprobación
            if promedio >= 4.0 and asistencia >= 75:
                resultado = "Aprobado"
            else:
                resultado = "Reprobado"

        except ValueError:
            resultado = "Error: Ingresa valores numéricos válidos."
            promedio = None

    return render_template('ejercicio1.html', promedio=promedio,
                           resultado=resultado, asistencia=asistencia)

#Pagina ejercicio 2
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    resultado = None

    if request.method == 'POST':
        nombre1 = request.form.get('nombre1', '')
        nombre2 = request.form.get('nombre2', '')
        nombre3 = request.form.get('nombre3', '')

        #Crear diccionario con nombres y sus longitudes
        nombres = {
            nombre1: len(nombre1),
            nombre2: len(nombre2),
            nombre3: len(nombre3)
        }

        #Encontrar el nombre con más caracteres
        max_nombre = max(nombres, key=nombres.get)
        max_longitud = nombres[max_nombre]

        resultado = (f"El nombre con mayor cantidad de caracteres es: {max_nombre}."
                     f" El nombre tiene: {max_longitud} caracteres.")

    return render_template('ejercicio2.html', resultado=resultado)
if __name__ == '__main__':
    app.run(debug=True)