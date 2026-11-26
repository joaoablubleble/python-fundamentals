def agrupar_vendas_por_produto(lista_vendas):
    resultado = {}
    for venda in lista_vendas:
        nome = venda[1]
        quantidade = venda[2]
        total = venda[4]
        
        if nome not in resultado:
            resultado[nome] = {
                "quantidade_total": 0,
                "valor_total": 0.0,
            }
        
        resultado[nome]["quantidade_total"] += quantidade
        resultado[nome]["valor_total"] += total

    for nome in resultado:
        media = resultado[nome]["valor_total"] / resultado[nome]["quantidade_total"]
        resultado[nome]["media_por_unidade"] = round(media, 2)

    return resultado
