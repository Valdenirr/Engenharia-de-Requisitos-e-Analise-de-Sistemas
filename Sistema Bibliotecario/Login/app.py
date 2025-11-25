from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

@app.route("/")
def index():
    # Renderiza o HTML dentro da pasta templates
    return render_template("cadastro.html")

@app.route("/cadastrar", methods=["POST"])
def cadastrar():
    nome = request.form["nome"]
    email = request.form["email"]
    cpf = request.form["cpf"]
    senha = request.form["senha"]
    telefone = request.form["telefone"]
    endereco = request.form["endereço"]
    rg = request.form["rg"]

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO usuarios (nome, email, cpf, senha, telefone, endereco, rg)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (nome, email, cpf, senha, telefone, endereco, rg))
    conn.commit()
    conn.close()

    return f"""
    <h3>Usuário {nome} cadastrado com sucesso!</h3>
    <a href='/'>Voltar ao cadastro</a> | <a href='/usuarios'>Ver todos os usuários</a>
    """

@app.route("/usuarios")

def listar_usuarios():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()
    conn.close()
    return render_template("lista_usuarios.html", usuarios=usuarios)


if __name__ == "__main__":
    app.run(debug=True)
