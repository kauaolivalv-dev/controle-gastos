import threading
import webbrowser

from waitress import serve

from app import app

ENDERECO = "http://127.0.0.1:5000"

if __name__ == "__main__":
    threading.Timer(1.5, lambda: webbrowser.open(ENDERECO)).start()
    print(f"Controle de Gastos rodando em {ENDERECO}")
    print("Feche esta janela para encerrar o programa.")
    serve(app, host="127.0.0.1", port=5000)