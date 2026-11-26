def soma(a, b):
    return a + b


def subtracao(a, b):
    return a - b


def multiplicacao(a, b):
    return a * b


def divisao(a, b):
    if b == 0:
        return "Não pode dividir por zero"
    return a / b


print("1 - Soma")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")

opcao = input("Escolha a operação: ")

n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))

if opcao == "1":
    print(soma(n1, n2))

elif opcao == "2":
    print(subtracao(n1, n2))

elif opcao == "3":
    print(multiplicacao(n1, n2))

elif opcao == "4":
    print(divisao(n1, n2))

else:
    print("Opção inválida")