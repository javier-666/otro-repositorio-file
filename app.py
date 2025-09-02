from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3

app = Flask(__name__)
app.secret_key = "inventario_secret"

def get_db_connection():
    conn = sqlite3.connect('inventario.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    productos = conn.execute('SELECT * FROM productos').fetchall()
    conn.close()
    return render_template('index.html', productos=productos)

@app.route('/add', methods=('GET', 'POST'))
def add():
    if request.method == 'POST':
        nombre = request.form['nombre']
        cantidad = request.form['cantidad']
        descripcion = request.form['descripcion']
        conn = get_db_connection()
        conn.execute('INSERT INTO productos (nombre, cantidad, descripcion) VALUES (?, ?, ?)',
                     (nombre, cantidad, descripcion))
        conn.commit()
        conn.close()
        flash('Producto añadido correctamente')
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=('GET', 'POST'))
def edit(id):
    conn = get_db_connection()
    producto = conn.execute('SELECT * FROM productos WHERE id = ?', (id,)).fetchone()
    if request.method == 'POST':
        nombre = request.form['nombre']
        cantidad = request.form['cantidad']
        descripcion = request.form['descripcion']
        conn.execute('UPDATE productos SET nombre = ?, cantidad = ?, descripcion = ? WHERE id = ?',
                     (nombre, cantidad, descripcion, id))
        conn.commit()
        conn.close()
        flash('Producto actualizado')
        return redirect(url_for('index'))
    conn.close()
    return render_template('edit.html', producto=producto)

@app.route('/delete/<int:id>', methods=('POST',))
def delete(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM productos WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Producto eliminado')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)