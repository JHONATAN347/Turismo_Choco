from flask import Flask, render_template, request, redirect, url_for
from flask_mysqldb import MySQL

app = Flask(__name__)

# Configuración MySQL
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''   # Déjalo vacío si XAMPP no tiene contraseña
app.config['MYSQL_DB'] = 'turismo_choco'

mysql = MySQL(app)

# Página principal
@app.route('/')
def inicio():
    return render_template('index.html')

# Registro
@app.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        nombre = request.form['nombre']
        correo = request.form['correo']
        password = request.form['password']

        cursor = mysql.connection.cursor()
        cursor.execute(
            "INSERT INTO usuarios(nombre, correo, password) VALUES (%s, %s, %s)",
            (nombre, correo, password)
        )
        mysql.connection.commit()
        cursor.close()

        return redirect(url_for('login'))

    return render_template('registro.html')

# Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        correo = request.form['correo']
        password = request.form['password']

        cursor = mysql.connection.cursor()
        cursor.execute(
            "SELECT * FROM usuarios WHERE correo=%s AND password=%s",
            (correo, password)
        )
        usuario = cursor.fetchone()
        cursor.close()

        if usuario:
            if usuario[4] == 'admin':
                return redirect(url_for('admin'))
            else:
                return redirect(url_for('usuario'))

        return "Correo o contraseña incorrectos"

    return render_template('login.html')

# Panel usuario
@app.route('/usuario')
def usuario():
    return render_template('usuario.html')

# Panel administrador
@app.route('/admin')
def admin():
    return render_template('admin.html')

# Destinos
@app.route('/destinos')
def destinos():
    return render_template('destinos.html')

if __name__ == '__main__':
    app.run(debug=True) 
    