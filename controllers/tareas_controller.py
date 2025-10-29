from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from models.database import get_db_connection
#from models import db, Tarea

bp = Blueprint('tareas_controller', __name__)

def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('auth_controller.login'))
        return f(*args, **kwargs)
    return decorated_function

@bp.route('/')
@login_required
def index():
    conn = get_db_connection()
    tareas = conn.execute('SELECT * FROM tasks WHERE user_id = ? ORDER BY created_at DESC', 
                          (session['user_id'],)).fetchall()
    conn.close()
    return render_template('tareas/list.html', tareas=tareas)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        conn = get_db_connection()
        conn.execute('INSERT INTO tasks (title, description, user_id) VALUES (?, ?, ?)', 
                     (title, description, session['user_id']))
        conn.commit()
        conn.close()
        flash('Tarea agregada correctamente.')
        return redirect(url_for('tareas_controller.index'))
    return render_template('tareas/add.html')

@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    conn = get_db_connection()
    tarea = conn.execute('SELECT * FROM tasks WHERE id = ? AND user_id = ?', (id, session['user_id'])).fetchone()
    if not tarea:
        flash('Tarea no encontrada.')
        return redirect(url_for('tareas_controller.index'))

    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        conn.execute('UPDATE tasks SET title = ?, description = ? WHERE id = ?', 
                     (title, description, id))
        conn.commit()
        conn.close()
        flash('Tarea actualizada correctamente.')
        return redirect(url_for('tareas_controller.index'))

    conn.close()
    return render_template('tareas/edit.html', tarea=tarea)

@bp.route('/delete/<int:id>')
@login_required
def delete(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM tasks WHERE id = ? AND user_id = ?', (id, session['user_id']))
    conn.commit()
    conn.close()
    flash('Tarea eliminada correctamente.')
    return redirect(url_for('tareas_controller.index'))

@bp.route('/complete/<int:id>')
@login_required
def complete(id):
    conn = get_db_connection()
    conn.execute('UPDATE tasks SET completed = 1 WHERE id = ? AND user_id = ?', (id, session['user_id']))
    conn.commit()
    conn.close()
    flash('Tarea marcada como completada.')
    return redirect(url_for('tareas_controller.index'))

