import random
from datetime import datetime

from flask import Flask, flash, jsonify, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from config import Config
from models import create_user, get_user_by_username, init_db, list_alumnos, save_alumno


cursos_db = [
    {
        'id': 1,
        'nombre': 'Curso de Perfilaje',
        'descripcion': 'Domina las técnicas avanzadas de perfilaje para la evaluación y extracción de pozos.',
        'video_url': 'https://www.youtube.com/embed/ZFCvUC9qPWI',
        'pdf_url': 'pdf/programa_perfilaje.pdf',
        'opiniones': []
    },
    {
        'id': 2,
        'nombre': 'Instrumentación Industrial',
        'descripcion': 'Maneja equipos de medición, transmisores y control automatizado en plantas.',
        'video_url': 'https://www.youtube.com/embed/fH1aHqXNP-4',
        'pdf_url': 'pdf/programa_instrumentacion.pdf',
        'opiniones': []
    },
    {
        'id': 3,
        'nombre': 'Electricidad Industrial',
        'descripcion': 'Gestiona instalaciones, tableros de potencia y subestaciones eléctricas.',
        'video_url': 'https://www.youtube.com/embed/q96Pzeku64Y',
        'pdf_url': 'pdf/programa_electricidad.pdf',
        'opiniones': []
    },
    {
        'id': 4,
        'nombre': 'Automatización & PLCs',
        'descripcion': 'Programación de controladores lógicos programables y automatización de procesos.',
        'video_url': 'https://www.youtube.com/embed/ZFCvUC9qPWI',
        'pdf_url': 'pdf/programa_automatizacion.pdf',
        'opiniones': []
    },
    {
        'id': 5,
        'nombre': 'Sistemas SCADA & HMI',
        'descripcion': 'Diseño de pantallas HMI, redes industriales y supervisión remota en tiempo real.',
        'video_url': 'https://www.youtube.com/embed/fH1aHqXNP-4',
        'pdf_url': 'pdf/programa_scada.pdf',
        'opiniones': []
    },
    {
        'id': 6,
        'nombre': 'Seguridad e Higiene',
        'descripcion': 'Prevención de riesgos laborales, protocolos de trabajo seguro y normativas de campo.',
        'video_url': 'https://www.youtube.com/embed/q96Pzeku64Y',
        'pdf_url': 'pdf/programa_seguridad.pdf',
        'opiniones': []
    }
]


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    app.secret_key = Config.SECRET_KEY
    init_db()

    def api_response(data=None, message=None, status=200, error=None):
        payload = {"success": status < 400}
        if message is not None:
            payload["message"] = message
        if data is not None:
            payload["data"] = data
        if error is not None:
            payload["error"] = error
        return jsonify(payload), status

    @app.after_request
    def add_security_headers(response):
        response.headers["X-Frame-Options"] = "SAMEORIGIN"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["Content-Security-Policy"] = "default-src 'self'; img-src 'self' data: https:; frame-src https://www.openstreetmap.org; style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net https://cdnjs.cloudflare.com; script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net https://cdnjs.cloudflare.com"
        return response

    @app.errorhandler(404)
    def not_found(error):
        if request.path.startswith('/api/'):
            return api_response(error='Recurso no encontrado', status=404)
        return render_template('home.html')

    @app.errorhandler(500)
    def server_error(error):
        if request.path.startswith('/api/'):
            return api_response(error='Error interno del servidor', status=500)
        return render_template('home.html')

    def login_required(view_func):
        def wrapped(*args, **kwargs):
            if 'user' not in session:
                flash('Debes iniciar sesión para acceder a esta sección.', 'warning')
                return redirect(url_for('login'))
            return view_func(*args, **kwargs)
        wrapped.__name__ = view_func.__name__
        return wrapped

    @app.route('/')
    def home():
        return render_template('home.html')

    @app.route('/about')
    def about():
        return render_template('about.html')

    @app.route('/alumnos', methods=['GET', 'POST'])
    def alumnos():
        if request.method == 'POST':
            nombre = request.form.get('nombre', '').strip()
            correo = request.form.get('correo', '').strip()
            curso = request.form.get('curso', '').strip()

            if not nombre or not correo or not curso:
                flash('Todos los campos son obligatorios.', 'danger')
                return redirect(url_for('alumnos'))

            save_alumno(nombre, correo, curso)
            flash('Alumno guardado exitosamente.', 'success')
            return redirect(url_for('alumnos'))

        return render_template('alumnos.html', alumnos=list_alumnos())

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            username = request.form.get('username', '').strip()
            password = request.form.get('password', '')

            user = get_user_by_username(username)
            if user and check_password_hash(user['password_hash'], password):
                verification_code = str(random.randint(100000, 999999))
                session['pending_user'] = username
                session['2fa_code'] = verification_code
                print(f"[2FA] Código generado para {username}: {verification_code}")
                return redirect(url_for('verify_2fa'))

            flash('Usuario o contraseña incorrectos.', 'danger')
            return render_template('login.html', error='Credenciales incorrectas')

        return render_template('login.html')

    @app.route('/verify-2fa', methods=['GET', 'POST'])
    def verify_2fa():
        if 'pending_user' not in session:
            return redirect(url_for('login'))

        if request.method == 'POST':
            user_code = request.form.get('code', '').strip()
            if user_code == session.get('2fa_code'):
                session['user'] = session.pop('pending_user')
                session.pop('2fa_code', None)
                return redirect(url_for('cursos'))

            return render_template('verify_2fa.html', error='Código de verificación incorrecto')

        return render_template('verify_2fa.html')

    @app.route('/register', methods=['GET', 'POST'])
    def register():
        if request.method == 'POST':
            username = request.form.get('username', '').strip()
            email = request.form.get('email', '').strip()
            password = request.form.get('password', '')
            confirm_password = request.form.get('confirm_password', '')

            if not username or not email or not password:
                flash('Todos los campos son obligatorios.', 'danger')
                return redirect(url_for('login'))

            if password != confirm_password:
                flash('Las contraseñas no coinciden.', 'danger')
                return redirect(url_for('login'))

            if len(password) < 8:
                flash('La contraseña debe tener al menos 8 caracteres.', 'danger')
                return redirect(url_for('login'))

            if get_user_by_username(username):
                flash('Ese nombre de usuario ya existe.', 'warning')
                return redirect(url_for('login'))

            create_user(username, email, generate_password_hash(password))
            flash('Registro exitoso. Ahora puedes iniciar sesión.', 'success')
            return redirect(url_for('login'))

        return render_template('login.html')

    @app.route('/logout')
    def logout():
        session.clear()
        return redirect(url_for('home'))

    @app.route('/cursos')
    def cursos():
        return render_template('cursos.html', cursos=cursos_db)

    @app.route('/guardar_opinion', methods=['POST'])
    def guardar_opinion():
        curso_id = request.form.get('curso_id')
        opinion = request.form.get('opinion', '').strip()

        if curso_id and opinion:
            for curso in cursos_db:
                if curso['id'] == int(curso_id):
                    curso['opiniones'].append({
                        'alumno_nombre': session.get('user', 'Estudiante Anónimo'),
                        'opinion': opinion,
                        'fecha': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    })
                    break

        return redirect(url_for('cursos'))

    @app.route('/carrito')
    @login_required
    def carrito():
        cart_items = session.get('cart', [])
        return render_template('carrito.html', cart_items=cart_items)

    @app.route('/agregar-al-carrito', methods=['POST'])
    def add_to_cart():
        course_name = request.form.get('course_name', '').strip()
        if course_name:
            cart = session.get('cart', [])
            cart.append(course_name)
            session['cart'] = cart
        return redirect(url_for('carrito'))

    @app.route('/eliminar-del-carrito', methods=['POST'])
    def remove_from_cart():
        course_name = request.form.get('course_name', '').strip()
        cart = session.get('cart', [])
        if course_name in cart:
            cart.remove(course_name)
            session['cart'] = cart
        return redirect(url_for('carrito'))

    @app.route('/api/v1/health', methods=['GET'])
    def api_health():
        return api_response(data={'status': 'ok', 'service': 'Petrok Academy API'}, message='API disponible')

    @app.route('/api/v1/auth/register', methods=['POST'])
    def api_register_v1():
        data = request.get_json(silent=True) or {}
        username = (data.get('username') or '').strip()
        email = (data.get('email') or '').strip()
        password = data.get('password') or ''
        confirm_password = data.get('confirm_password') or ''

        if not username or not email or not password:
            return api_response(error='Todos los campos son obligatorios.', status=400)

        if password != confirm_password:
            return api_response(error='Las contraseñas no coinciden.', status=400)

        if len(password) < 8:
            return api_response(error='La contraseña debe tener al menos 8 caracteres.', status=400)

        if get_user_by_username(username):
            return api_response(error='Ese nombre de usuario ya existe.', status=409)

        user_id = create_user(username, email, generate_password_hash(password))
        return api_response(data={'user_id': user_id, 'username': username}, message='Usuario registrado correctamente.', status=201)

    @app.route('/api/v1/auth/login', methods=['POST'])
    def api_login_v1():
        data = request.get_json(silent=True) or {}
        username = (data.get('username') or '').strip()
        password = data.get('password') or ''

        user = get_user_by_username(username)
        if not user or not check_password_hash(user['password_hash'], password):
            return api_response(error='Credenciales inválidas.', status=401)

        verification_code = str(random.randint(100000, 999999))
        session['pending_user'] = username
        session['2fa_code'] = verification_code
        return api_response(data={'username': username, 'two_factor_required': True, 'code': verification_code}, message='Se requiere verificación 2FA.', status=200)

    @app.route('/api/v1/auth/verify-2fa', methods=['POST'])
    def api_verify_2fa_v1():
        if 'pending_user' not in session:
            return api_response(error='No hay una sesión pendiente.', status=401)

        data = request.get_json(silent=True) or {}
        user_code = (data.get('code') or '').strip()

        if user_code != session.get('2fa_code'):
            return api_response(error='Código de verificación incorrecto.', status=401)

        session['user'] = session.pop('pending_user')
        session.pop('2fa_code', None)
        return api_response(data={'username': session['user']}, message='Autenticación completada correctamente.', status=200)

    @app.route('/api/v1/courses', methods=['GET'])
    def api_courses_v1():
        data = [{
            'id': course['id'],
            'nombre': course['nombre'],
            'descripcion': course['descripcion'],
            'video_url': course['video_url'],
            'pdf_url': course['pdf_url'],
            'opiniones': course['opiniones']
        } for course in cursos_db]
        return api_response(data={'courses': data}, message='Cursos obtenidos correctamente.')

    @app.route('/api/v1/students', methods=['GET', 'POST'])
    def api_students_v1():
        if request.method == 'GET':
            return api_response(data={'students': list_alumnos()}, message='Lista de alumnos obtenida.')

        data = request.get_json(silent=True) or {}
        nombre = (data.get('nombre') or '').strip()
        correo = (data.get('correo') or '').strip()
        curso = (data.get('curso') or '').strip()

        if not nombre or not correo or not curso:
            return api_response(error='Nombre, correo y curso son obligatorios.', status=400)

        student_id = save_alumno(nombre, correo, curso)
        return api_response(data={'student_id': student_id}, message='Alumno guardado correctamente.', status=201)

    @app.route('/api/v1/cart', methods=['GET', 'POST'])
    def api_cart_v1():
        if 'user' not in session:
            return api_response(error='No autorizado.', status=401)

        if request.method == 'GET':
            return api_response(data={'items': session.get('cart', [])}, message='Carrito obtenido.')

        data = request.get_json(silent=True) or {}
        item = (data.get('course_name') or '').strip()
        if not item:
            return api_response(error='course_name es obligatorio.', status=400)

        cart = session.get('cart', [])
        cart.append(item)
        session['cart'] = cart
        return api_response(data={'items': cart}, message='Curso agregado al carrito.', status=200)

    @app.route('/api/cursos', methods=['GET'])
    def api_cursos():
        return jsonify({'cursos': cursos_db})

    @app.route('/api/login', methods=['POST'])
    def api_login():
        data = request.get_json(silent=True) or {}
        username = (data.get('username') or '').strip()
        password = data.get('password') or ''

        user = get_user_by_username(username)
        if not user or not check_password_hash(user['password_hash'], password):
            return api_response(error='Credenciales inválidas.', status=401)

        verification_code = str(random.randint(100000, 999999))
        session['pending_user'] = username
        session['2fa_code'] = verification_code
        return api_response(data={'message': 'Se requiere verificación 2FA.', 'code': verification_code}, status=200)

    return app


app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=Config.DEBUG)
