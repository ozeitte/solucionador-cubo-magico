from flask import Flask, render_template, request, jsonify

from entrada import para_kociemba
from solver import resolver

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/resolver", methods=["POST"])
def resolver_cubo():
    dados = request.get_json()

    faces = {}
    for nome, letras in dados.items():
        faces[nome] = "".join(letras)

    try:
        estado = para_kociemba(faces)
    except ValueError as erro:
        return jsonify({"erro": str(erro)})

    movimentos = resolver(estado)

    if movimentos is None:
        return jsonify({"erro": "Esse cubo é impossível de resolver. Confira as cores."})

    return jsonify({"movimentos": movimentos})


if __name__ == "__main__":
    app.run(debug=True)