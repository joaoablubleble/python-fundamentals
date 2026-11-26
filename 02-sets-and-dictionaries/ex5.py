carros = []

quantidade = int(input("Quantos carros deseja cadastrar? "))

for i in range(quantidade):
    print(f"\nCadastro do carro {i + 1}")

    marca = input("Marca: ")
    modelo = input("Modelo: ")
    ano = int(input("Ano: "))
    quilometragem = int(input("Quilometragem: "))
    preco_venda = float(input("Preço de venda: "))

    carro = {
        "marca": marca,
        "modelo": modelo,
        "ano": ano,
        "quilometragem": quilometragem,
        "preco_venda": preco_venda
    }

    carros.append(carro)

print("\nLista de carros cadastrados:\n")

for carro in carros:
    print(carro)
