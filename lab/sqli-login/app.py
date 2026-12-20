"""
LABORATÓRIO DE SEGURANÇA: CÓDIGO VULNERÁVEL DE PROPÓSITO.

Este app existe só para testar a skill `vulnerability-analysis` do DIO Agent.
Ele roda apenas na sua máquina (127.0.0.1) e não deve ser publicado nem
exposto na internet. Os usuários e as senhas são fictícios.

Como rodar:
    pip install -r requirements.txt
    python app.py
    Abra http://127.0.0.1:5000
"""

import json
import os
import sqlite3
from datetime import datetime

from flask import Flask, request, render_template_string
from markupsafe import escape

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__)
app.config["SECRET_KEY"] = "dio-lab-segredo-123"
app.config["DB_PATH"] = os.path.join(BASE_DIR, "lab.db")
app.config["LOG_PATH"] = os.path.join(BASE_DIR, "logs", "auth.log")

PAGINA = """
<!doctype html>
<title>Login do laboratório</title>
<h1>Login</h1>
<form method="post" action="/login">
  <label>Usuário <input name="username"></label><br>
  <label>Senha <input name="password" type="password"></label><br>
  <button type="submit">Entrar</button>
</form>
{% if mensagem %}<p>{{ mensagem }}</p>{% endif %}
"""


def conectar():
    return sqlite3.connect(app.config["DB_PATH"])


def criar_banco():
    """Cria o banco com dois usuários fictícios."""
    with conectar() as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS users ("
            "id INTEGER PRIMARY KEY, username TEXT UNIQUE, password TEXT)"
        )
        conn.execute(
            "INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)",
            ("admin", "admin123"),
        )
        conn.execute(
            "INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)",
            ("ana", "ana@2026"),
        )


def registrar_login(username, resultado):
    """Grava uma linha no log de autenticação. Nunca grava a senha.

    Formato: data_hora_iso ip=<ip> user=<usuário entre aspas> result=<success|failure|error>
    O usuário passa por json.dumps para neutralizar quebras de linha e aspas.
    """
    os.makedirs(os.path.dirname(app.config["LOG_PATH"]), exist_ok=True)
    agora = datetime.now().astimezone().isoformat(timespec="seconds")
    ip = request.remote_addr or "-"
    linha = f"{agora} ip={ip} user={json.dumps(username)} result={resultado}\n"
    with open(app.config["LOG_PATH"], "a", encoding="utf-8") as arquivo:
        arquivo.write(linha)


@app.get("/")
def inicio():
    return render_template_string(PAGINA)


@app.post("/login")
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    consulta = (
        "SELECT id, username FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )

    try:
        with conectar() as conn:
            usuario = conn.execute(consulta).fetchone()
    except sqlite3.Error as erro:
        registrar_login(username, "error")
        return f"Erro no banco: {escape(erro)}<br>Consulta: {escape(consulta)}", 500

    if usuario:
        registrar_login(username, "success")
        return render_template_string(PAGINA, mensagem=f"Bem-vindo, {usuario[1]}!")

    registrar_login(username, "failure")
    return render_template_string(PAGINA, mensagem="Usuário ou senha inválidos."), 401


criar_banco()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
