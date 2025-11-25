# sistema_alunos_cobol.py

def main():
    NUM_ALUNOS = 5
    nomes = []
    notas = []
    total_notas = 0.0

    print("=== SISTEMA DE CADASTRO DE ALUNOS ===")

    for i in range(NUM_ALUNOS):
        nome = input(f"Digite o nome do aluno {i + 1}: ").strip()
        while True:
            try:
                nota = float(input(f"Digite a nota de {nome}: "))
                if nota < 0 or nota > 100:
                    print("Nota deve estar entre 0 e 100. Tente novamente.")
                else:
                    break
            except ValueError:
                print("Por favor, insira um número válido para a nota.")

        nomes.append(nome)
        notas.append(nota)
        total_notas += nota

    media_alunos = total_notas / NUM_ALUNOS

    print("\n=== LISTA DE ALUNOS ===")
    for i in range(NUM_ALUNOS):
        # Formatação para 2 casas decimais, como no COBOL (PIC 99V99)
        print(f"{nomes[i]} | Nota: {notas[i]:.2f}")

    print(f"Média da turma: {media_alunos:.2f}")

if __name__ == "__main__":
    main()