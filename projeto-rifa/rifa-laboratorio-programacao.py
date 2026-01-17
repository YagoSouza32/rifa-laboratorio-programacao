import json
import os
import random

# region VARIÁVEIS GLOBAIS
ARQUIVO_RIFA = "base-dados.json"
NUMERO_INICIAL = 1
NUMERO_FINAL = 50

# endregion

# region INTERFACE E MENU
def main():
    inicializar_rifa()

    while True:
        exibir_menu()
        opcao = int(input("Escolha uma opção: "))
        processar_opcao(opcao)

        if opcao == 0:
            break

def exibir_menu():
    print("\n=== SISTEMA DE RIFA ===")
    print("1 - Listar números comprados")
    print("2 - Pesquisar números por nome")
    print("3 - Excluir uma compra")
    print("4 - Criar nova compra")
    print("5 - Sortear número")
    print("6 - Reiniciar rifa")
    print("0 - Sair")

def processar_opcao(opcao):
    match opcao:
        case 1:
            listar_numeros_comprados()
        case 2:
            pesquisar_por_nome()
        case 3:
            excluir_compra()
        case 4:
            criar_compra()
        case 5:
            sortear()
        case 6:
            reiniciar_rifa()
        case 0:
            print("Saindo do sistema...")
        case _:
            print("Opção inválida!")

# endregion

# region DEFINIÇÃO DE FUNÇÕES
def inicializar_rifa():
    if not os.path.exists(ARQUIVO_RIFA):
        rifa = []

        for numero in range(NUMERO_INICIAL, NUMERO_FINAL+1):
            rifa.append({
                "numero": numero,
                "ganhador": None
            })

        with open(ARQUIVO_RIFA, "w", encoding="utf-8") as arquivo:
            json.dump(rifa, arquivo, indent=4, ensure_ascii=False)

def salvar_rifa(rifa):
    with open(ARQUIVO_RIFA, "w", encoding="utf-8") as arquivo:
        json.dump(rifa, arquivo, indent=4, ensure_ascii=False)

def carregar_rifa():
    with open(ARQUIVO_RIFA, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)

def listar_numeros_comprados():
    rifa = carregar_rifa()

    print("\n=== NÚMEROS COMPRADOS ===")

    encontrou = False
    for item in rifa:
        if item["ganhador"] is not None:
            print(f"Número {item['numero']:02d} - Comprador: {item['ganhador']}")
            encontrou = True

    if not encontrou:
        print("Nenhum número foi comprado ainda.")

def pesquisar_por_nome():
    rifa = carregar_rifa()

    nome = input("Digite o nome do comprador: ").strip()

    print(f"\n=== NÚMEROS COMPRADOS POR {nome.upper()} ===")

    numeros_encontrados = []

    for item in rifa:
        if item["ganhador"] is not None and item["ganhador"].lower() == nome.lower():
            numeros_encontrados.append(item["numero"])

    if numeros_encontrados:
        for numero in numeros_encontrados:
            print(f"Número {numero:02d}")
    else:
        print("Nenhum número encontrado para esse nome.")

def excluir_compra():
    rifa = carregar_rifa()

    try:
        numero = int(input("Digite o número da rifa que deseja excluir (1 a 50): "))
    except ValueError:
        print("Número inválido.")
        return

    if numero < NUMERO_INICIAL or numero > NUMERO_FINAL:
        print("Número fora do intervalo da rifa.")
        return

    for item in rifa:
        if item["numero"] == numero:
            if item["ganhador"] is None:
                print("Esse número ainda não foi comprado.")
                return

            print(f"Número {numero:02d} está comprado por {item['ganhador']}.")
            confirmacao = input("Confirma a exclusão? (s/n): ").lower()

            if confirmacao == "s":
                item["ganhador"] = None
                salvar_rifa(rifa)
                print("Compra excluída com sucesso.")
            else:
                print("Exclusão cancelada.")
            return

def criar_compra():
    rifa = carregar_rifa()

    nome = input("Digite o nome do comprador: ").strip()

    if not nome:
        print("Nome não pode ser vazio.")
        return

    print("\nNúmeros disponíveis:")
    numeros_disponiveis = []

    for item in rifa:
        if item["ganhador"] is None:
            numeros_disponiveis.append(item["numero"])

    if not numeros_disponiveis:
        print("Não há números disponíveis para compra.")
        return

    for numero in numeros_disponiveis:
        print(f"{numero:02d}", end="  ")
    print()

    try:
        numero_escolhido = int(input("\nDigite o número desejado: "))
    except ValueError:
        print("Número inválido.")
        return

    if numero_escolhido not in numeros_disponiveis:
        print("Número indisponível ou inválido.")
        return

    for item in rifa:
        if item["numero"] == numero_escolhido:
            item["ganhador"] = nome
            salvar_rifa(rifa)
            print(f"Compra realizada com sucesso! Número {numero_escolhido:02d} atribuído a {nome}.")
            return

def sortear():
    rifa = carregar_rifa()

    numeros_comprados = []

    for item in rifa:
        if item["ganhador"] is not None:
            numeros_comprados.append(item)

    if not numeros_comprados:
        print("Não é possível realizar o sorteio. Nenhum número foi comprado.")
        return

    sorteado = random.choice(numeros_comprados)

    print("\n=== RESULTADO DO SORTEIO ===")
    print(f"Número sorteado: {sorteado['numero']:02d}")
    print(f"Ganhador: {sorteado['ganhador']}")

def reiniciar_rifa():
    rifa = carregar_rifa()

    print("\nATENÇÃO")
    print("Essa ação irá remover TODAS as compras da rifa.")

    confirmacao = input("Deseja realmente reiniciar a rifa? (s/n): ").lower()

    if confirmacao != "s":
        print("Operação cancelada.")
        return

    for item in rifa:
        item["ganhador"] = None

    salvar_rifa(rifa)
    print("Rifa reiniciada com sucesso. Todos os números estão disponíveis novamente.")

# endregion

# region CÓDIGO MAIN
main()

# endregion