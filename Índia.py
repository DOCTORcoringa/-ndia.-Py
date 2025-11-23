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

# ========= BAM PERMANENTE ========= #
def bam_permanente():
    banner_india()
    num = input(LILAS + "Digite o número para BAM PERMANENTE: " + RESET).strip()
    loading()
    if num:
        banidos_permanente.append(num)
        print(LILAS + f"\nNúmero {num} BAM permanente reportado com sucesso!" + RESET)
        print("Caso o banimento não ocorra no período de 12 a 20 horas, solicite novamente.")
    else:
        print(LILAS + "\nNenhum número digitado. Nada foi feito." + RESET)
    input("\nAperte ENTER para voltar ao menu...")

# ========= BAM TEMPORÁRIO ========= #
def bam_temporaria():
    banner_india()
    num = input(LILAS + "Digite o número para BAM TEMPORÁRIO: " + RESET).strip()
    loading()
    if num:
        banidos_temp.append(num)
        print(LILAS + f"\nNúmero {num} BAM temporário reportado com sucesso!" + RESET)
        print("Caso o banimento não ocorra no período de 12 a 20 horas, solicite novamente.")
    else:
        print(LILAS + "\nNenhum número digitado. Nada foi feito." + RESET)
    input("\nAperte ENTER para voltar ao menu...")

# ========= REMOVER BAM PERMANENTE ========= #
def remover_bam_permanente():
    banner_india()
    num = input(LILAS + "Número para remover do BAM PERMANENTE: " + RESET).strip()
    loading()
    if num in banidos_permanente:
        banidos_permanente.remove(num)
        print(LILAS + f"\nNúmero {num} removido do BAM permanente!" + RESET)
    else:
        print(LILAS + "\nNúmero não encontrado na lista de BAM permanente." + RESET)
    input("\nAperte ENTER para voltar ao menu...")

# ========= REMOVER BAM TEMPORÁRIO ========= #
def remover_bam_temporario():
    banner_india()
    num = input(LILAS + "Número para remover do BAM TEMPORÁRIO: " + RESET).strip()
    loading()
    if num in banidos_temp:
        banidos_temp.remove(num)
        print(LILAS + f"\nNúmero {num} removido do BAM temporário!" + RESET)
    else:
        print(LILAS + "\nNúmero não encontrado na lista de BAM temporário." + RESET)
    input("\nAperte ENTER para voltar ao menu...")

# ========= VER BAM ========= #
def ver_bam():
    banner_india()
    lines = [
        "",
        "BAMS PERMANENTES:",
        ", ".join(banidos_permanente) if banidos_permanente else "Nenhum",
        "",
        "BAMS TEMPORÁRIOS:",
        ", ".join(banidos_temp) if banidos_temp else "Nenhum",
        ""
    ]
    box_lines(lines)
    input("\nAperte ENTER para voltar ao menu...")

# ========= NOVA FUNÇÃO: CONTATO COM A CRIADORA ========= #
def contato_criadora():
    banner_india()
    print(LILAS + "Abrindo WhatsApp da criadora..." + RESET)
    loading()

    # Abre o WhatsApp com o número informado
    os.system("xdg-open 'https://wa.me/5511976136277'")

    input("\nAperte ENTER para voltar ao menu...")

# ========= MENU PRINCIPAL ========= #
def menu():
    while True:
        banner_india()
        lines = [
            "1 - BAM Permanente",
            "2 - BAM Temporária",
            "3 - Remover BAM Permanente",
            "4 - Remover BAM Temporária",
            "5 - Ver BAMs",
            "6 - Entrar em contato com a criadora",
            "7 - Exit"
        ]
        box_lines(lines)

        op = input(LILAS + "\nEscolha uma opção: " + RESET).strip()

        if op == "1":
            bam_permanente()
        elif op == "2":
            bam_temporaria()
        elif op == "3":
            remover_bam_permanente()
        elif op == "4":
            remover_bam_temporario()
        elif op == "5":
            ver_bam()
        elif op == "6":
            contato_criadora()
        elif op == "7":
            clear()
            print(LILAS + "Saindo..." + RESET)
            break
        else:
            print(LILAS + "\nOpção inválida!" + RESET)
            input("\nAperte ENTER para continuar...")

# ========= START ========= #
menu()
