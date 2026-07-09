import socket
from flask import Flask, render_template, request, redirect
import pymysql

app = Flask(__name__)
hostname = socket.gethostname()

DB_HOST = "mysql-c60718c-cuentaderiva3-d2ab.g.aivencloud.com"
DB_USER = "avnadmin"
DB_PASS = "AQUI_VA_LA_CONTRASEÑA" 
DB_NAME = "defaultdb" 
DB_PORT = 24229

def get_db_connection():
    return pymysql.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASS,
        database=DB_NAME,
        port=DB_PORT,
        ssl={'ssl': {}} 
    )

try:
    conn_setup = get_db_connection()
    cur_setup = conn_setup.cursor()
    cur_setup.execute('''
        CREATE TABLE IF NOT EXISTS alumnos (
            rut VARCHAR(20) PRIMARY KEY,
            nombre VARCHAR(100) NOT NULL,
            telefono VARCHAR(20) NOT NULL
        )
    ''')
    conn_setup.commit()
    cur_setup.close()
    conn_setup.close()
    print("Tabla creada/verificada con éxito.")
except Exception as e:
    print(f"Error creando tabla: {e}")


@app.route('/')
def index():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('SELECT rut, nombre, telefono FROM alumnos;')
        alumnos = cur.fetchall()
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error de BD: {e}")
        alumnos = []
    return render_template('index.html', alumnos=alumnos, hostname=hostname)

@app.route('/guardar', methods=['POST'])
def guardar():
    rut = request.form['rut']
    nombre = request.form['nombre']
    telefono = request.form['telefono']
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        # Sentencia adaptada para MariaDB / MySQL
        cur.execute('''
            INSERT INTO alumnos (rut, nombre, telefono) VALUES (%s, %s, %s)
            ON DUPLICATE KEY UPDATE nombre = VALUES(nombre), telefono = VALUES(telefono);
        ''', (rut, nombre, telefono))
        conn.commit()
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error al guardar: {e}")
    return redirect('/')

@app.route('/eliminar/<rut>')
def eliminar(rut):
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('DELETE FROM alumnos WHERE rut = %s;', (rut,))
        conn.commit()
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error al eliminar: {e}")
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)