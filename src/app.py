from flask import Flask
import mysql.connector
import os
import time

app = Flask(__name__)

DB_HOST = os.environ.get("DB_HOST", "db")
DB_USER = os.environ.get("DB_USER", "root")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "root123")
DB_NAME = os.environ.get("DB_NAME", "practica_db")


def conectar_bd():
    """Intenta conectar a MySQL, reintentando por si el contenedor
    de la base de datos aún no ha terminado de iniciar."""
    intentos = 10
    for i in range(intentos):
        try:
            conexion = mysql.connector.connect(
                host=DB_HOST,
                user=DB_USER,
                password=DB_PASSWORD,
                database=DB_NAME
            )
            return conexion
        except mysql.connector.Error:
            time.sleep(3)
    return None


@app.route("/")
def hola_mundo():
    conexion = conectar_bd()
    if conexion and conexion.is_connected():
        conexion.close()
        estado_bd = "✅ Conectado correctamente a la base de datos MySQL"
    else:
        estado_bd = "❌ No se pudo conectar a la base de datos"

    return f"""
    <html>
      <head><title>Practica - Hola Mundo + MySQL</title></head>
      <body style="font-family: sans-serif; text-align: center; margin-top: 50px;">
        <h1>Hola Mundo 🐍</h1>
        <p>Aplicación Python (Flask) corriendo en Docker Compose</p>
        <p><strong>Estado de la base de datos:</strong> {estado_bd}</p>
      </body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
