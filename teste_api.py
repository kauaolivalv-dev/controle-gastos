import requests

URL = "http://127.0.0.1:5000/api/gastos"

gasto = {
    "descricao": "Café",
    "valor": 8.9,
    "categoria": "Alimentação",
    "data": "2026-12-07",
}

resposta = requests.post(URL, json=gasto)
print("Adicionar:", resposta.status_code, resposta.json())
novo_id = resposta.json()["id"]

gasto["valor"] = 9.5
resposta = requests.put(f"{URL}/{novo_id}", json=gasto)
print("Editar:", resposta.status_code, resposta.json())

resposta = requests.get(URL)
print("Listar:", resposta.status_code, len(resposta.json()), "gastos")

resposta = requests.delete(f"{URL}/{novo_id}")
print("Excluir:", resposta.status_code, resposta.json())

resposta = requests.post(URL, json={"descricao": "", "valor": -1})
print("Inválido:", resposta.status_code, resposta.json())
