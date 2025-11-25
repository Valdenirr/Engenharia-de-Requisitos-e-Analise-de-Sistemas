MAX_FUNCIONARIOS = 100
funcionarios = []

def main():
    while True:
        print("\n=== SISTEMA DE FUNCIONÁRIOS ===")
        print("1 - Adicionar funcionário")
        print("2 - Listar funcionários")
        print("3 - Buscar funcionário")
        print("0 - Sair")
        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Opção inválida! Digite um número.")
            continue

        if opcao == 1:
            adicionar_funcionario()
        elif opcao == 2:
            listar_funcionarios()
        elif opcao == 3:
            buscar_funcionario()
        elif opcao == 0:
            print("Encerrando...")
            break
        else:
            print("Opção inválida!")

def adicionar_funcionario():
    if len(funcionarios) >= MAX_FUNCIONARIOS:
        print("Limite atingido!")
        return

    nome = input("Nome: ").strip()
    cargo = input("Cargo: ").strip()

    while True:
        try:
            salario = float(input("Salário: "))
            if salario < 0:
                print("Salário não pode ser negativo. Tente novamente.")
                continue
            break
        except ValueError:
            print("Por favor, insira um valor numérico válido para o salário.")

    funcionarios.append({
        "nome": nome,
        "cargo": cargo,
        "salario": salario
    })
    print("Funcionário cadastrado!")

def listar_funcionarios():
    if not funcionarios:
        print("Nenhum funcionário cadastrado.")
        return

    print("\nLista de funcionários:")
    for i, f in enumerate(funcionarios, start=1):
        print(f"{i}) {f['nome']} - {f['cargo']} - R$ {f['salario']:.2f}")

def buscar_funcionario():
    nome_busca = input("Nome do funcionário: ").strip()
    for f in funcionarios:
        if f["nome"].lower() == nome_busca.lower():  # Busca case-insensitive (melhoria)
            print(f"Cargo: {f['cargo']} | Salário: R$ {f['salario']:.2f}")
            return
    print("Funcionário não encontrado.")

if __name__ == "__main__":
    main()