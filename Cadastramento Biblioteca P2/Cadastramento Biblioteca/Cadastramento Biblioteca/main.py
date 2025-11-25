# main.py
from banco import cadastrar_usuario, buscar_por_cpf, listar_usuarios

def main():
    while True:
        print("\n" + "="*40)
        print("         SISTEMA DE CADASTRO")
        print("="*40)
        print("1. Cadastrar novo usuário")
        print("2. Buscar usuário por CPF")
        print("3. Listar todos os usuários")
        print("0. Sair")
        print("="*40)

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            print("\n--- Cadastro de Usuário ---")
            nome = input("Nome: ").strip()
            email = input("Email: ").strip()
            cpf = input("CPF: ").strip()
            senha = input("Senha: ").strip()
            telefone = input("Telefone: ").strip()
            endereco = input("Endereço: ").strip()

            sucesso = cadastrar_usuario(nome, email, cpf, senha, telefone, endereco)
            if sucesso:
                print(" Usuário cadastrado com sucesso!")
            else:
                print(" Erro: CPF já cadastrado!")

        elif opcao == "2":
            print("\n--- Buscar por CPF ---")
            cpf = input("Digite o CPF: ").strip()
            usuario = buscar_por_cpf(cpf)
            if usuario:
                print(f" Usuário encontrado:")
                print(f"Nome: {usuario['nome']}")
                print(f"Email: {usuario['email']}")
                print(f"Telefone: {usuario['telefone']}")
                print(f"Endereço: {usuario['endereco']}")
            else:
                print(" Usuário não encontrado.")

        elif opcao == "3":
            print("\n--- Lista de Usuários ---")
            usuarios = listar_usuarios()
            if not usuarios:
                print("Nenhum usuário cadastrado.")
            else:
                for i, u in enumerate(usuarios, 1):
                    print(f"\n{i}. Nome: {u['nome']}")
                    print(f"   CPF: {u['cpf']}")
                    print(f"   Email: {u['email']}")
                    print(f"   Telefone: {u['telefone']}")
                    print(f"   Endereço: {u['endereco']}")
                    print("-" * 40)

        elif opcao == "0":
            print("Encerrando Sistema!")
            break

        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()