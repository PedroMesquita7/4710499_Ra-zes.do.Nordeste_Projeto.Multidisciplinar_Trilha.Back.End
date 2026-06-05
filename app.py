from flask import Flask, request, jsonify, send_from_directory
import csv
import os
from datetime import datetime

app = Flask(__name__)

pedidos = []
contador = 1
arquivo_csv = "pedidos.csv"

# cria planilha se não existir
if not os.path.exists(arquivo_csv):
    with open(arquivo_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Cliente", "Itens", "Total", "Pagamento", "Data"])

# rota principal
@app.route("/")
def home():
    return send_from_directory(".", "index.html")

# rota admin
@app.route("/admin")
def admin():
    return send_from_directory(".", "admin.html")

# criar pedido
@app.route("/pedido", methods=["POST"])
def criar_pedido():
    global contador

    dados = request.json

    pedido = {
        "id": contador,
        "cliente": dados["cliente"],
        "itens": dados["itens"],
        "total": dados["total"],
        "pagamento": dados["pagamento"],
        "data": datetime.now().strftime("%d/%m/%Y %H:%M")
    }

    pedidos.append(pedido)

    # salva no CSV
    with open(arquivo_csv, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            pedido["id"],
            pedido["cliente"],
            str(pedido["itens"]),
            pedido["total"],
            pedido["pagamento"],
            pedido["data"]
        ])

    contador += 1

    return jsonify(pedido)

# listar pedidos (admin)
@app.route("/pedidos")
def listar():
    return jsonify(pedidos)

# login admin
@app.route("/login", methods=["POST"])
def login():
    dados = request.json

    if dados["usuario"] == "ADMIN" and dados["senha"] == "5859@Admin#":
        return jsonify({"ok": True})
    else:
        return jsonify({"ok": False}), 401

if __name__ == "__main__":
    app.run(debug=True)