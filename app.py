import os
from flask import Flask, render_template, request, redirect
from datetime import datetime

# Configuración explícita para que Vercel encuentre los templates sin perderse
directorio_actual = os.path.dirname(os.path.abspath(__file__))
directorio_templates = os.path.join(directorio_actual, 'templates')

app = Flask(__name__, template_folder=directorio_templates)

# Base de datos simulada en memoria
tramites_mock = [
    {"id": "EXP-2026-001", "tipo": "Licencia de Construcción", "estado": "aprobado", "fecha": "2026-05-10"},
    {"id": "EXP-2026-002", "tipo": "Permiso de Operación Comercial", "estado": "pendiente", "fecha": "2026-05-12"}
]


@app.route('/')
def index():
    return redirect('/login')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        if 'admin' in email.lower():
            return redirect('/dashboard-ejecutivo')
        return redirect('/dashboard-ciudadano')
    return render_template('login.html')


@app.route('/dashboard-ciudadano')
def dashboard_ciudadano():
    return render_template('ciudadano.html', tramites=tramites_mock)


@app.route('/nuevo-tramite', methods=['GET', 'POST'])
def nuevo_tramite():
    if request.method == 'POST':
        tipo_tramite = request.form.get('tipo')

        # Generar ID correlativo automático
        siguiente_numero = len(tramites_mock) + 1
        nuevo_id = f"EXP-2026-00{siguiente_numero}"
        fecha_actual = datetime.now().strftime("%Y-%m-%d")

        # Crear la estructura según el Modelo ER del proyecto
        nuevo_registro = {
            "id": nuevo_id,
            "tipo": tipo_tramite,
            "estado": "pendiente",
            "fecha": fecha_actual
        }

        # Agregar a la lista global
        tramites_mock.append(nuevo_registro)
        return redirect('/dashboard-ciudadano')

    return render_template('tramite.html')


@app.route('/dashboard-ejecutivo')
def dashboard_ejecutivo():
    # Calculamos métricas básicas para mostrar en los KPIs
    total_tramites = len(tramites_mock)
    pendientes = len([t for t in tramites_mock if t['estado'] == 'pendiente'])
    aprobados = len([t for t in tramites_mock if t['estado'] == 'aprobado'])

    return render_template('ejecutivo.html',
                           total=total_tramites,
                           pendientes=pendientes,
                           aprobados=aprobados,
                           tramites=tramites_mock)


@app.route('/auditar/<id_tramite>')
def auditar_tramite(id_tramite):
    # Buscar el trámite en la lista global
    for t in tramites_mock:
        if t['id'] == id_tramite:
            # Simulamos la resolución cambiando el estado
            if t['estado'] == 'pendiente':
                t['estado'] = 'aprobado'
            break

    # Redirigir de vuelta al panel para ver los cambios reflejados
    return redirect('/dashboard-ejecutivo')


if __name__ == '__main__':
    app.run(debug=True)