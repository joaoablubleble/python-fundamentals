import random


def jogar_dados():
    dado1 = random.randint(1, 6)
    dado2 = random.randint(1, 6)

    soma = dado1 + dado2

    print("Dados:", dado1, "+", dado2, "=", soma)

    return soma


primeira = jogar_dados()

if primeira in [7, 11]:
    print("Natural! Você ganhou")

elif primeira in [2, 3, 12]:
    print("Craps! Você perdeu")

else:
    ponto = primeira

    print("Seu ponto é:", ponto)

    while True:
        jogada = jogar_dados()

        if jogada == ponto:
            print("Você ganhou")
            break
        elif jogada == 7:
            print("Você perdeu")
            break