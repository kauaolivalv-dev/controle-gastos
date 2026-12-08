# Controle de Gastos

Aplicação web para controle de gastos pessoais. Permite cadastrar os gastos do dia a dia e os gastos fixos mensais, e mostra um resumo por categoria que soma os dois.

## Funcionalidades

- Cadastro, edição e exclusão de gastos usuais
- Cadastro e exclusão de gastos fixos (valem para todos os meses)
- Seleção do mês de referência
- Resumo mensal por categoria: fixos, usuais e total
- Validação dos dados no back-end

## Tecnologias

- Python e Flask (back-end e API REST)
- SQLite (banco de dados)
- HTML, CSS e JavaScript (front-end)

## Como executar

1. Clone o repositório:

```
git clone https://github.com/kauaolivalv-dev/controle-gastos.git
cd controle-gastos
```

2. Crie e ative o ambiente virtual (Windows PowerShell):

```
python -m venv .venv
.venv\Scripts\Activate.ps1
```

3. Instale as dependências:

```
pip install -r requirements.txt
```

4. Inicie o servidor:

```
python app.py
```

5. Abra `http://127.0.0.1:5000` no navegador. O banco de dados é criado automaticamente na primeira execução.

## Estrutura do projeto

```
app.py          rotas da API (Flask)
banco.py        acesso ao banco de dados SQLite
templates/      página HTML
static/         CSS e JavaScript
```

## Endpoints da API

| Método | Rota | Descrição |
|---|---|---|
| GET | /api/gastos?mes=AAAA-MM | Lista os gastos do mês |
| POST | /api/gastos | Cadastra um gasto |
| PUT | /api/gastos/<id> | Edita um gasto |
| DELETE | /api/gastos/<id> | Exclui um gasto |
| GET | /api/fixos | Lista os gastos fixos |
| POST | /api/fixos | Cadastra um gasto fixo |
| DELETE | /api/fixos/<id> | Exclui um gasto fixo |
| GET | /api/resumo?mes=AAAA-MM | Resumo do mês por categoria |

## Autor

Kauã Alves de Oliveira