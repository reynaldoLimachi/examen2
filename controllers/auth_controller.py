from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from models.database import get_db_connection

bp = Blueprint('auth_controller', __name__)

@bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        conn.close()

        if user and check_password_hash(user['password_hash'], password):
            session['user_id'] = user['id']
            session['usuario'] = user['username']
            flash('Bienvenido, ' + user['username'])
            return redirect(url_for('dashboard_controller.index'))
        else:
            flash('Usuario o contraseña incorrectos.')
    return render_template('auth/login.html')

@bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = generate_password_hash(request.form['password'])

        conn = get_db_connection()
        try:
            conn.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)', (username, password))
            conn.commit()
            flash('Usuario registrado con éxito. Inicia sesión.')
            return redirect(url_for('auth_controller.login'))
        except:
            flash('El nombre de usuario ya existe.')
        finally:
            conn.close()
    return render_template('auth/register.html')

@bp.route('/logout')
def logout():
    session.clear()
    flash('Sesión cerrada correctamente.')
    return redirect(url_for('auth_controller.login'))
