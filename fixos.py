import requests

BASE = "http://127.0.0.1:5000/api"

fixo = {
    "descricao": "Aluguel",
    "valor": 1200,
    "categoria": "Moradia",
    "dia_vencimento": 5,
}

resposta = requests.post(f"{BASE}/fixos", json=fixo)
print("Adicionar fixo:", resposta.status_code, resposta.json())
id_fixo = resposta.json()["id"]

resposta = requests.get(f"{BASE}/fixos")
print("Listar fixos:", resposta.status_code, resposta.json())

resposta = requests.get(f"{BASE}/resumo", params={"mes": "2026-12"})
print("Resumo:", resposta.status_code)
for linha in resposta.json():
    print("  ", linha)

resposta = requests.get(f"{BASE}/resumo", params={"mes": "dezembro"})
print("Mês inválido:", resposta.status_code, resposta.json())

resposta = requests.delete(f"{BASE}/fixos/{id_fixo}")
print("Excluir fixo:", resposta.status_code, resposta.json())