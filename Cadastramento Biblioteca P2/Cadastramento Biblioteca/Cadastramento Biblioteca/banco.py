# banco.py
usuarios = []

def cadastrar_usuario(nome, email, cpf, senha, telefone, endereco):
    for u in usuarios:
        if u["cpf"] == cpf:
            return False
    novo = {
        "nome": nome,
        "email": email,
        "cpf": cpf,
        "senha": senha,
        "telefone": telefone,
        "endereco": endereco,
    }
    usuarios.append(novo)
    return True

def buscar_por_cpf(cpf):
    for u in usuarios:
        if u["cpf"] == cpf:
            return u
    return None

def listar_usuarios():
    return usuarios