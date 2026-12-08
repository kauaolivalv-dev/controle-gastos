import sqlite3

NOME_BANCO = "gastos.db"


def conectar():
    conexao = sqlite3.connect(NOME_BANCO)
    conexao.row_factory = sqlite3.Row
    return conexao


def criar_tabela():
    conexao = conectar()
    conexao.execute(
        """
        CREATE TABLE IF NOT EXISTS gastos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descricao TEXT NOT NULL,
            valor REAL NOT NULL,
            categoria TEXT NOT NULL,
            data TEXT NOT NULL
        )
        """
    )
    conexao.execute(
        """
        CREATE TABLE IF NOT EXISTS gastos_fixos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descricao TEXT NOT NULL,
            valor REAL NOT NULL,
            categoria TEXT NOT NULL,
            dia_vencimento INTEGER NOT NULL
        )
        """
    )
    conexao.execute(
        """
        CREATE TABLE IF NOT EXISTS rendas (
            mes TEXT PRIMARY KEY,
            valor REAL NOT NULL
        )
        """
    )
    conexao.commit()
    conexao.close()
    
def adicionar_gasto(descricao, valor, categoria, data):
    conexao = conectar()
    conexao.execute(
        "INSERT INTO gastos (descricao, valor, categoria, data) VALUES (?, ?, ?, ?)",
        (descricao, valor, categoria, data),
    )
    conexao.commit()
    conexao.close()


def listar_gastos(mes=None):
    conexao = conectar()
    if mes:
        linhas = conexao.execute(
            "SELECT * FROM gastos WHERE substr(data, 1, 7) = ? ORDER BY data DESC, id DESC",
            (mes,),
        ).fetchall()
    else:
        linhas = conexao.execute(
            "SELECT * FROM gastos ORDER BY data DESC, id DESC"
        ).fetchall()
    conexao.close()
    return [dict(linha) for linha in linhas]

def adicionar_gasto(descricao, valor, categoria, data):
    conexao = conectar()
    cursor = conexao.execute(
        "INSERT INTO gastos (descricao, valor, categoria, data) VALUES (?, ?, ?, ?)",
        (descricao, valor, categoria, data),
    )
    conexao.commit()
    novo_id = cursor.lastrowid
    conexao.close()
    return novo_id


def editar_gasto(id_gasto, descricao, valor, categoria, data):
    conexao = conectar()
    cursor = conexao.execute(
        "UPDATE gastos SET descricao = ?, valor = ?, categoria = ?, data = ? WHERE id = ?",
        (descricao, valor, categoria, data, id_gasto),
    )
    conexao.commit()
    alterou = cursor.rowcount > 0
    conexao.close()
    return alterou

def excluir_gasto(id_gasto):
    conexao = conectar()
    cursor = conexao.execute("DELETE FROM gastos WHERE id = ?", (id_gasto,))
    conexao.commit()
    apagou = cursor.rowcount > 0
    conexao.close()
    return apagou

def adicionar_fixo(descricao, valor, categoria, dia_vencimento):
    conexao = conectar()
    cursor = conexao.execute(
        "INSERT INTO gastos_fixos (descricao, valor, categoria, dia_vencimento) VALUES (?, ?, ?, ?)",
        (descricao, valor, categoria, dia_vencimento),
    )
    conexao.commit()
    novo_id = cursor.lastrowid
    conexao.close()
    return novo_id


def listar_fixos():
    conexao = conectar()
    linhas = conexao.execute(
        "SELECT * FROM gastos_fixos ORDER BY dia_vencimento, descricao"
    ).fetchall()
    conexao.close()
    return [dict(linha) for linha in linhas]


def excluir_fixo(id_fixo):
    conexao = conectar()
    cursor = conexao.execute("DELETE FROM gastos_fixos WHERE id = ?", (id_fixo,))
    conexao.commit()
    apagou = cursor.rowcount > 0
    conexao.close()
    return apagou

def resumo_mensal(mes):
    conexao = conectar()
    usuais = conexao.execute(
        "SELECT categoria, SUM(valor) AS total FROM gastos "
        "WHERE substr(data, 1, 7) = ? GROUP BY categoria",
        (mes,),
    ).fetchall()
    fixos = conexao.execute(
        "SELECT categoria, SUM(valor) AS total FROM gastos_fixos GROUP BY categoria"
    ).fetchall()
    conexao.close()

    categorias = {}
    for linha in fixos:
        item = categorias.setdefault(linha["categoria"], {"fixos": 0, "usuais": 0})
        item["fixos"] = linha["total"]
    for linha in usuais:
        item = categorias.setdefault(linha["categoria"], {"fixos": 0, "usuais": 0})
        item["usuais"] = linha["total"]

    resumo = []
    for nome in sorted(categorias):
        fixos_cat = round(categorias[nome]["fixos"], 2)
        usuais_cat = round(categorias[nome]["usuais"], 2)
        resumo.append(
            {
                "categoria": nome,
                "fixos": fixos_cat,
                "usuais": usuais_cat,
                "total": round(fixos_cat + usuais_cat, 2),
            }
        )
    return resumo

def obter_renda(mes):
    conexao = conectar()
    linha = conexao.execute("SELECT valor FROM rendas WHERE mes = ?", (mes,)).fetchone()
    conexao.close()
    return linha["valor"] if linha else 0


def salvar_renda(mes, valor):
    conexao = conectar()
    conexao.execute(
        "INSERT INTO rendas (mes, valor) VALUES (?, ?) "
        "ON CONFLICT(mes) DO UPDATE SET valor = excluded.valor",
        (mes, valor),
    )
    conexao.commit()
    conexao.close()