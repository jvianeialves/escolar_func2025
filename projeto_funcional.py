print(f"===========================================================================================")
print(f"(R) AXLsoft 2025.")
print(f"===========================================================================================")
print(f"By:José Vianei Alves")

# Tupla com os cursos disponíveis (imutáveis)
cursos = ("Matemática", "História", "Computação")

# Conjunto de disciplinas obrigatórias (não aceita repetição)
disciplinas_obrigatorias = {"Português", "Inglês", "Filosofia"}

# Dicionário de alunos (nome -> lista de notas)
alunos = {
    "Ana": [8.0, 7.5, 9.0],
    "Bruno": [6.0, 5.5, 7.0],
    "Carla": [9.5, 9.0, 8.5],
    "Diego": [4.0, 6.0, 5.0],
    "Eduarda": [7.0, 8.0, 7.5]
}

# Função para calcular média
def calcular_media(notas):
    return sum(notas) / len(notas)

# Função para mostrar informações de um aluno
def mostrar_aluno(nome):
    if nome in alunos:
        notas = alunos[nome]
        media = calcular_media(notas)
        print(f"\nAluno: {nome}")
        print(f"Notas: {notas}")
        print(f"Média: {media:.2f}")
        if media >= 7:
            print("Situação: Aprovado ")
        else:
            print("Situação: Reprovado ")
    else:
        print("Aluno não encontrado.")

# Programa Principal

print("=== Sistema Acadêmico Simples ===")
print("Cursos disponíveis:", cursos)
print("Disciplinas obrigatórias:", disciplinas_obrigatorias)

while True:
    print("\nMenu:")
    print("1 - Listar todos os alunos")
    print("2 - Consultar aluno específico")
    print("3 - Mostrar todos aprovados")
    print("4 - Mostrar todos reprovados")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print("\n--- Lista de Alunos ---")
        for nome in alunos.keys():
            print("-", nome)

    elif opcao == "2":
        nome = input("Digite o nome do aluno: ").capitalize()
        mostrar_aluno(nome)

    elif opcao == "3":
        print("\n--- Alunos Aprovados ---")
        for nome, notas in alunos.items():
            if calcular_media(notas) >= 7:
                print(nome)

    elif opcao == "4":
        print("\n--- Alunos Reprovados ---")
        for nome, notas in alunos.items():
            if calcular_media(notas) < 7:
                print(nome)

    elif opcao == "5":
        print("Encerrando o sistema...")
        break

    else:
        print("Opção inválida! Tente novamente.")