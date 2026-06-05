from flask import Flask, render_template, request, redirect
from db import get_db_connection

app = Flask(__name__)

@app.route("/")
def index():
    conn = get_db_connection()
    usuarios = conn.execute("SELECT * FROM usuarios").fetchall()
    conn.close()
    return render_template("index.html", usuarios=usuarios)

@app.route("/registrar", methods=["POST"])
def registrar():
    nombre = request.form["nombre"]
    correo = request.form["correo"]

    conn = get_db_connection()
    conn.execute("INSERT INTO usuarios (nombre, correo) VALUES (?, ?)", (nombre, correo))
    conn.commit()
    conn.close()

    return redirect("/")
