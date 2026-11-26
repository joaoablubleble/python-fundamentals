def gravar(nome, idade):
    arquivo = open("usuarios.txt", "a")

    arquivo.write(f"Nome: {nome} | Idade: {idade}\n")

    arquivo.close()

    print("Dados gravados com sucesso")


nome = input("Digite o nome: ")
idade = input("Digite a idade: ")

gravar(nome, idade)
