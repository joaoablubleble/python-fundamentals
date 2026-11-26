def valor_pagamento(valor, dias):
    if dias == 0:
        return valor

    multa = valor * 0.03
    juros = valor * (0.001 * dias)

    return valor + multa + juros


quantidade = 0
total = 0

while True:
    valor = float(input("Valor da prestação: "))

    if valor == 0:
        break

    dias = int(input("Dias em atraso: "))

    pagamento = valor_pagamento(valor, dias)

    print("Valor a pagar:", pagamento)

    quantidade += 1
    total += pagamento

    print("\nRELATÓRIO")
    print("Quantidade:", quantidade)
    print("Total pago:", total)