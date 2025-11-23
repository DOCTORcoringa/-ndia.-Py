import os
import time

# ========= CORES ========= #
LILAS = "\033[95m"
RESET = "\033[0m"

# ========= BANCO DE DADOS ========= #
banidos_permanente = []
banidos_temp = []

# ========= LIMPAR TELA ========= #
def clear():
    os.system("clear")

# ========= CAIXA PADRÃO ========= #
def box_lines(lines):
    print(LILAS + "┌" + "┄" * 60)
    for line in lines:
        print("┊ " + line)
    print("└" + "┄" * 60 + RESET)

# ========= BARRA DE CARREGAMENTO ========= #
def loading():
    print(LILAS + "\nProcessando...\n" + RESET)
    for i in range(1, 31):
        time.sleep(0.07)
        print(LILAS + "█" * i + RESET)
    print()

# ========= BANNER ÍNDIA ========= #
def banner_india():
    clear()
    lines = [
        "",
        "   ██ ███╗   ██╗██████╗ ██╗ █████╗ ",
        "   ██ ████╗  ██║██╔══██╗██║██╔══██╗",
        "   ██ ██╔██╗ ██║██║  ██║██║███████║",
        "   ██ ██╔██╗██║██║  ██║██║██╔══██║",
        "   ██ ██║ ╚████║██████╔╝██║██║  ██║",
        "   ╚═╝╚═╝  ╚═══╝╚═════╝ ╚═╝╚═╝  ╚═╝",
        "",
        "               Índia sktodowka becquerel",
        ""
    ]
    box_lines(lines)
    time.sleep(0.8)

# ========= BAN PERMANENTE ========= #
def ban_permanente():
    banner_india()
    num = input(LILAS + "Digite o número para REPORTAR PERMANENTE: " + RESET)
    loading()
    banidos_permanente.append(num)
    print(LILAS + f"\nNúmero {num} reportado com sucesso!" + RESET)
    print("Caso o banimento não ocorra no período de 12 a 20 horas, solicite novamente.")
    input("\nAperte ENTER para voltar ao menu...")

# ========= BAN TEMPORÁRIA ========= #
def ban_temporaria():
    banner_india()
    num = input(LILAS + "Digite o número para REPORTAR TEMPORÁRIO: " + RESET)
    loading()
    banidos_temp.append(num)
    print(LILAS + f"\nNúmero {num} reportado com sucesso!" + RESET)
    print("Caso o banimento não ocorra no período de 12 a 20 horas, solicite novamente.")
    input("\nAperte ENTER para voltar ao menu...")

# ========= UNBAN PERMANENTE ========= #
def unban_permanente():
    banner_india()
    num = input(LILAS + "Número para remover do REPORTADO PERMANENTE: " + RESET)
    loading()
    if num in banidos_permanente:
        banidos_permanente.remove(num)
        print(LILAS + f"\nNúmero {num} removido da lista permanente!" + RESET)
    else:
        print(LILAS + "\nNúmero não encontrado." + RESET)
    input("\nAperte ENTER para voltar ao menu...")

# ========= UNBAN TEMPORÁRIA ========= #
def unban_temporaria():
    banner_india()
    num = input(LILAS + "Número para remover do REPORTADO TEMPORÁRIO: " + RESET)
    loading()
    if num in banidos_temp:
        banidos_temp.remove(num)
        print(LILAS + f"\nNúmero {num} removido da lista temporária!" + RESET)
    else:
        print(LILAS + "\nNúmero não encontrado." + RESET)
    input("\nAperte ENTER para voltar ao menu...")

# ========= VER NÚMEROS BANIDOS ========= #
def ver_banidos():
    banner_india()
    lines = [
        "",
        "REPORTADOS PERMANENTES:",
        ", ".join(banidos_permanente) if banidos_permanente else "Nenhum",
        "",
        "REPORTADOS TEMPORÁRIOS:",
        ", ".join(banidos_temp) if banidos_temp else "Nenhum",
        ""
    ]
    box_lines(lines)
    input("\nAperte ENTER para voltar ao menu...")

# ========= MENU PRINCIPAL ========= #
def menu():
    while True:
        banner_india()
        lines = [
            "1 - Reportar Permanente",
            "2 - Reportar Temporária",
            "3 - Remover Permanente",
            "4 - Remover Temporária",
            "5 - Ver números reportados",
            "6 - Exit"
        ]
        box_lines(lines)

        op = input(LILAS + "\nEscolha uma opção: " + RESET)

        if op == "1":
            ban_permanente()
        elif op == "2":
            ban_temporaria()
        elif op == "3":
            unban_permanente()
        elif op == "4":
            unban_temporaria()
        elif op == "5":
            ver_banidos()
        elif op == "6":
            clear()
            print(LILAS + "Saindo..." + RESET)
            break
        else:
            print(LILAS + "\nOpção inválida!" + RESET)
            input("\nAperte ENTER para continuar...")  # <<< CORREÇÃO AQUI!

# ========= START ========= #
menu()
