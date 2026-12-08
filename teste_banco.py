from banco import criar_tabela, adicionar_gasto, listar_gastos

criar_tabela()
adicionar_gasto("Almoço", 34.5, "Alimentação", "2026-12-07")
adicionar_gasto("Ônibus", 5.5, "Transporte", "2026-12-07")

for gasto in listar_gastos():
    print(gasto["id"], gasto["descricao"], gasto["valor"], gasto["categoria"], gasto["data"])