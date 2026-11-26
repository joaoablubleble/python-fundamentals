turma_computacao = {}

quantidade = int(input("Quantos alunos deseja cadastrar? "))

for i in range(quantidade):
    matricula = input("\nMatrícula do aluno: ")
    nome = input("Nome do aluno: ")
    nota = float(input("Nota do aluno: "))

    turma_computacao[matricula] = {
        "name": nome,
        "nota": nota
    }

print("\nDados da turma:\n")
print(turma_computacao)

matricula_busca = input("\nDigite a matrícula para consultar a nota: ")

if matricula_busca in turma_computacao:
    print("Nota:", turma_computacao[matricula_busca]["nota"])
else:
    print("Matrícula não encontrada.")