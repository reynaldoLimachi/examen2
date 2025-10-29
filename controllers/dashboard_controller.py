from flask import Blueprint, render_template, session, redirect, url_for

bp = Blueprint('dashboard_controller', __name__)

@bp.route('/')
def index():
    if 'usuario' not in session:
        return redirect(url_for('auth_controller.login'))
    return render_template('dashboard/index.html', usuario=session['usuario'])
