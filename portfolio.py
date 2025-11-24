from flask import Flask, render_template_string

app = Flask(__name__)

# ---------------------------
#   CONFIGURAÇÕES DO SITE
# ---------------------------

perfil = {
    "nome": "Seu Nome Aqui",
    "descricao": "Estudante do 1º ano do Ensino Médio Técnico em TI. Apaixonado por tecnologia, programação e desenvolvimento de soluções.",
    "contato": "seuemail@example.com"
}

projetos = [
    {
        "titulo": "Chatbot de Basquete",
        "descricao": "Chatbot funcional criado utilizando lógica de programação e manipulação de diálogos.",
        "tecnologias": "Python",
    },
    {
        "titulo": "Bot que coleta informações sobre políticas públicas",
        "descricao": "Sistema automatizado que rastreia e coleta dados de sites governamentais sobre políticas públicas.",
        "tecnologias": "Python, Web Scraping",
    }
]

# ---------------------------
#   TEMPLATE 100% PYTHON
# ---------------------------

TEMPLATE = """
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <title>Portfólio - {{ perfil.nome }}</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #0d1117;
            color: #e6edf3;
            margin: 0;
            padding: 0;
        }
        header {
            background-color: #161b22;
            padding: 20px;
            text-align: center;
        }
        h1 { margin: 0; }
        .container {
            width: 85%;
            margin: auto;
            padding: 20px;
        }
        .projeto {
            background-color: #161b22;
            padding: 15px;
            border-radius: 10px;
            margin-bottom: 15px;
            border: 1px solid #30363d;
        }
        .projeto h2 {
            margin-top: 0;
            color: #79c0ff;
        }
        footer {
            text-align: center;
            padding: 15px;
            background-color: #161b22;
            margin-top: 20px;
            color: #8b949e;
        }
    </style>
</head>
<body>

<header>
    <h1>{{ perfil.nome }}</h1>
    <p>{{ perfil.descricao }}</p>
</header>

<div class="container">
    <h2>Projetos</h2>

    {% for p in projetos %}
    <div class="projeto">
        <h2>{{ p.titulo }}</h2>
        <p>{{ p.descricao }}</p>
        <p><strong>Tecnologias:</strong> {{ p.tecnologias }}</p>
    </div>
    {% endfor %}
</div>

<footer>
    <p>Contato: {{ perfil.contato }}</p>
</footer>

</body>
</html>
"""

# ---------------------------
#       ROTAS
# ---------------------------

@app.route("/")
def home():
    return render_template_string(TEMPLATE, perfil=perfil, projetos=projetos)


# ---------------------------
#       EXECUTAR
# ---------------------------

if __name__ == "__main__":
    app.run(debug=True)
