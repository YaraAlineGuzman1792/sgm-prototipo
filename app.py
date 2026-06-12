from flask import Flask, render_template, request, redirect, url_redirect

app = Flask(__name__)

# Datos simulados para el prototipo
tramites_mock = [
    {"id": "EXP-2026-001", "tipo": "Licencia de Construcción", "estado": "aprobado", "fecha": "2026-05-10"},
    {"id": "EXP-2026-002", "tipo": "Permiso de Operación", "estado": "pendiente", "fecha": "2026-05-12"}
]

@app.route('/')
def index():
    return redirect('/login')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Simulación: Si entra como admin, va al dashboard ejecutivo, si no, al ciudadano
        email = request.form.get('email')
        if 'admin' in email:
            return redirect('/dashboard-ejecutivo')
        return redirect('/dashboard-ciudadano')
    return render_template('login.html')

@app.route('/dashboard-ciudadano')
def dashboard_ciudadano():
    return render_template('ciudadano.html', tramites=tramites_mock)

@app.route('/nuevo-tramite', methods=['GET', 'POST'])
def nuevo_tramite():
    if request.method == 'POST':
        # Simulamos guardar el trámite
        return redirect('/dashboard-ciudadano')
    return render_template('tramite.html')

@app.route('/dashboard-ejecutivo')
def dashboard_ejecutivo():
    return "<h1>Dashboard Ejecutivo SGM</h1><p>Vista en construcción para la fase 2 del prototipo.</p>"

# Vercel requiere que la app se llame 'app' para Serverless Functions
if __name__ == '__main__':
    app.run(debug=True)