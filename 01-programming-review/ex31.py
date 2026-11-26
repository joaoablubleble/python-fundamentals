import processador_vendas

vendas_lista = [
    [101, "Notebook", 3, 2500.00, 7500.00],
    [102, "Mouse", 10, 45.50, 455.00],
    [103, "Teclado", 5, 120.00, 600.00],
    [104, "Monitor", 2, 1800.00, 3600.00],
    [105, "Notebook", 1, 2500.00, 2500.00],
]

resultado = processador_vendas.agrupar_vendas_por_produto(vendas_lista)

print("{")
for produto, dados in resultado.items():
    print(f"  '{produto}': {dados},")
print("}")
