def lista_para_dicionario(lista_alunos):
    resultado = {}
    for aluno in lista_alunos:
        matricula = aluno[0]
        nome = aluno[1]
        total = aluno[5]
        
        resultado[matricula] = {
            "nome": nome,
            "total": total
        }
        
    return resultado
