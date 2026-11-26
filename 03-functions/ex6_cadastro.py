produtos = {}


def novo_produto():
    codigo = input("Código: ")
    marca = input("Marca: ")
    modelo = input("Modelo: ")
    numeracao = int(input("Tamanho: "))
    preco_compra = float(input("Preço compra: "))
    preco_venda = float(input("Preço venda: "))
    quantidade = int(input("Quantidade: "))

    produtos.update({
        str(codigo): {
            "marca": marca,
            "modelo": modelo,
            "numeracao": numeracao,
            "preco_compra": preco_compra,
            "preco_venda": preco_venda,
            "quantidade": quantidade
        }
    })

    print("Produto cadastrado")


def listar_produtos():
    for item in produtos.items():
        print(item)
while True:
    print("\n1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        novo_produto()

    elif opcao == "2":
        listar_produtos()

    elif opcao == "3":
        break

    else:
        print("Opção inválida")
