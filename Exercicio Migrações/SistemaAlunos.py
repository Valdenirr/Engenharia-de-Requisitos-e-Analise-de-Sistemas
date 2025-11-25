def main():
    # Estruturas de dados equivalentes às do Java
    notas = {}          # Equivalente ao HashMap<String, Double>
    lista_nomes = []    # Equivalente ao ArrayList<String>

    while True:
        print("\n=== SISTEMA DE ALUNOS ===")
        print("1 - Adicionar aluno")
        print("2 - Listar alunos")
        print("3 - Buscar nota")
        print("0 - Sair")
        try:
            opcao = int(input("Opção: "))
        except ValueError:
            print("Opção inválida! Digite um número.")
            continue

        if opcao == 1:
            adicionar_aluno(notas, lista_nomes)
        elif opcao == 2:
            listar_alunos(notas, lista_nomes)
        elif opcao == 3:
            buscar_nota(notas)
        elif opcao == 0:
            print("Encerrando...")
            break
        else:
            print("Opção inválida!")

def adicionar_aluno(notas: dict, lista_nomes: list):
    nome = input("Nome do aluno: ").strip()
    while True:
        try:
            nota = float(input("Nota final: "))
            break
        except ValueError:
            print("Por favor, insira uma nota válida (número).")
    
    notas[nome] = nota
    lista_nomes.append(nome)
    print("Aluno cadastrado com sucesso!")

def listar_alunos(notas: dict, lista_nomes: list):
    if not lista_nomes:
        print("Nenhum aluno cadastrado.")
        return
    print("\nLista de alunos:")
    for nome in lista_nomes:
        print(f"- {nome} | Nota: {notas[nome]}")

def buscar_nota(notas: dict):
    nome = input("Nome do aluno: ").strip()
    if nome in notas:
        print(f"Nota de {nome}: {notas[nome]}")
    else:
        print("Aluno não encontrado.")

if __name__ == "__main__":
    main()