from flask import Flask, render_template, request

app = Flask(__name__)


# Función que devuelve el porcentaje de descuento según la edad
def calcular_descuento(edad):
    if edad < 18:
        return 0
    elif edad <= 30:
        return 15
    else:
        return 25


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        # 1. Leer los datos del formulario
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        tarros = int(request.form['tarros'])

        # 2. Hacer los cálculos
        precio = 9000
        total_sin_descuento = tarros * precio
        porcentaje = calcular_descuento(edad)
        descuento = total_sin_descuento * porcentaje // 100
        total_a_pagar = total_sin_descuento - descuento

        # 3. Mostrar la página con los resultados
        return render_template('ejercicio1.html',
                               mostrar=True,
                               nombre=nombre,
                               total_sin_descuento=total_sin_descuento,
                               porcentaje=porcentaje,
                               descuento=descuento,
                               total_a_pagar=total_a_pagar)

    # Si solo entró a ver la página, se muestra el formulario vacío
    return render_template('ejercicio1.html', mostrar=False)


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        # 1. Leer los datos del formulario
        usuario = request.form['usuario']
        clave = request.form['clave']

        # 2. Revisar si el usuario y la contraseña son correctos
        if usuario == 'juan' and clave == 'admin':
            mensaje = 'Bienvenido administrador juan'
        elif usuario == 'pepe' and clave == 'user':
            mensaje = 'Bienvenido usuario pepe'
        else:
            mensaje = 'Usuario o contraseña incorrectos'

        # 3. Mostrar la página con el mensaje
        return render_template('ejercicio2.html', mensaje=mensaje)

    # Si solo entró a ver la página, se muestra el formulario sin mensaje
    return render_template('ejercicio2.html', mensaje='')


if __name__ == '__main__':
    app.run(debug=True)