import sqlite3

conn = sqlite3.connect('inventario.db')
c = conn.cursor()

c.execute('''
CREATE TABLE productos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    cantidad INTEGER NOT NULL,
    descripcion TEXT
)
''')

conn.commit()
conn.close()
print("Base de datos inicializada.")