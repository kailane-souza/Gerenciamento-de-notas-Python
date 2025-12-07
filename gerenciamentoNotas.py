dados_alunos = {}
N = int(input("Quantos alunos deseja cadastrar? "))

for i in range(N):
    print(f"\nCadastro do aluno {i + 1}:")
    nome = input("Nome do aluno: ")
    n1 = float(input("Nota 1: "))
    n2 = float(input("Nota 2: "))

    dados_alunos[nome] = [n1, n2]

print("\n===== RESULTADOS =====\n")

for nome, notas in dados_alunos.items():
    n1, n2 = notas
    media = (n1 + n2) / 2

    if media >= 60:
        situacao = "Aprovado"
    elif media >= 30:
        situacao = "Recuperação"
    else:
        situacao = "Reprovado"

    print(f"Aluno: {nome}")
    print(f"Notas: {n1}, {n2}")
    print(f"Média: {media:.2f}")
    print(f"Situação: {situacao}")
    print("---------------------------")
