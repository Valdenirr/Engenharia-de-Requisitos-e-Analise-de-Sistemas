
from collections import Counter

def ler_opcoes():

    return ["Candidato A", "Candidato B", "Candidato C"]

def imprimir_menu(opcoes):
    print("\n=== SISTEMA DE VOTAÇÃO ===")
    for i, o in enumerate(opcoes, start=1):
        print(f"{i} - {o}")
    print("B - Voto em BRANCO")
    print("0 - Encerrar votação e mostrar resultados")

def procesar_voto(entrada, opcoes, contador):

    e = entrada.strip()
    if e == '0':
        return False, "Encerrando votação."
    if e.upper() == 'B':
        contador['Branco'] += 1
        return True, "Voto em branco computado."
    try:
        idx = int(e)
        if 1 <= idx <= len(opcoes):
            contador[opcoes[idx-1]] += 1
            return True, "Voto computado."
        else:
            contador['Nulo'] += 1
            return True, "Entrada fora do intervalo: registrado como NULO."
    except ValueError:
        contador['Nulo'] += 1
        return True, "Entrada inválida: registrado como NULO."

def menu_votacao(opcoes):
    contador = Counter()
    total = 0
    while True:
        imprimir_menu(opcoes)
        entrada = input("Digite sua escolha: ").strip()
        continua, msg = procesar_voto(entrada, opcoes, contador)
        if not continua:
            break
        total += 1
        print(msg)
    return contador, total

def mostrar_resultados(contador, total):
    print("\n=== RESULTADOS FINAIS ===")
    if total == 0:
        print("Nenhum voto computado.")
        return
    for chave, qtd in contador.items():
        perc = (qtd / total) * 100 if total > 0 else 0
        print(f"{chave}: {qtd} voto(s) — {perc:.2f}%")
    print(f"Total de votos (inclui brancos/nulos): {total}")

def main():
    opcoes = ler_opcoes()
    contador, total = menu_votacao(opcoes)
    mostrar_resultados(contador, total)

if __name__ == "__main__":
    main()
