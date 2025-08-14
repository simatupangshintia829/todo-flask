from flask import Flask, render_template, request, redirect, url_for, g, flash
import sqlite3
import os

# Lokasi file database
APP_DB = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'todo.db')

app = Flask(__name__)
app.config['SECRET_KEY'] = 'rahasia-untuk-flash-message'  # ganti kalau mau aman

# Koneksi database
def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(APP_DB)
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

# Ambil semua data todo
def query_all_todos():
    db = get_db()
    cur = db.execute('SELECT id, title, description, category, created_at FROM todos ORDER BY created_at DESC')
    return cur.fetchall()

@app.route('/')
def index():
    todos = query_all_todos()
    return render_template('index.html', todos=todos)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        description = request.form.get('description', '').strip()
        category = request.form.get('category', '').strip()

        if not title:
            flash('Judul wajib diisi.')
            return redirect(url_for('add'))
        if category not in ('pribadi', 'riset'):
            flash('Kategori tidak valid.')
            return redirect(url_for('add'))

        db = get_db()
        db.execute('INSERT INTO todos (title, description, category) VALUES (?, ?, ?)',
                   (title, description, category))
        db.commit()
        flash('Todo berhasil ditambahkan.')
        return redirect(url_for('index'))

    return render_template('form.html', action='add', todo=None)

@app.route('/edit/<int:todo_id>', methods=['GET', 'POST'])
def edit(todo_id):
    db = get_db()
    cur = db.execute('SELECT * FROM todos WHERE id = ?', (todo_id,))
    todo = cur.fetchone()

    if not todo:
        flash('Todo tidak ditemukan.')
        return redirect(url_for('index'))

    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        description = request.form.get('description', '').strip()
        category = request.form.get('category', '').strip()

        if not title:
            flash('Judul wajib diisi.')
            return redirect(url_for('edit', todo_id=todo_id))
        if category not in ('pribadi', 'riset'):
            flash('Kategori tidak valid.')
            return redirect(url_for('edit', todo_id=todo_id))

        db.execute('UPDATE todos SET title = ?, description = ?, category = ? WHERE id = ?',
                   (title, description, category, todo_id))
        db.commit()
        flash('Todo berhasil diupdate.')
        return redirect(url_for('index'))

    return render_template('form.html', action='edit', todo=todo)

@app.route('/delete/<int:todo_id>', methods=['POST'])
def delete(todo_id):
    db = get_db()
    db.execute('DELETE FROM todos WHERE id = ?', (todo_id,))
    db.commit()
    flash('Todo berhasil dihapus.')
    return redirect(url_for('index'))

if __name__ == '__main__':
    if not os.path.exists(APP_DB):
        print("Database belum ada. Jalankan: python init_db.py")
    app.run(host='0.0.0.0', port=5000, debug=True)

