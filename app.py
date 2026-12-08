from datetime import datetime

from flask import Flask, jsonify, render_template, request

from banco import (
    criar_tabela,
    adicionar_gasto,
    listar_gastos,
    editar_gasto,
    excluir_gasto,
    adicionar_fixo,
    listar_fixos,
    excluir_fixo,
    resumo_mensal,
    obter_renda,
    salvar_renda,
)

app = Flask(__name__)
app.json.ensure_ascii = False
criar_tabela()


def ler_dados_do_gasto():
    dados = request.get_json(silent=True)
    if not isinstance(dados, dict):
        return None

    descricao = str(dados.get("descricao", "")).strip()
    categoria = str(dados.get("categoria", "")).strip()
    data = str(dados.get("data", "")).strip()

    try:
        valor = float(dados.get("valor"))
        datetime.strptime(data, "%Y-%m-%d")
    except (TypeError, ValueError):
        return None

    if not descricao or not categoria or valor <= 0:
        return None

    return descricao, valor, categoria, data

def mes_valido(mes):
    try:
        datetime.strptime(mes, "%Y-%m")
        return True
    except (TypeError, ValueError):
        return False


def ler_dados_do_fixo():
    dados = request.get_json(silent=True)
    if not isinstance(dados, dict):
        return None

    descricao = str(dados.get("descricao", "")).strip()
    categoria = str(dados.get("categoria", "")).strip()

    try:
        valor = float(dados.get("valor"))
        dia = int(dados.get("dia_vencimento"))
    except (TypeError, ValueError):
        return None

    if not descricao or not categoria or valor <= 0 or not 1 <= dia <= 31:
        return None

    return descricao, valor, categoria, dia

def ler_renda():
    dados = request.get_json(silent=True)
    if not isinstance(dados, dict):
        return None

    mes = str(dados.get("mes", "")).strip()

    try:
        valor = float(dados.get("valor"))
    except (TypeError, ValueError):
        return None

    if not mes_valido(mes) or not 0 <= valor < 1e12:
        return None

    return mes, valor
@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/api/ping")
def ping():
    return jsonify({"status": "ok"})


@app.route("/api/gastos", methods=["GET"])
def api_listar():
    mes = request.args.get("mes")
    if mes is not None and not mes_valido(mes):
        return jsonify({"erro": "Mês inválido. Use AAAA-MM"}), 400
    return jsonify(listar_gastos(mes))

@app.route("/api/gastos", methods=["POST"])
def api_adicionar():
    dados = ler_dados_do_gasto()
    if dados is None:
        return jsonify({"erro": "Dados inválidos"}), 400
    novo_id = adicionar_gasto(*dados)
    return jsonify({"id": novo_id}), 201


@app.route("/api/gastos/<int:id_gasto>", methods=["PUT"])
def api_editar(id_gasto):
    dados = ler_dados_do_gasto()
    if dados is None:
        return jsonify({"erro": "Dados inválidos"}), 400
    if not editar_gasto(id_gasto, *dados):
        return jsonify({"erro": "Gasto não encontrado"}), 404
    return jsonify({"id": id_gasto})


@app.route("/api/gastos/<int:id_gasto>", methods=["DELETE"])
def api_excluir(id_gasto):
    if not excluir_gasto(id_gasto):
        return jsonify({"erro": "Gasto não encontrado"}), 404
    return jsonify({"id": id_gasto})

@app.route("/api/fixos", methods=["GET"])
def api_listar_fixos():
    return jsonify(listar_fixos())


@app.route("/api/fixos", methods=["POST"])
def api_adicionar_fixo():
    dados = ler_dados_do_fixo()
    if dados is None:
        return jsonify({"erro": "Dados inválidos"}), 400
    novo_id = adicionar_fixo(*dados)
    return jsonify({"id": novo_id}), 201


@app.route("/api/fixos/<int:id_fixo>", methods=["DELETE"])
def api_excluir_fixo(id_fixo):
    if not excluir_fixo(id_fixo):
        return jsonify({"erro": "Gasto fixo não encontrado"}), 404
    return jsonify({"id": id_fixo})

@app.route("/api/resumo", methods=["GET"])
def api_resumo():
    mes = request.args.get("mes")
    if not mes_valido(mes):
        return jsonify({"erro": "Mês inválido. Use AAAA-MM"}), 400
    return jsonify(resumo_mensal(mes))

@app.route("/api/renda", methods=["GET"])
def api_obter_renda():
    mes = request.args.get("mes")
    if not mes_valido(mes):
        return jsonify({"erro": "Mês inválido. Use AAAA-MM"}), 400
    return jsonify({"mes": mes, "valor": obter_renda(mes)})

@app.route("/api/renda", methods=["PUT"])
def api_salvar_renda():
    dados = ler_renda()
    if dados is None:
        return jsonify({"erro": "Dados inválidos"}), 400
    salvar_renda(*dados)
    return jsonify({"mes": dados[0], "valor": dados[1]})

if __name__ == "__main__":
    app.run(debug=True)