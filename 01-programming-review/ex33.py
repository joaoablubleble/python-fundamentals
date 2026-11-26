dicionario_alunos = {
    1: {"nome": "marcus", "total": 59},
    2: {"nome": "joao", "total": 62},
    3: {"nome": "camila", "total": 70}
}

print("a)")
for matricula, dados in dicionario_alunos.items():
    print(f"{dados['nome']} - Nota: {dados['total']}")

print("\nb)")
print("Alunos com total maior que 60:")
for matricula, dados in dicionario_alunos.items():
    if dados["total"] > 60:
        print(dados["nome"])

print("\nc)")
print("Matriculas dos alunos:")
for matricula, dados in dicionario_alunos.items():
    print(f"Aluno: {dados['nome']} - Matricula: {matricula}")
