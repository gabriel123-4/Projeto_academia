from flask import *

import sqlite3

app = Flask(__name__)


# CONEXÃO SQLITE

def conectar():

    conn = sqlite3.connect(
        "academia.db"
    )

    conn.row_factory = sqlite3.Row

    return conn



# LOGIN

@app.route("/")

def login():

    return render_template(
        "login.html"
    )



# FAZER LOGIN

@app.route(
"/fazer_login",
methods=["POST"]
)

def fazer_login():

    email = request.form["email"]

    senha = request.form["senha"]

    conn = conectar()

    cursor = conn.cursor()

    cursor.execute(""" SELECT * FROM login WHERE email=? AND senha=?

    """,

    (

    email,

    senha

    )

    )

    usuario = cursor.fetchone()

    conn.close()


    if usuario:

        return redirect(
            "/dashboard"
        )

    else:

        return redirect(
            "/"
        )



# DASHBOARD

@app.route("/dashboard")
def dashboard():

    conn = conectar()

    cursor = conn.cursor()

    # Total de clientes
    cursor.execute(
        "SELECT COUNT(*) FROM clientes"
    )

    total_clientes = cursor.fetchone()[0]

    # Total de produtos
    cursor.execute(
        "SELECT COUNT(*) FROM produtos"
    )

    total_produtos = cursor.fetchone()[0]

    # Total de vendas
    cursor.execute(
        "SELECT COUNT(*) FROM vendas"
    )

    total_vendas = cursor.fetchone()[0]

    # Receita total
    cursor.execute(
        "SELECT COALESCE(SUM(valor_total),0) FROM vendas"
    )

    receita_total = cursor.fetchone()[0]

    conn.close()

    return render_template(

        "dashboard.html",

        total_clientes=total_clientes,

        total_produtos=total_produtos,

        total_vendas=total_vendas,

        receita_total=receita_total

    )


# CLIENTES

@app.route("/clientes")

def clientes():

    conn = conectar()

    cursor = conn.cursor()

    cursor.execute("""

    SELECT *

    FROM clientes

    """)

    clientes = cursor.fetchall()

    conn.close()

    return render_template(

        "clientes.html",

        clientes=clientes

    )



# ADICIONAR CLIENTE

@app.route(
"/add_cliente",
methods=["POST"]
)

def add_cliente():

    nome = request.form["nome"]

    telefone = request.form["telefone"]

    email = request.form["email"]

    plano = request.form["plano"]

    conn = conectar()

    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO clientes(

    nome,
    telefone,
    email,
    plano_id

    )

    VALUES(
    ?,?,?,?
    )

    """,

    (

    nome,
    telefone,
    email,
    plano

    )

    )

    conn.commit()

    conn.close()

    return redirect(
        "/clientes"
    )



# EXCLUIR CLIENTE

@app.route(
"/delete/<int:id>"
)

def delete(id):

    conn = conectar()

    cursor = conn.cursor()

    cursor.execute(

    """

    DELETE FROM clientes

    WHERE id=?

    """,

    (id,)

    )

    conn.commit()

    conn.close()

    return redirect(
        "/clientes"
    )



# PRODUTOS

@app.route("/produtos")
def produtos():

    conn = conectar()

    cursor = conn.cursor()

    cursor.execute(""" SELECT * FROM produtos """)

    produtos = cursor.fetchall()

    conn.close()

    return render_template(

        "produtos.html",

        produtos=produtos

    )

# ADICIONAR PRODUTO


@app.route("/add_produto", methods=["POST"])

def add_produto():

    nome = request.form["nome"]

    preco = request.form["preco"]

    categoria = request.form["categoria"]

    descricao = request.form["descricao"]

    quantidade_estoque = request.form["quantidade_estoque"]

    conn = conectar()

    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO produtos(

    nome,
    preco,
    categoria,
    descricao,
    quantidade_estoque

    )

    VALUES(?,?,?,?,?)

    """,

    (

    nome,
    preco,
    categoria,
    descricao,
    quantidade_estoque

    )

    )

    conn.commit()

    conn.close()

    return redirect("/produtos")


# EXCLUIR PRODUTO


@app.route(
"/delete_produto/<int:id>"
)

def delete_produto(id):

    conn = conectar()

    cursor = conn.cursor()

    cursor.execute(

    """

    DELETE FROM produtos

    WHERE id=?

    """,

    (id,)

    )

    conn.commit()

    conn.close()

    return redirect(
        "/produtos"
    )


# USUARIO

@app.route("/usuario")

def usuario():

    return render_template(
        "usuario.html"
    )



# VENDAS

@app.route("/vendas")
def vendas():

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT
        vendas.id,
        vendas.aluno_id,
        clientes.nome AS cliente_nome,
        vendas.data_venda,
        vendas.valor_total,
        vendas.forma_pagamento

    FROM vendas

    LEFT JOIN clientes

    ON vendas.aluno_id = clientes.id

    ORDER BY vendas.id DESC

    """)

    vendas = cursor.fetchall()

    cursor.execute("SELECT * FROM clientes")
    clientes = cursor.fetchall()

    conn.close()

    return render_template(
        "vendas.html",
        vendas=vendas,
        clientes=clientes
    )

# ADICIONAR VENDA
@app.route(
    "/add_venda",
    methods=["POST"]
)
def add_venda():

    aluno_id = request.form["aluno_id"]

    valor_total = request.form["valor_total"]

    data_venda = request.form["data_venda"]

    forma_pagamento = request.form["forma_pagamento"]

    conn = conectar()

    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO vendas(

        aluno_id,
        data_venda,
        valor_total,
        forma_pagamento

    )

    VALUES(?,?,?,?)

    """,

    (

        aluno_id,
        data_venda,
        valor_total,
        forma_pagamento

    )

    )

    conn.commit()

    conn.close()

    return redirect("/vendas")


# EXCLUIR VENDA

@app.route(
    "/delete_venda/<int:id>"
)
def delete_venda(id):

    conn = conectar()

    cursor = conn.cursor()

    cursor.execute("""

    DELETE FROM vendas

    WHERE id=?

    """,

    (id,)

    )

    conn.commit()

    conn.close()

    return redirect("/vendas")




if __name__ == "__main__":

    app.run(
        debug=True
    )